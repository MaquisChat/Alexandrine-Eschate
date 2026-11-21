#!/usr/bin/env python3
"""igclip - get one Instagram video into a PowerPoint deck.

Commands
  video SOURCE...   Save the video as an MP4 (H.264 + AAC) that PowerPoint plays.
                    --start and --end cut it down to the part you want.
  shot SOURCE...    Save still frames as PNG. --at picks the moment; repeat it for several.
  slide SOURCE...   Add a slide with the video embedded to --deck FILE.pptx.

A SOURCE is the link of one reel or post (instagram.com/reel/..., instagram.com/p/...) or a
video file already on disk. Profiles, stories and hashtags are refused: one post at a time.

Downloading is done by yt-dlp and converting by ffmpeg; both must be installed. The slide
command also needs python-pptx. See README.md.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

INSTAGRAM_HOSTS = {"instagram.com", "www.instagram.com", "m.instagram.com"}
# /reel/CODE, /p/CODE, /tv/CODE, optionally behind a username.
POST_PATH = re.compile(r"^/(?:[^/]+/)?(?P<kind>p|reels?|tv)/(?P<code>[A-Za-z0-9_-]+)/?$")
FFMPEG_HINT = (
    "Install ffmpeg: 'winget install ffmpeg' on Windows, 'brew install ffmpeg' on macOS, "
    "'sudo apt install ffmpeg' on Debian or Ubuntu."
)
YTDLP_UPDATE = "python3 -m pip install -U yt-dlp"
# One JSON object per downloaded video. channel is the account's username.
RECORD = "after_move:%(.{channel,playlist_index,filepath})j"


class ClipError(Exception):
    """The request could not be carried out; the message is for the person running it."""


def normalize_url(text: str) -> str:
    """Return the canonical URL of one Instagram post, or raise ClipError."""
    text = text.strip()
    parts = urlsplit(text if "://" in text else "https://" + text)
    if parts.scheme not in ("http", "https") or (parts.hostname or "").lower() not in INSTAGRAM_HOSTS:
        raise ClipError(f"not an Instagram link, and not a video file on this computer: {text!r}")
    if parts.path.startswith("/share/"):
        raise ClipError(
            "share links are not supported. Open the link in a browser and copy the address "
            "it lands on (it looks like instagram.com/reel/...)."
        )
    match = POST_PATH.match(parts.path)
    if not match:
        raise ClipError(
            f"not a link to one post: {text!r}. Use the link of a single reel or post "
            "(instagram.com/reel/... or instagram.com/p/...)."
        )
    kind = "reel" if match["kind"].startswith("reel") else match["kind"]
    return f"https://www.instagram.com/{kind}/{match['code']}/"


def parse_time(text: str) -> float:
    """Read '83', '83.5', '1:23' or '1:02:03' as a number of seconds."""
    fields = text.strip().split(":")
    try:
        if not 1 <= len(fields) <= 3 or not all(re.fullmatch(r"\d+(\.\d+)?", f) for f in fields):
            raise ValueError
        numbers = [float(f) for f in fields]
        if any(n >= 60 for n in numbers[1:]):
            raise ValueError
    except ValueError:
        raise ClipError(f"not a time: {text!r}. Use seconds (12.5) or a clock time (1:23).") from None
    seconds = 0.0
    for n in numbers:
        seconds = seconds * 60 + n
    return seconds


def _minutes_seconds(seconds: float) -> tuple:
    """83.5 -> (1, '23.5'); 3 -> (0, '03')."""
    minutes, hundredths = divmod(round(seconds * 100), 6000)
    return minutes, f"{hundredths / 100:05.2f}".rstrip("0").rstrip(".")


def clock(seconds: float) -> str:
    """83.5 -> '1:23.5', for messages."""
    return "{}:{}".format(*_minutes_seconds(seconds))


def stamp(seconds: float) -> str:
    """83.5 -> '1m23.5s', for file names (a colon cannot be in one on Windows)."""
    return "{}m{}s".format(*_minutes_seconds(seconds))


def _tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise ClipError(f"{name} is not installed. {FFMPEG_HINT}")
    return path


def _run(cmd: list) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL)


def _last_line(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1] if lines else "no error message"


def probe(path: Path) -> dict:
    """Duration, frame size and codecs of a video file."""
    path = Path(path)
    result = _run([_tool("ffprobe"), "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    try:
        data = json.loads(result.stdout) if result.returncode == 0 else {}
    except ValueError:
        data = {}
    video = audio = None
    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video" and video is None:
            video = stream
        elif stream.get("codec_type") == "audio" and audio is None:
            audio = stream
    if not video or not video.get("width"):
        raise ClipError(f"{path.name} is not a video file ffmpeg can read")
    try:
        duration = float(data.get("format", {}).get("duration") or video.get("duration") or 0)
    except ValueError:
        duration = 0.0
    return {
        "duration": duration,
        "width": int(video["width"]),
        "height": int(video["height"]),
        "vcodec": video.get("codec_name"),
        "pix_fmt": video.get("pix_fmt"),
        "acodec": audio.get("codec_name") if audio else None,
    }


def _ffmpeg(args: list, dst: Path) -> None:
    """Run ffmpeg to write dst. A failed run leaves no partial file behind."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    # The full path, so a name that starts with "-" is not taken for an option.
    cmd = [_tool("ffmpeg"), "-hide_banner", "-loglevel", "error", "-nostdin", "-y", *args, str(dst.resolve())]
    try:
        result = _run(cmd)
        if result.returncode != 0:
            raise ClipError(f"ffmpeg could not write {dst.name}: {_last_line(result.stderr)}")
    except BaseException:
        dst.unlink(missing_ok=True)
        raise


def prepare_video(src: Path, dst: Path, start: float | None = None, end: float | None = None) -> Path:
    """Write src to dst as an MP4 that PowerPoint plays on Windows and macOS: H.264 with AAC.

    A video that is already in those codecs is copied without re-encoding. start and end
    (seconds) cut the video, which always re-encodes so the cut lands on the exact frame.
    """
    src, dst = Path(src), Path(dst)
    if src.resolve() == dst.resolve():
        raise ClipError(f"{dst} is the source video; choose another output folder")
    info = probe(src)
    trimmed = start is not None or end is not None
    begin = start or 0.0
    if trimmed and begin >= info["duration"]:
        raise ClipError(f"start {clock(begin)} is past the end of the video ({clock(info['duration'])} long)")
    if end is not None and end <= begin:
        raise ClipError(f"end {clock(end)} is not after start {clock(begin)}")

    args = ["-ss", f"{begin:.3f}"] if trimmed else []
    args += ["-i", str(src)]
    if end is not None:
        args += ["-t", f"{end - begin:.3f}"]
    args += ["-map", "0:v:0", "-map", "0:a:0?"]
    plays_as_is = (
        info["vcodec"] == "h264"
        and info["pix_fmt"] in ("yuv420p", "yuvj420p")
        and info["acodec"] in (None, "aac")
    )
    if plays_as_is and not trimmed:
        args += ["-c", "copy"]
    else:
        args += [
            "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",  # H.264 needs even dimensions
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k",
        ]
    _ffmpeg([*args, "-movflags", "+faststart", "-f", "mp4"], dst)
    return dst


def grab_frame(video: Path, at: float, dst: Path) -> Path:
    """Write the frame shown at `at` seconds to dst as a PNG at the video's resolution."""
    video, dst = Path(video), Path(dst)
    duration = probe(video)["duration"]
    if at > duration:
        raise ClipError(f"{clock(at)} is past the end of the video ({clock(duration)} long)")
    png = ["-map", "0:v:0", "-update", "1", "-c:v", "png", "-f", "image2"]
    _ffmpeg(["-ss", f"{at:.3f}", "-i", str(video), "-frames:v", "1", *png], dst)
    if not dst.is_file():
        # No frame starts at or after `at`: it falls inside the last frame. Writing every
        # frame of the final second over the same file leaves that last frame.
        _ffmpeg(["-sseof", "-1", "-i", str(video), *png], dst)
    if not dst.is_file():
        raise ClipError(f"ffmpeg found no frame at {clock(at)} in {video.name}")
    return dst


def find_ytdlp() -> list:
    """The command that starts yt-dlp: the program on PATH, or the module in this Python."""
    program = shutil.which("yt-dlp")
    if program:
        return [program]
    if importlib.util.find_spec("yt_dlp"):
        return [sys.executable, "-m", "yt_dlp"]
    raise ClipError(f"yt-dlp is not installed. Install it with: {YTDLP_UPDATE}")


def ytdlp_command(url: str, workdir: Path, record: Path, cookies_from_browser: str | None = None,
                  cookies: Path | None = None) -> list:
    cmd = [
        *find_ytdlp(),
        "--ignore-config",  # the user's own yt-dlp settings must not change what lands in workdir
        "--quiet",
        "--socket-timeout", "30",
        "-P", str(workdir),
        "-o", "%(autonumber)03d.%(ext)s",
        # Highest resolution first; at equal resolution, the codecs PowerPoint plays as they are.
        "-S", "res,fps,vcodec:h264,acodec:aac",
        "--print-to-file", RECORD, str(record),
    ]
    if cookies_from_browser:
        cmd += ["--cookies-from-browser", cookies_from_browser]
    if cookies:
        cmd += ["--cookies", str(Path(cookies).resolve())]
    return [*cmd, url]


def explain_failure(stderr: str) -> str:
    """Turn yt-dlp's error output into what to do about it, keeping its last error line."""
    errors = [line.strip() for line in stderr.splitlines() if line.startswith("ERROR:")]
    detail = errors[-1] if errors else _last_line(stderr)
    lowered = detail.lower()
    if "no video in this post" in lowered:
        advice = "That post has no video in it."
    elif any(sign in lowered for sign in ("cookie database", "cookies database", "dpapi", "unsupported browser")):
        advice = (
            "yt-dlp could not read that browser's cookies. Close the browser completely and try again. "
            "Chrome and Edge on Windows often refuse even then: log in to Instagram in Firefox and use "
            "--cookies-from-browser firefox, or export a cookies.txt file and pass it with --cookies."
        )
    elif any(sign in lowered for sign in ("unable to connect", "name resolution", "getaddrinfo", "timed out",
                                          "connection refused", "connection reset", "network is unreachable")):
        advice = "Could not reach Instagram. Check the internet connection (and any proxy or VPN), then try again."
    elif any(sign in lowered for sign in ("login", "logged-in", "rate-limit", "cookies", "registered users")):
        advice = (
            "Instagram will not show this post to an anonymous visitor, or has rate-limited anonymous "
            "requests. Log in to Instagram in your browser, then run the same command with "
            "--cookies-from-browser chrome (or firefox, edge, safari, brave)."
        )
    else:
        advice = (
            "yt-dlp could not download this post. If it plays in your browser, update yt-dlp "
            f"({YTDLP_UPDATE}); Instagram changes often and old versions stop working."
        )
    return f"{advice}\n  yt-dlp said: {detail}"


def fetch(url: str, workdir: Path, cookies_from_browser: str | None = None, cookies: Path | None = None) -> list:
    """Download the video(s) of one post into workdir with yt-dlp.

    Returns one dict per video: path, channel (the account's username, if known) and index
    (its position in a multi-item post, else None).
    """
    workdir = Path(workdir).resolve()
    record = workdir / "igclip-records.jsonl"
    record.unlink(missing_ok=True)
    result = _run(ytdlp_command(url, workdir, record, cookies_from_browser, cookies))
    clips = []
    if record.is_file():
        for line in record.read_text(encoding="utf-8").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            path = Path(entry.get("filepath") or "")
            if path.is_file():
                clips.append({"path": path, "channel": entry.get("channel"), "index": entry.get("playlist_index")})
    if not clips:
        raise ClipError(explain_failure(result.stderr))
    if result.returncode != 0:
        # Usual cause: a post that mixes photos and videos. The videos are what was asked for.
        print(f"note: part of this post was skipped. yt-dlp said: {_last_line(result.stderr)}", file=sys.stderr)
    return clips


def resolve(source: str, workdir: Path, args: argparse.Namespace) -> list:
    """The videos a source stands for. A source is a video file on disk or the link of one post.

    Each is a dict: path, name (for output files) and credit (who to attribute, or None).
    """
    local = Path(source).expanduser()
    if local.is_file():
        return [{"path": local, "name": local.stem, "credit": None}]
    url = normalize_url(source)
    kind, code = url.rstrip("/").split("/")[-2:]
    link = f"instagram.com/{kind}/{code}/"
    clips = []
    for found in fetch(url, workdir, args.cookies_from_browser, args.cookies):
        account, position = found["channel"], found["index"]
        clips.append({
            "path": found["path"],
            "name": "_".join(str(part) for part in (account, code, position) if part),
            "credit": f"@{account} on Instagram · {link}" if account else link,
        })
    return clips


def for_each_clip(args: argparse.Namespace, handle) -> int:
    """Call handle(clip, workdir) for every video of every source. A source that fails is
    reported and the rest still run. Returns the exit code."""
    failures = 0
    with tempfile.TemporaryDirectory(prefix="igclip-") as tmp:
        for number, source in enumerate(args.sources):
            workdir = Path(tmp) / str(number)
            workdir.mkdir()
            try:
                for clip in resolve(source, workdir, args):
                    handle(clip, workdir)
                    if clip["credit"]:
                        print(f"credit  {clip['credit']}")
            except ClipError as error:
                failures += 1
                print(f"igclip: {source}: {error}", file=sys.stderr)
    return 1 if failures else 0


def cmd_video(args: argparse.Namespace) -> int:
    start = parse_time(args.start) if args.start else None
    end = parse_time(args.end) if args.end else None
    cut = ""
    if start is not None or end is not None:
        cut = f"_{stamp(start or 0)}-{'end' if end is None else stamp(end)}"

    def save(clip, workdir):
        video = prepare_video(clip["path"], Path(args.out) / f"{clip['name']}{cut}.mp4", start, end)
        info = probe(video)
        megabytes = video.stat().st_size / 1e6
        print(f"saved   {video}  ({clock(round(info['duration']))}, {info['width']}x{info['height']}, {megabytes:.1f} MB)")

    return for_each_clip(args, save)


def cmd_shot(args: argparse.Namespace) -> int:
    moments = [parse_time(text) for text in args.at]

    def save(clip, workdir):
        # No moment given: one second in, where an opening fade has usually passed.
        for at in moments or [min(1.0, probe(clip["path"])["duration"] / 2)]:
            still = grab_frame(clip["path"], at, Path(args.out) / f"{clip['name']}_{stamp(at)}.png")
            print(f"saved   {still}")

    return for_each_clip(args, save)


def open_deck(deck: Path):
    """The presentation at deck, or a new widescreen one if there is no such file yet."""
    try:
        import pptx
        from pptx.util import Inches
    except ImportError:
        raise ClipError(
            "the slide command needs python-pptx. Install it with: python3 -m pip install python-pptx"
        ) from None
    if deck.is_file():
        try:
            return pptx.Presentation(str(deck))
        except Exception as error:  # python-pptx raises several unrelated types for a bad file
            raise ClipError(f"could not open {deck} as a PowerPoint deck ({error})") from None
    presentation = pptx.Presentation()
    presentation.slide_width, presentation.slide_height = Inches(13.333), Inches(7.5)  # 16:9
    return presentation


def add_slide(presentation, video: Path, poster: Path, credit: str | None) -> None:
    """Append a slide with the video as large as fits and, if given, the credit line under it."""
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt

    layouts = presentation.slide_layouts
    blank = next((layout for layout in layouts if layout.name.lower() == "blank"), None)
    slide = presentation.slides.add_slide(blank or min(layouts, key=lambda layout: len(layout.placeholders)))
    for placeholder in list(slide.placeholders):  # a template with no blank layout leaves some
        placeholder.element.getparent().remove(placeholder.element)

    info = probe(video)
    margin = Inches(0.4)
    caption_height = Inches(0.45) if credit else 0
    room_width = presentation.slide_width - 2 * margin
    room_height = presentation.slide_height - 2 * margin - caption_height
    scale = min(room_width / info["width"], room_height / info["height"])
    width, height = int(info["width"] * scale), int(info["height"] * scale)
    slide.shapes.add_movie(
        str(video),
        (presentation.slide_width - width) // 2, margin + (room_height - height) // 2, width, height,
        poster_frame_image=str(poster), mime_type="video/mp4",
    )
    if credit:
        box = slide.shapes.add_textbox(margin, margin + room_height, room_width, caption_height)
        paragraph = box.text_frame.paragraphs[0]
        paragraph.text = credit
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.runs[0].font.size = Pt(12)
        paragraph.runs[0].font.color.rgb = RGBColor(0x80, 0x80, 0x80)  # readable on light and dark themes


def cmd_slide(args: argparse.Namespace) -> int:
    deck = Path(args.deck)
    if deck.suffix.lower() != ".pptx":
        raise ClipError(f"--deck must be a .pptx file, not {deck.name}")
    start = parse_time(args.start) if args.start else None
    end = parse_time(args.end) if args.end else None
    poster_at = parse_time(args.poster) if args.poster else None
    presentation = open_deck(deck)
    added = 0

    def add(clip, workdir):
        nonlocal added
        # PowerPoint lists the video under its file name, so give it the clip's.
        video = prepare_video(clip["path"], workdir / f"{clip['name']}.mp4", start, end)
        at = poster_at if poster_at is not None else min(1.0, probe(video)["duration"] / 2)
        poster = grab_frame(video, at, workdir / f"{clip['name']}.png")
        add_slide(presentation, video, poster, clip["credit"])
        added += 1
        print(f"added   slide {len(presentation.slides)} of {deck}: {clip['name']}")

    code = for_each_clip(args, add)
    if added:
        # Written beside the deck first, so a failed save cannot leave half a file in its place.
        fresh = deck.with_name(deck.name + ".igclip-new")
        try:
            presentation.save(str(fresh))
            os.replace(fresh, deck)
        except OSError as error:
            fresh.unlink(missing_ok=True)
            raise ClipError(f"could not write {deck} ({error}). If it is open in PowerPoint, close it first.") from None
    return code


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="igclip",
        description="Get an Instagram video, or a still from it, into a form PowerPoint takes.",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("sources", nargs="+", metavar="SOURCE",
                        help="link of one Instagram reel or post, or a video file already on disk")
    common.add_argument("--cookies-from-browser", metavar="BROWSER",
                        help="use the Instagram login of this browser (chrome, firefox, edge, safari, brave) "
                             "for posts Instagram will not show anonymously")
    common.add_argument("--cookies", metavar="FILE", help="use the logins in this cookies.txt file instead")
    out = argparse.ArgumentParser(add_help=False)
    out.add_argument("--out", metavar="FOLDER", default="instagram-clips",
                     help="where to save (default: instagram-clips)")

    video = commands.add_parser("video", parents=[common, out], help="save the video as an MP4 PowerPoint plays")
    video.add_argument("--start", metavar="TIME", help="cut everything before this moment (0:05 or 5)")
    video.add_argument("--end", metavar="TIME", help="cut everything after this moment")
    video.set_defaults(run=cmd_video)

    shot = commands.add_parser("shot", parents=[common, out], help="save a still frame as a PNG")
    shot.add_argument("--at", metavar="TIME", action="append", default=[],
                      help="moment to capture (0:03 or 3.5); repeat for several stills (default: 0:01)")
    shot.set_defaults(run=cmd_shot)

    slide = commands.add_parser("slide", parents=[common],
                                help="put the video on a new slide at the end of a deck")
    slide.add_argument("--deck", metavar="FILE.pptx", required=True,
                       help="deck to add the slide to; created if it does not exist")
    slide.add_argument("--start", metavar="TIME", help="cut everything before this moment")
    slide.add_argument("--end", metavar="TIME", help="cut everything after this moment")
    slide.add_argument("--poster", metavar="TIME",
                       help="moment of the (cut) video shown before it plays (default: 0:01)")
    slide.set_defaults(run=cmd_slide)
    return parser


def main(argv: list | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.run(args)
    except ClipError as error:
        print(f"igclip: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
