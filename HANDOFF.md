# Handoff: igclip and the skill gate

Written 2026-12-10, when work on this branch was paused.

## Where things stand

- **igclip is built, tested and pushed.** It is a command-line tool that turns one Instagram
  reel or post into a PowerPoint-ready video, a still image, or a finished slide.
- **It has never downloaded from Instagram.** The cloud session it was built in cannot
  reach instagram.com. The first real download has to happen on a personal computer.
- **One change is applied but not committed:** accepting the `superpowers:brainstorming`
  skill in `security/skills-ledger.json`. See "Uncommitted change" below.
- **No pull request exists.** None was asked for.

| | |
|---|---|
| Branch | `claude/trusting-hawking-xtdsrl` |
| Last code commit | `0e91960` Add igclip: get one Instagram video into a PowerPoint deck (pushed) |
| Left uncommitted | `security/skills-ledger.json`, in the session's working tree only |

## What igclip is

Everything lives in `tools/igclip/`:

| File | What it holds |
|---|---|
| `igclip.py` | The tool. One file, standard library only. |
| `README.md` | Setup, the three commands, login options, limits. Start here to use it. |
| `test_igclip.py` | 59 tests. |

It has three commands. Each takes the link of a single reel or post, or a video file on disk.

- `video` saves an MP4 in H.264 with AAC sound. `--start` and `--end` cut it.
- `shot` saves still frames as PNG. `--at` picks the moment.
- `slide` adds a slide with the video embedded and a credit line to a `.pptx`.

It calls two outside programs: `yt-dlp` downloads and `ffmpeg` converts. `slide` also needs
the `python-pptx` package. None of these is vendored or pinned in the repository; the
README lists the install commands.

## What has been checked, and what has not

Checked on 2026-12-10 in the cloud session:

- `python3 -m unittest discover -s tools/igclip`: 59 tests pass on Python 3.13. On 3.11 and
  3.12 they pass with the slide tests skipped, because `python-pptx` is not installed there.
- `python3 -m unittest discover -s tools/skillgate`: 35 tests pass, so the existing tool is
  unaffected.
- The download step runs the real `yt-dlp` against a web server on localhost, including a
  cookie-protected path.
- A generated deck was read back with `python-pptx` and rendered with LibreOffice. The
  video sits centred, keeps its proportions, and the credit line is under it.

Not checked:

- **A real Instagram download.** A real link reached yt-dlp's Instagram extractor and
  stopped at the session's network proxy. Whether Instagram serves the video, asks for a
  login, or has changed its site since yt-dlp's last release is unknown.
- **Playback inside PowerPoint.** The slide has the parts PowerPoint needs (embedded media,
  poster image, click-to-play timing), but nobody has opened it in PowerPoint.
- **Windows and macOS.** All runs were on Linux.

## Next steps

1. On a personal computer, install `yt-dlp` and `ffmpeg`, then run
   `python3 tools/igclip/igclip.py video <link to a public reel>`.
   If Instagram asks for a login, add `--cookies-from-browser firefox`.
   If it fails some other way, update yt-dlp first.
2. Run `slide` on the same link and open the deck in PowerPoint. Confirm the video plays.
3. Decide what to do with the uncommitted ledger change (next section).
4. Open a pull request when the first two steps work.

Things that were considered and left out, in case they are wanted later:

- A capture of the Instagram page itself (username, caption, likes). `shot` gives a frame
  of the video only.
- Following `instagram.com/share/...` links. They are refused with a message that says to
  copy the address the link lands on.
- A CI job for the igclip tests. `.github/workflows/skill-security.yml` covers skillgate only.

## Uncommitted change: the brainstorming skill

The skill gate blocked `superpowers:brainstorming` (SkillSpector: DO_NOT_INSTALL, 52/100).
The repository owner saw the findings on 2026-12-10 and agreed to accept it. The findings,
read in context:

- `rm -f` in `scripts/stop-server.sh` deletes the skill's own state file.
- `nohup` and `disown` in `scripts/start-server.sh` keep an optional local preview server
  running. It binds to 127.0.0.1 by default, needs a key, makes no outbound connections,
  and is started only after the user agrees to it.
- The skill declares no tool scope although its scripts use the shell and the network.

`python3 tools/skillgate/skillgate.py accept plugin:superpowers/brainstorming` was run and
the ledger now says `accepted`. The commit and push of that change were then blocked by the
session's permission check, so the change exists only in the working tree of the session
it was made in. A fresh checkout still has the skill as `needs-review`.

To finish it from a checkout that has the change:

```bash
git add security/skills-ledger.json
git commit -m "Accept the superpowers brainstorming skill in the skill ledger"
git push -u origin claude/trusting-hawking-xtdsrl
```

From a fresh checkout, run the `accept` command above first. It needs `--note` with the
reason only if the entry has no note; this one has.

One caution carried in the ledger note: the skill's documentation suggests starting its
preview server with `--host 0.0.0.0` when run in a container. Ask the owner before doing that.

## Skill gate status on 2026-12-10

Reported by the gate at session start. These lists change as account skills update.

- Not yet scanned (new or changed since the last audit): `account/artifact-emulator`,
  `account/built-in-browser`, `account/chrome-browser`, `account/computer-use`,
  `account/docx`, `account/google-workspace`, `account/import-memory`, `account/pdf`,
  `account/pptx`, `account/skill-creator`, `account/xlsx`.
- Flagged and waiting for the owner: three `bio-research` skills, `user/session-start-hook`,
  and these `superpowers` skills: `diagnosing-superpowers`, `executing-plans`,
  `subagent-driven-development`, `systematic-debugging`, `using-superpowers`,
  `writing-skills`.

`python3 tools/skillgate/skillgate.py audit` scans everything.

## How the tool was built, for whoever changes it

- **Tests came first.** Each behaviour has a test that was seen failing before the code
  existed. The suite was also checked by breaking the code 22 ways, one at a time; every
  break is caught.
- **The download is the only stubbed part.** Command-level tests replace `fetch` with a
  stand-in that hands over a local video. `fetch` itself is tested with the real yt-dlp
  against localhost. One test uses a small stand-in for yt-dlp to imitate a post that mixes
  photos and videos, which cannot be produced offline any other way.
- **A video already in H.264 and AAC is copied, not re-encoded.** Cutting always re-encodes,
  so the cut lands on the exact frame.
- **One post per link is deliberate.** Profiles, stories and hashtags are refused, which
  keeps the tool away from bulk downloading.
- **yt-dlp's error text is mapped to advice** in `explain_failure`. The test fixtures are
  yt-dlp's real messages as of version 2026.10.26; if yt-dlp rewords them, the advice falls
  back to "update yt-dlp" and still shows the original message.
