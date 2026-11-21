"""Tests for igclip. Run: python3 -m unittest discover -s tools/igclip -v"""
import contextlib
import functools
import http.server
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("igclip", HERE / "igclip.py")
ig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ig)

HAVE_FFMPEG = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
HAVE_YTDLP = bool(shutil.which("yt-dlp") or importlib.util.find_spec("yt_dlp"))
HAVE_PPTX = bool(importlib.util.find_spec("pptx"))
FIXTURES = None  # a directory of small generated videos, made once per run

# Two seconds of red, then two seconds of blue: a frame's colour says when it was taken.
RED_THEN_BLUE = (
    "color=c=red:s={size}:r=10:d=2[a];color=c=blue:s={size}:r=10:d=2[b];[a][b]concat=n=2:v=1:a=0[v]"
)
TONE = ["-f", "lavfi", "-i", "sine=frequency=440:duration=4"]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y", *args], check=True)


def setUpModule():
    global FIXTURES
    if not HAVE_FFMPEG:
        return
    FIXTURES = Path(tempfile.mkdtemp(prefix="igclip-fixtures-"))
    unittest.addModuleCleanup(shutil.rmtree, FIXTURES, ignore_errors=True)
    # What Instagram usually serves, and what PowerPoint plays everywhere.
    ffmpeg(*TONE, "-filter_complex", RED_THEN_BLUE.format(size="180x320"), "-map", "[v]", "-map", "0:a",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(FIXTURES / "reel.mp4"))
    # What it sometimes serves instead. The odd frame size is one H.264 cannot take as is.
    # (ffmpeg's colour source only makes even sizes, hence the one-pixel crop.)
    odd = RED_THEN_BLUE.format(size="182x322").replace("[v]", ",crop=181:321:0:0:exact=1[v]")
    ffmpeg(*TONE, "-filter_complex", odd, "-map", "[v]", "-map", "0:a",
           "-c:v", "libvpx-vp9", "-b:v", "200k", "-c:a", "libopus", str(FIXTURES / "reel.webm"))
    # Fine codecs in the wrong container, and no sound.
    ffmpeg("-filter_complex", RED_THEN_BLUE.format(size="180x320"), "-map", "[v]",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", str(FIXTURES / "silent.mkv"))


def described(path):
    """What ffprobe says about a file, asked directly rather than through igclip."""
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    ).stdout
    data = json.loads(out)
    by_type = {s["codec_type"]: s for s in data["streams"]}
    return {
        "container": data["format"]["format_name"],
        "duration": float(data["format"].get("duration", 0)),
        "video": by_type.get("video"),
        "audio": by_type.get("audio"),
    }


def colour(path, at=0.0):
    """'red' or 'blue' (or the raw average) for one frame of a video or image."""
    raw = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-ss", str(at), "-i", str(path),
         "-frames:v", "1", "-vf", "scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        check=True, capture_output=True,
    ).stdout
    r, g, b = raw[:3]
    if r > 180 and b < 80:
        return "red"
    if b > 180 and r < 80:
        return "blue"
    return (r, g, b)


def video_packets_digest(path):
    """A digest of the encoded video stream; it changes if the video was re-encoded."""
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-i", str(path),
         "-map", "0:v:0", "-c", "copy", "-f", "md5", "-"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()


class MembersOnly(http.server.SimpleHTTPRequestHandler):
    """Serves the fixtures. Anything under /members/ needs the session cookie, as a private post would."""

    def do_GET(self):
        if self.path.startswith("/members/"):
            if "sessionid=letmein" not in self.headers.get("Cookie", ""):
                self.send_error(403)
                return
            self.path = self.path[len("/members"):]
        super().do_GET()

    do_HEAD = do_GET

    def log_message(self, *args):
        pass


# A stand-in for yt-dlp on a post it can only partly download: a carousel of video, photo,
# video. Like the real one it writes each video into the -P folder, appends one JSON record
# per video to the --print-to-file file, reports the photo on stderr and exits 1.
FAKE_YTDLP_ON_A_MIXED_CAROUSEL = textwrap.dedent("""
    import json, shutil, sys
    from pathlib import Path
    args = sys.argv[1:]
    folder = Path(args[args.index("-P") + 1])
    record = Path(args[args.index("--print-to-file") + 2])
    for number, position in ((1, 1), (2, 3)):
        video = folder / f"{number:03d}.mp4"
        shutil.copy(sys.argv[0].replace("yt-dlp.py", "reel.mp4"), video)
        with record.open("a") as out:
            out.write(json.dumps({"channel": "tinykitchen", "playlist_index": position, "filepath": str(video)}) + "\\n")
    print("ERROR: [Instagram] 3141592653589793238: No video formats found!; please report this issue on "
          "https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template.", file=sys.stderr)
    sys.exit(1)
""")


class TempCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="igclip-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)


class PostUrl(unittest.TestCase):
    def test_post_links_become_one_canonical_url(self):
        cases = {
            "https://www.instagram.com/reel/DAbC123_-x/": "https://www.instagram.com/reel/DAbC123_-x/",
            # What the app's "copy link" produces: tracking parameters go.
            "https://www.instagram.com/reel/DAbC123_-x/?igsh=MWQ1ZGUxMzBkMA==": "https://www.instagram.com/reel/DAbC123_-x/",
            "https://instagram.com/p/CxYz890/": "https://www.instagram.com/p/CxYz890/",
            "http://m.instagram.com/reel/DAbC123/": "https://www.instagram.com/reel/DAbC123/",
            "instagram.com/reels/DAbC123/": "https://www.instagram.com/reel/DAbC123/",
            "https://www.instagram.com/someuser/reel/DAbC123": "https://www.instagram.com/reel/DAbC123/",
            "https://www.instagram.com/someuser/p/CxYz890/?img_index=2": "https://www.instagram.com/p/CxYz890/",
            "https://www.instagram.com/tv/B5abcDE/": "https://www.instagram.com/tv/B5abcDE/",
            "  https://www.instagram.com/reel/DAbC123/\n": "https://www.instagram.com/reel/DAbC123/",
        }
        for given, want in cases.items():
            with self.subTest(given=given):
                self.assertEqual(ig.normalize_url(given), want)

    def test_anything_that_is_not_one_instagram_post_is_refused(self):
        cases = [
            "https://www.instagram.com/someuser/",  # a profile: many posts
            "https://www.instagram.com/stories/someuser/3141592653/",
            "https://www.instagram.com/explore/tags/cats/",
            "https://www.instagram.com/reels/audio/123456/",
            "https://www.instagram.com/share/reel/BAbCdEfGh",  # yt-dlp cannot follow these
            "https://www.youtube.com/watch?v=abc",
            "https://instagram.com.evil.example/reel/DAbC123/",
            "https://evil.example/?u=https://www.instagram.com/reel/DAbC123/",
            "not a url",
            "",
        ]
        for given in cases:
            with self.subTest(given=given):
                with self.assertRaises(ig.ClipError):
                    ig.normalize_url(given)


class Timestamps(unittest.TestCase):
    def test_seconds_and_clock_forms_are_read_as_seconds(self):
        cases = {
            "0": 0.0,
            "12": 12.0,
            "12.5": 12.5,
            "1:23": 83.0,
            "0:03.5": 3.5,
            "01:05": 65.0,
            "1:02:03": 3723.0,
        }
        for given, want in cases.items():
            with self.subTest(given=given):
                self.assertEqual(ig.parse_time(given), want)

    def test_malformed_times_are_refused(self):
        for given in ["", "abc", "-5", "1:75", "1:-5", "1:2:3:4", "1:", "nan", "inf"]:
            with self.subTest(given=given):
                with self.assertRaises(ig.ClipError):
                    ig.parse_time(given)


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg is not installed")
class PowerPointVideo(TempCase):
    def test_vp9_webm_becomes_h264_aac_mp4(self):
        out = ig.prepare_video(FIXTURES / "reel.webm", self.tmp / "out.mp4")

        got = described(out)
        self.assertIn("mp4", got["container"])
        self.assertEqual((got["video"]["codec_name"], got["video"]["pix_fmt"]), ("h264", "yuv420p"))
        self.assertEqual(got["audio"]["codec_name"], "aac")
        self.assertAlmostEqual(got["duration"], 4.0, delta=0.2)

    def test_odd_frame_size_is_rounded_down_to_even(self):
        out = ig.prepare_video(FIXTURES / "reel.webm", self.tmp / "out.mp4")

        video = described(out)["video"]
        self.assertEqual((video["width"], video["height"]), (180, 320))

    def test_video_that_already_plays_in_powerpoint_is_not_re_encoded(self):
        out = ig.prepare_video(FIXTURES / "reel.mp4", self.tmp / "out.mp4")

        self.assertEqual(video_packets_digest(out), video_packets_digest(FIXTURES / "reel.mp4"))
        self.assertEqual(described(out)["audio"]["codec_name"], "aac")

    def test_silent_video_in_another_container_becomes_silent_mp4(self):
        out = ig.prepare_video(FIXTURES / "silent.mkv", self.tmp / "out.mp4")

        got = described(out)
        self.assertIn("mp4", got["container"])
        self.assertEqual(got["video"]["codec_name"], "h264")
        self.assertIsNone(got["audio"])

    def test_trim_keeps_only_the_requested_part(self):
        out = ig.prepare_video(FIXTURES / "reel.mp4", self.tmp / "out.mp4", start=2.5, end=3.5)

        self.assertAlmostEqual(described(out)["duration"], 1.0, delta=0.15)
        self.assertEqual(colour(out), "blue")  # the first two seconds are red

    def test_trim_from_a_start_runs_to_the_end(self):
        out = ig.prepare_video(FIXTURES / "reel.mp4", self.tmp / "out.mp4", start=1.0)

        self.assertAlmostEqual(described(out)["duration"], 3.0, delta=0.15)
        self.assertEqual(colour(out), "red")

    def test_trim_that_selects_nothing_is_refused(self):
        for start, end in [(10.0, None), (3.0, 1.0), (2.0, 2.0)]:
            with self.subTest(start=start, end=end):
                with self.assertRaises(ig.ClipError):
                    ig.prepare_video(FIXTURES / "reel.mp4", self.tmp / "out.mp4", start=start, end=end)
                self.assertFalse((self.tmp / "out.mp4").exists())

    def test_writing_over_the_source_is_refused_and_leaves_it_intact(self):
        source = self.tmp / "mine.mp4"
        shutil.copy(FIXTURES / "reel.mp4", source)
        before = source.read_bytes()

        with self.assertRaises(ig.ClipError):
            ig.prepare_video(source, self.tmp / "." / "mine.mp4", start=1.0)
        self.assertEqual(source.read_bytes(), before)

    def test_output_name_that_starts_with_a_dash_is_not_read_as_an_ffmpeg_option(self):
        # Post codes can start with "-", and --out . then gives ffmpeg a bare "-AbC.mp4".
        os.chdir(self.tmp)
        self.addCleanup(os.chdir, HERE)

        out = ig.prepare_video(FIXTURES / "reel.mp4", Path("-AbC123.mp4"))

        self.assertEqual(described(self.tmp / "-AbC123.mp4")["video"]["codec_name"], "h264")
        self.assertEqual(out, Path("-AbC123.mp4"))

    def test_file_that_is_not_a_video_is_refused(self):
        notes = self.tmp / "notes.mp4"
        notes.write_text("not a video")

        with self.assertRaises(ig.ClipError):
            ig.prepare_video(notes, self.tmp / "out.mp4")
        self.assertFalse((self.tmp / "out.mp4").exists())


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg is not installed")
class Still(TempCase):
    def test_frame_is_taken_at_the_requested_moment(self):
        early = ig.grab_frame(FIXTURES / "reel.mp4", 0.5, self.tmp / "early.png")
        late = ig.grab_frame(FIXTURES / "reel.mp4", 3.0, self.tmp / "late.png")

        self.assertEqual((colour(early), colour(late)), ("red", "blue"))

    def test_frame_is_a_png_at_the_video_resolution(self):
        still = ig.grab_frame(FIXTURES / "reel.mp4", 1.0, self.tmp / "still.png")

        video = described(still)["video"]
        self.assertEqual((video["codec_name"], video["width"], video["height"]), ("png", 180, 320))

    def test_moment_inside_the_last_frame_gives_the_last_frame(self):
        # 10 frames a second: the last frame starts at 3.9s, so nothing starts at 3.97s.
        still = ig.grab_frame(FIXTURES / "reel.mp4", 3.97, self.tmp / "still.png")

        self.assertEqual(colour(still), "blue")

    def test_moment_past_the_end_is_refused(self):
        with self.assertRaises(ig.ClipError):
            ig.grab_frame(FIXTURES / "reel.mp4", 9.0, self.tmp / "still.png")
        self.assertFalse((self.tmp / "still.png").exists())


@unittest.skipUnless(HAVE_FFMPEG and HAVE_YTDLP, "yt-dlp and ffmpeg are not both installed")
class Download(TempCase):
    """Runs the real yt-dlp against a local web server: Instagram itself is not reachable from tests."""

    @classmethod
    def setUpClass(cls):
        handler = functools.partial(MembersOnly, directory=str(FIXTURES))
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    def test_video_is_downloaded_into_the_work_folder(self):
        clips = ig.fetch(f"{self.base}/reel.mp4", self.tmp)

        self.assertEqual(len(clips), 1)
        self.assertEqual(clips[0]["path"].parent, self.tmp.resolve())
        self.assertEqual(clips[0]["path"].read_bytes(), (FIXTURES / "reel.mp4").read_bytes())

    def test_settings_in_the_users_own_yt_dlp_config_do_not_change_the_download(self):
        config = self.tmp / "config" / "yt-dlp"
        config.mkdir(parents=True)
        (config / "config").write_text("--skip-download\n")
        work = self.tmp / "work"
        work.mkdir()

        with mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": str(self.tmp / "config")}):
            clips = ig.fetch(f"{self.base}/reel.mp4", work)

        self.assertTrue(clips[0]["path"].is_file())

    def test_refused_download_says_what_the_site_answered(self):
        with self.assertRaises(ig.ClipError) as caught:
            ig.fetch(f"{self.base}/members/reel.mp4", self.tmp)

        self.assertIn("403", str(caught.exception))

    def test_cookie_file_is_sent_with_the_request(self):
        jar = self.tmp / "cookies.txt"
        jar.write_text("# Netscape HTTP Cookie File\n127.0.0.1\tFALSE\t/\tFALSE\t0\tsessionid\tletmein\n")
        work = self.tmp / "work"
        work.mkdir()

        clips = ig.fetch(f"{self.base}/members/reel.mp4", work, cookies=jar)

        self.assertEqual(clips[0]["path"].read_bytes(), (FIXTURES / "reel.mp4").read_bytes())


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg is not installed")
class DownloadOutcome(TempCase):
    def test_carousel_with_a_photo_yields_its_videos_and_their_positions(self):
        fake = self.tmp / "yt-dlp.py"
        fake.write_text(FAKE_YTDLP_ON_A_MIXED_CAROUSEL)
        shutil.copy(FIXTURES / "reel.mp4", self.tmp / "reel.mp4")
        work = self.tmp / "work"
        work.mkdir()

        said = io.StringIO()
        with mock.patch.object(ig, "find_ytdlp", return_value=[sys.executable, str(fake)]), \
                contextlib.redirect_stderr(said):
            clips = ig.fetch("https://www.instagram.com/p/CxYz890/", work)

        self.assertEqual([(c["channel"], c["index"]) for c in clips], [("tinykitchen", 1), ("tinykitchen", 3)])
        self.assertTrue(all(c["path"].is_file() for c in clips))
        self.assertIn("No video formats found", said.getvalue())  # the skipped item is not hidden


class YtDlpCommand(TempCase):
    def run_of(self, **options):
        with mock.patch.object(ig, "find_ytdlp", return_value=["yt-dlp"]):
            return ig.ytdlp_command("https://www.instagram.com/reel/DAbC123/", self.tmp, self.tmp / "r.jsonl", **options)

    def test_browser_login_is_passed_on_only_when_asked_for(self):
        with_login = self.run_of(cookies_from_browser="firefox")
        without = self.run_of()

        at = with_login.index("--cookies-from-browser")
        self.assertEqual(with_login[at + 1], "firefox")
        self.assertFalse([a for a in without if a.startswith("--cookies")])


class FailureAdvice(unittest.TestCase):
    LOGIN_HINT = (
        " Use --cookies-from-browser or --cookies for the authentication. See  "
        "https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp  for how to manually pass cookies"
    )

    def test_login_and_rate_limit_errors_point_to_the_browser_login_option(self):
        errors = [
            "ERROR: [Instagram] DAbC123: This content is only available for registered users who follow this account."
            + self.LOGIN_HINT,
            "ERROR: [Instagram] DAbC123: The webpage request was redirected to the login page. "
            "You have exceeded the rate-limit for accessing posts anonymously." + self.LOGIN_HINT,
            "WARNING: [Instagram] DAbC123: Instagram API is not granting access\n"
            "ERROR: [Instagram] DAbC123: Instagram sent an empty media response. Check if this post is accessible in "
            "your browser without being logged-in. If it is not, then use --cookies-from-browser or --cookies for the "
            "authentication.",
        ]
        for stderr in errors:
            with self.subTest(stderr=stderr[:60]):
                self.assertIn("--cookies-from-browser chrome", ig.explain_failure(stderr))

    def test_photo_post_is_called_a_post_without_video_not_a_login_problem(self):
        advice = ig.explain_failure("ERROR: [Instagram] DAbC123: There is no video in this post")

        self.assertIn("no video", advice)
        self.assertNotIn("--cookies-from-browser", advice)

    def test_unreadable_browser_cookies_are_not_mistaken_for_a_missing_login(self):
        errors = [
            "ERROR: Could not copy Chrome cookie database. See  https://github.com/yt-dlp/yt-dlp/issues/7271  for more info",
            "ERROR: Failed to decrypt with DPAPI. See  https://github.com/yt-dlp/yt-dlp/issues/10927  for more info",
            'ERROR: could not find chrome cookies database in "/home/me/.config/google-chrome"',
            '__main__.py: error: unsupported browser specified for cookies: "netscape". Supported browsers are: '
            "brave, chrome, chromium, edge, firefox, opera, safari, vivaldi, whale",
        ]
        for stderr in errors:
            with self.subTest(stderr=stderr[:50]):
                advice = ig.explain_failure(stderr)
                self.assertIn("--cookies-from-browser firefox", advice)  # the browser that does work
                self.assertNotIn("Log in to Instagram in your browser, then", advice)
                self.assertNotIn("pip install", advice)

    def test_connection_problems_are_not_blamed_on_yt_dlp_or_on_login(self):
        errors = [
            "ERROR: [Instagram] DAbC123: Unable to download webpage: ('Unable to connect to proxy', "
            "OSError('Tunnel connection failed: 403 Forbidden')) (caused by ProxyError(...)); please report this issue",
            "ERROR: [Instagram] DAbC123: Unable to download webpage: [Errno -3] Temporary failure in name resolution "
            "(caused by TransportError('[Errno -3] Temporary failure in name resolution'))",
            "ERROR: [Instagram] DAbC123: Unable to download webpage: The read operation timed out "
            "(caused by TransportError('The read operation timed out'))",
        ]
        for stderr in errors:
            with self.subTest(stderr=stderr[60:110]):
                advice = ig.explain_failure(stderr)
                self.assertIn("internet connection", advice)
                self.assertNotIn("pip install", advice)
                self.assertNotIn("--cookies-from-browser", advice)

    def test_other_errors_suggest_updating_yt_dlp_and_keep_the_original_message(self):
        advice = ig.explain_failure(
            "WARNING: something minor\nERROR: [Instagram] DAbC123: Unable to extract video url; please report this issue"
        )

        self.assertIn("pip install -U yt-dlp", advice)
        self.assertIn("Unable to extract video url", advice)
        self.assertNotIn("something minor", advice)


class CliCase(TempCase):
    def setUp(self):
        super().setUp()
        self.out = self.tmp / "out"
        self.downloads = []  # one entry per time igclip went to Instagram

    def cli(self, *argv):
        """Run igclip; returns (exit code, stdout, stderr)."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ig.main([str(a) for a in argv])
        return code, out.getvalue(), err.getvalue()

    def instagram_has(self, *videos):
        """Stand in for the download. Each video is (fixture file, account, position in post)."""
        def fake_fetch(url, workdir, cookies_from_browser=None, cookies=None):
            self.downloads.append({"url": url, "cookies_from_browser": cookies_from_browser, "cookies": cookies})
            clips = []
            for number, (fixture, account, position) in enumerate(videos, 1):
                path = Path(workdir) / f"{number:03d}{fixture.suffix}"
                shutil.copy(fixture, path)
                clips.append({"path": path, "channel": account, "index": position})
            return clips

        patcher = mock.patch.object(ig, "fetch", fake_fetch)
        patcher.start()
        self.addCleanup(patcher.stop)

    def files(self):
        return sorted(p.name for p in self.out.iterdir()) if self.out.is_dir() else []


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg is not installed")
class VideoCommand(CliCase):
    def test_reel_link_becomes_an_mp4_named_after_the_account_and_post(self):
        self.instagram_has((FIXTURES / "reel.webm", "tinykitchen", None))

        code, out, _ = self.cli("video", "https://www.instagram.com/reel/DAbC123/?igsh=MWQ1ZA==", "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["tinykitchen_DAbC123.mp4"])
        saved = described(self.out / "tinykitchen_DAbC123.mp4")
        self.assertEqual((saved["video"]["codec_name"], saved["audio"]["codec_name"]), ("h264", "aac"))
        self.assertEqual(self.downloads[0]["url"], "https://www.instagram.com/reel/DAbC123/")
        self.assertIn("tinykitchen_DAbC123.mp4", out)

    def test_credit_line_names_the_account_and_the_post(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))

        _, out, _ = self.cli("video", "https://www.instagram.com/reel/DAbC123/", "--out", self.out)

        self.assertIn("@tinykitchen on Instagram · instagram.com/reel/DAbC123/", out)

    def test_post_from_an_unknown_account_is_named_and_credited_by_its_link(self):
        self.instagram_has((FIXTURES / "reel.mp4", None, None))

        _, out, _ = self.cli("video", "https://www.instagram.com/p/CxYz890/", "--out", self.out)

        self.assertEqual(self.files(), ["CxYz890.mp4"])
        self.assertIn("instagram.com/p/CxYz890/", out)
        self.assertNotIn("@", out)

    def test_videos_of_a_multi_item_post_are_numbered_by_position(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", 1), (FIXTURES / "reel.webm", "tinykitchen", 3))

        code, _, _ = self.cli("video", "https://www.instagram.com/p/CxYz890/", "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["tinykitchen_CxYz890_1.mp4", "tinykitchen_CxYz890_3.mp4"])

    def test_video_file_on_disk_is_converted_without_going_to_instagram(self):
        self.instagram_has()

        code, _, _ = self.cli("video", FIXTURES / "reel.webm", "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["reel.mp4"])
        self.assertEqual(self.downloads, [])

    def test_trimmed_video_carries_the_range_in_its_name(self):
        code, _, _ = self.cli("video", FIXTURES / "reel.mp4", "--start", "0:01", "--end", "0:03", "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["reel_0m01s-0m03s.mp4"])
        self.assertAlmostEqual(described(self.out / "reel_0m01s-0m03s.mp4")["duration"], 2.0, delta=0.15)

    def test_video_trimmed_only_at_the_start_is_named_to_the_end(self):
        self.cli("video", FIXTURES / "reel.mp4", "--start", "2.5", "--out", self.out)

        self.assertEqual(self.files(), ["reel_0m02.5s-end.mp4"])

    def test_bad_link_fails_without_a_download_and_the_other_sources_still_run(self):
        self.instagram_has()

        code, _, err = self.cli("video", "https://www.instagram.com/someuser/", FIXTURES / "reel.mp4", "--out", self.out)

        self.assertEqual(code, 1)
        self.assertIn("https://www.instagram.com/someuser/", err)
        self.assertEqual(self.files(), ["reel.mp4"])
        self.assertEqual(self.downloads, [])

    def test_mistyped_file_name_is_reported_as_typed(self):
        self.instagram_has()

        code, _, err = self.cli("video", "clips/missing.mp4", "--out", self.out)

        self.assertEqual(code, 1)
        self.assertIn("clips/missing.mp4", err)
        self.assertNotIn("https://", err)  # it was never a link; do not show it as one
        self.assertEqual(self.downloads, [])

    def test_login_options_reach_the_download(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))
        jar = self.tmp / "cookies.txt"

        self.cli("video", "https://www.instagram.com/reel/DAbC123/", "--out", self.out,
                 "--cookies-from-browser", "firefox", "--cookies", jar)

        self.assertEqual(self.downloads[0]["cookies_from_browser"], "firefox")
        self.assertEqual(Path(self.downloads[0]["cookies"]), jar)

    def test_missing_ffmpeg_is_explained_instead_of_crashing(self):
        with mock.patch.dict(os.environ, {"PATH": ""}):
            code, _, err = self.cli("video", FIXTURES / "reel.mp4", "--out", self.out)

        self.assertEqual(code, 1)
        self.assertIn("is not installed", err)
        self.assertIn("brew install ffmpeg", err)


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg is not installed")
class ShotCommand(CliCase):
    def test_each_requested_moment_becomes_a_png_named_by_its_time(self):
        code, _, _ = self.cli("shot", FIXTURES / "reel.mp4", "--at", "0:00.5", "--at", "3", "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["reel_0m00.5s.png", "reel_0m03s.png"])
        self.assertEqual(colour(self.out / "reel_0m00.5s.png"), "red")
        self.assertEqual(colour(self.out / "reel_0m03s.png"), "blue")

    def test_without_a_moment_the_still_is_taken_one_second_in(self):
        self.cli("shot", FIXTURES / "reel.mp4", "--out", self.out)

        self.assertEqual(self.files(), ["reel_0m01s.png"])

    def test_without_a_moment_a_very_short_video_gives_its_middle_frame(self):
        short = self.tmp / "short.mp4"  # 0.6 seconds, all red: one second in is past its end
        ffmpeg("-i", str(FIXTURES / "silent.mkv"), "-ss", "1.4", "-t", "0.6", "-c:v", "libx264", str(short))

        code, _, _ = self.cli("shot", short, "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["short_0m00.3s.png"])
        self.assertEqual(colour(self.out / "short_0m00.3s.png"), "red")

    def test_several_stills_of_one_link_cost_one_download(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))

        code, out, _ = self.cli("shot", "https://www.instagram.com/reel/DAbC123/", "--at", "1", "--at", "3",
                                "--out", self.out)

        self.assertEqual(code, 0)
        self.assertEqual(self.files(), ["tinykitchen_DAbC123_0m01s.png", "tinykitchen_DAbC123_0m03s.png"])
        self.assertEqual(len(self.downloads), 1)
        self.assertIn("@tinykitchen on Instagram", out)

    def test_malformed_moment_fails_before_anything_is_downloaded(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))

        code, _, err = self.cli("shot", "https://www.instagram.com/reel/DAbC123/", "--at", "soon", "--out", self.out)

        self.assertEqual(code, 1)
        self.assertIn("soon", err)
        self.assertEqual(self.downloads, [])


@unittest.skipUnless(HAVE_FFMPEG and HAVE_PPTX, "ffmpeg and python-pptx are not both installed")
class SlideCommand(CliCase):
    """Decks are read back with python-pptx itself, not through igclip."""

    def setUp(self):
        super().setUp()
        self.deck = self.tmp / "talk.pptx"

    def opened(self):
        import pptx
        return pptx.Presentation(str(self.deck))

    def movies(self, slide):
        from pptx.enum.shapes import MSO_SHAPE_TYPE
        return [shape for shape in slide.shapes if shape.shape_type == MSO_SHAPE_TYPE.MEDIA]

    def embedded_videos(self):
        """Every video stored inside the deck, written out to files."""
        parts = [p for p in self.opened().part.package.iter_parts() if p.content_type == "video/mp4"]
        files = []
        for number, part in enumerate(parts):
            files.append(self.tmp / f"embedded-{number}.mp4")
            files[-1].write_bytes(part.blob)
        return files

    def poster_colour(self, slide):
        poster = self.tmp / "poster.png"
        poster.write_bytes(self.movies(slide)[0].poster_frame.blob)
        return colour(poster)

    def test_new_deck_is_widescreen_with_the_video_embedded_as_h264_mp4(self):
        code, _, _ = self.cli("slide", FIXTURES / "reel.webm", "--deck", self.deck)

        self.assertEqual(code, 0)
        deck = self.opened()
        self.assertEqual(len(deck.slides), 1)
        self.assertAlmostEqual(deck.slide_width / deck.slide_height, 16 / 9, places=2)
        (video,) = self.embedded_videos()
        self.assertEqual(described(video)["video"]["codec_name"], "h264")

    def test_video_keeps_its_proportions_and_stays_on_the_slide(self):
        self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)

        deck = self.opened()
        (movie,) = self.movies(deck.slides[0])
        self.assertAlmostEqual(movie.width / movie.height, 180 / 320, places=2)
        self.assertGreaterEqual(min(movie.left, movie.top), 0)
        self.assertLessEqual(movie.left + movie.width, deck.slide_width)
        self.assertLessEqual(movie.top + movie.height, deck.slide_height)
        self.assertGreater(movie.height, deck.slide_height * 0.7)  # large, not a thumbnail

    def test_slide_made_from_a_link_credits_the_account_below_the_video(self):
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))

        self.cli("slide", "https://www.instagram.com/reel/DAbC123/", "--deck", self.deck)

        deck = self.opened()
        slide = deck.slides[0]
        (movie,) = self.movies(slide)
        (caption,) = [shape for shape in slide.shapes if shape.has_text_frame]
        self.assertEqual(caption.text_frame.text, "@tinykitchen on Instagram · instagram.com/reel/DAbC123/")
        self.assertGreaterEqual(caption.top, movie.top + movie.height)
        self.assertLessEqual(caption.top + caption.height, deck.slide_height)

    def test_video_on_the_slide_is_named_after_the_clip(self):
        # The name PowerPoint lists in its selection and animation panes.
        self.instagram_has((FIXTURES / "reel.mp4", "tinykitchen", None))

        self.cli("slide", "https://www.instagram.com/reel/DAbC123/", "--deck", self.deck)

        (movie,) = self.movies(self.opened().slides[0])
        self.assertEqual(movie.name, "tinykitchen_DAbC123.mp4")

    def test_slide_made_from_a_file_has_no_caption(self):
        self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)

        self.assertEqual([s for s in self.opened().slides[0].shapes if s.has_text_frame], [])

    def test_existing_deck_keeps_its_slides_and_size_and_gains_one(self):
        import pptx
        mine = pptx.Presentation()  # python-pptx's default deck is 4:3
        mine.slides.add_slide(mine.slide_layouts[0]).shapes.title.text = "Agenda"
        mine.save(str(self.deck))

        code, _, _ = self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)

        self.assertEqual(code, 0)
        deck = self.opened()
        self.assertEqual(len(deck.slides), 2)
        self.assertEqual(deck.slides[0].shapes.title.text, "Agenda")
        self.assertEqual(len(self.movies(deck.slides[1])), 1)
        self.assertAlmostEqual(deck.slide_width / deck.slide_height, 4 / 3, places=2)

    def test_deck_without_a_blank_layout_gets_a_slide_with_no_empty_placeholders(self):
        import pptx
        mine = pptx.Presentation()
        blank = next(layout for layout in mine.slide_layouts if layout.name == "Blank")
        mine.slide_layouts.remove(blank)
        mine.save(str(self.deck))

        code, _, _ = self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)

        self.assertEqual(code, 0)
        self.assertEqual(len(self.opened().slides[0].placeholders), 0)

    def test_each_source_gets_its_own_slide_in_the_order_given(self):
        self.cli("slide", FIXTURES / "reel.mp4", FIXTURES / "silent.mkv", "--deck", self.deck)

        deck = self.opened()
        self.assertEqual([len(self.movies(slide)) for slide in deck.slides], [1, 1])
        self.assertEqual(len(self.embedded_videos()), 2)

    def test_poster_is_one_second_in_unless_another_moment_is_given(self):
        self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)
        self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck, "--poster", "0:03")

        first, second = self.opened().slides
        self.assertEqual((self.poster_colour(first), self.poster_colour(second)), ("red", "blue"))

    def test_trim_applies_to_the_embedded_video(self):
        self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck, "--start", "1", "--end", "3")

        (video,) = self.embedded_videos()
        self.assertAlmostEqual(described(video)["duration"], 2.0, delta=0.15)

    def test_deck_that_is_not_a_pptx_is_refused(self):
        code, _, err = self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.tmp / "talk.ppt")

        self.assertEqual(code, 1)
        self.assertIn(".pptx", err)
        self.assertFalse((self.tmp / "talk.ppt").exists())

    def test_deck_that_powerpoint_could_not_open_either_is_reported_and_left_alone(self):
        self.deck.write_text("not really a presentation")

        code, _, err = self.cli("slide", FIXTURES / "reel.mp4", "--deck", self.deck)

        self.assertEqual(code, 1)
        self.assertIn("talk.pptx", err)
        self.assertEqual(self.deck.read_text(), "not really a presentation")

    def test_run_in_which_every_source_fails_leaves_the_deck_as_it_was(self):
        import pptx
        pptx.Presentation().save(str(self.deck))
        before = self.deck.read_bytes()

        code, _, _ = self.cli("slide", "https://www.instagram.com/someuser/", "--deck", self.deck)

        self.assertEqual(code, 1)
        self.assertEqual(self.deck.read_bytes(), before)

    def test_run_in_which_one_source_fails_still_saves_the_slides_that_worked(self):
        code, _, _ = self.cli("slide", "https://www.instagram.com/someuser/", FIXTURES / "reel.mp4", "--deck", self.deck)

        self.assertEqual(code, 1)
        self.assertEqual(len(self.opened().slides), 1)


if __name__ == "__main__":
    unittest.main()
