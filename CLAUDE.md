# Skill security

Every skill or plugin is scanned with NVIDIA SkillSpector before it is installed or run.
`tools/skillgate/skillgate.py` does the scanning, and the hooks in `.claude/settings.json`
enforce it. Details: `tools/skillgate/README.md`.

## Before installing a skill or plugin

1. Scan the source: `python3 tools/skillgate/skillgate.py scan <git URL | directory | .zip>`
2. Act on the verdict:
   - **SAFE**: install it.
   - **CAUTION**: show the user the findings. Install only if they agree.
   - **DO_NOT_INSTALL**: do not install. Tell the user what was found.
3. To add a skill to this repository's `.claude/skills/`, use
   `python3 tools/skillgate/skillgate.py install <source>`. It scans, copies, and records
   the skill in `security/skills-ledger.json`.

SAFE means no known pattern matched, not that the skill is trustworthy. Read a skill's
`SKILL.md`, scripts, and hooks before recommending it, and say where it came from.

## Reviewing a flagged skill

Read the flagged lines in context and record what you found with
`python3 tools/skillgate/skillgate.py note <key> --note "<finding>"`. A note informs the
user's decision; it does not change what the gate allows.

## Decisions that belong to the user

Do these only after the user has seen the findings and agreed:

- running `skillgate.py accept`, or `install --accept-caution`
- editing `security/skills-ledger.json` by hand
- setting `SKILLGATE_DISABLE=1`, or changing the hooks in `.claude/settings.json`

If the gate blocks something, report what it found instead of finding another route.
