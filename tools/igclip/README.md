# igclip

Gets one Instagram video into a PowerPoint deck: as a video file PowerPoint plays, as a
still image, or already placed on a slide.

```bash
# The video, as an MP4 that plays in PowerPoint on Windows and macOS
python3 tools/igclip/igclip.py video https://www.instagram.com/reel/XXXXXXXXXXX/

# Only the part from 0:05 to 0:12
python3 tools/igclip/igclip.py video https://www.instagram.com/reel/XXXXXXXXXXX/ --start 0:05 --end 0:12

# Still frames, as PNG at the video's full resolution
python3 tools/igclip/igclip.py shot https://www.instagram.com/reel/XXXXXXXXXXX/ --at 0:03 --at 0:10

# A new slide at the end of a deck, with the video embedded and a credit line under it
python3 tools/igclip/igclip.py slide https://www.instagram.com/reel/XXXXXXXXXXX/ --deck talk.pptx
```

On Windows, start it with `py tools\igclip\igclip.py ...`.

## Setup

Run it on your own computer, not in a cloud session: Instagram turns away requests from
data-centre addresses, and the login option reads your own browser's cookies.

| Needs | Install |
|---|---|
| Python 3.10 or newer | [python.org](https://www.python.org/downloads/) |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp), which does the downloading | `python3 -m pip install -U yt-dlp` |
| [ffmpeg](https://ffmpeg.org), which converts and takes the stills | `winget install ffmpeg`, `brew install ffmpeg` or `sudo apt install ffmpeg` |
| python-pptx, for the `slide` command only | `python3 -m pip install python-pptx` |

## What each command gives you

A source is the link of one reel or post, or a video file already on disk. Several sources
can be given at once; one that fails is reported and the rest still run.

| Command | Result |
|---|---|
| `video` | `instagram-clips/<account>_<post>.mp4`. H.264 video with AAC sound, the pair every PowerPoint plays. A download already in that form is copied as is; anything else is converted. With `--start` or `--end` the range is added to the name, as in `_0m05s-0m12s`. |
| `shot` | `instagram-clips/<account>_<post>_<time>.png`, one per `--at`. Without `--at`, the frame one second in. |
| `slide` | A slide added to the end of `--deck` (the deck is created, 16:9, if it does not exist). The video is embedded, sized to fit, and plays on click. `--poster` picks the frame shown before it plays. `--start` and `--end` cut it first. |

`--out FOLDER` changes where `video` and `shot` save. Times are seconds (`12.5`) or clock
times (`1:23`).

After each result the tool prints a credit line, such as
`@account on Instagram · instagram.com/reel/XXXXXXXXXXX/`. The `slide` command puts the same
line under the video.

To take stills without downloading twice, save the video first and point `shot` at the file:

```bash
python3 tools/igclip/igclip.py video https://www.instagram.com/reel/XXXXXXXXXXX/
python3 tools/igclip/igclip.py shot instagram-clips/account_XXXXXXXXXXX.mp4 --at 0:03 --at 0:07 --at 0:11
```

In a post with several items, every video is saved and numbered by its position in the
post (`_1`, `_3`). Photos are skipped.

## When Instagram asks for a login

Instagram shows some posts only to logged-in visitors and limits how many an anonymous
visitor may open. The tool then says so. Log in to Instagram in your browser and add:

```bash
python3 tools/igclip/igclip.py video <link> --cookies-from-browser firefox
```

- The cookies are read on your machine by yt-dlp and sent only to Instagram. igclip never
  asks for or stores a password.
- Firefox is the dependable choice. Chrome and Edge on Windows encrypt their cookies in a
  way yt-dlp often cannot read. `--cookies FILE` takes an exported `cookies.txt` instead.
- Requests made this way come from your account. Instagram can limit or flag an account
  that fetches many posts quickly, so use it for the few clips a deck needs.

## Limits

- **One post per link.** Profiles, stories, hashtags and audio pages are refused. So are
  `instagram.com/share/...` links: open one in a browser and copy the address it lands on.
- **It works as long as yt-dlp does.** Instagram changes its site often. When downloads
  start failing, update yt-dlp first: `python3 -m pip install -U yt-dlp`.
- **A still is a frame of the video**, not a picture of the Instagram page around it.
- **Embedded video makes the deck bigger** by the size of the video. Cut it with `--start`
  and `--end` if only a few seconds matter.
- **The posts belong to the people who made them.** Being able to download a video is not
  permission to show it. Keep the credit line, and check that your use is one the creator
  or the law allows.

## Tests

```bash
python3 -m unittest discover -s tools/igclip -v
```

The tests make their own small videos with ffmpeg and run the real yt-dlp against a web
server on localhost. Nothing in them contacts Instagram, so they do not show whether
Instagram downloads work today; only a real link does. Tests that need ffmpeg, yt-dlp or
python-pptx are skipped when that tool is not installed.
