# skillgate

Puts an [NVIDIA SkillSpector](https://github.com/NVIDIA/skillspector) scan in front of
agent skills: before one is installed, and before one is used.

SkillSpector reads a skill's `SKILL.md`, scripts, and references and reports a risk score
and a recommendation. It never runs the skill. skillgate turns that recommendation into
an action:

| SkillSpector says | skillgate does |
|---|---|
| `SAFE` (score 0-20) | allow |
| `CAUTION` (21-50) | ask you |
| `DO_NOT_INSTALL` (51-100) | block |

## Where it checks

| When | What happens | How |
|---|---|---|
| A command installs a skill or plugin (`npx skills add`, `claude plugin install`, `git clone` or `cp` into a skills directory, ...) | Blocked unless the source was scanned in the last 24 hours, then follows the verdict | `PreToolUse` hook on `Bash` |
| Claude invokes a skill | The skill's files are hashed and looked up in the ledger. Unknown or changed skills are scanned on the spot | `PreToolUse` hook on `Skill` |
| A session starts | Installed skills are compared with the ledger. Anything new or changed is reported | `SessionStart` hook |
| A pull request touches `.claude/skills/` | Skills in the repository are scanned; a flagged, unreviewed skill fails the check | `.github/workflows/skill-security.yml` |

The second row is what covers skills and plugins you enable on claude.ai. Those sync
into a session before any command runs, so there is no install step to intercept; the
check happens the first time each one is used.

## Commands

```bash
# Scan a source. Exit code: 0 SAFE, 10 CAUTION, 20 DO_NOT_INSTALL, 2 error.
python3 tools/skillgate/skillgate.py scan https://github.com/owner/repo
python3 tools/skillgate/skillgate.py scan https://github.com/owner/repo/tree/main/skills/pdf
python3 tools/skillgate/skillgate.py scan ./downloaded-skill
python3 tools/skillgate/skillgate.py scan ./skill.zip

# An installer that takes a name rather than a URL: scan the repository, give the name as an alias.
python3 tools/skillgate/skillgate.py scan https://github.com/owner/plugin --alias plugin@marketplace

# Scan, then copy into .claude/skills/ and record in the ledger.
python3 tools/skillgate/skillgate.py install https://github.com/owner/repo

# Scan everything installed. --write-ledger records the results.
python3 tools/skillgate/skillgate.py audit --write-ledger --report security/audits/$(date +%F).md

# Fast check, no scanning: which installed skills are not covered by the ledger?
python3 tools/skillgate/skillgate.py verify

# A reviewer (Claude included) writes down what the findings turned out to be.
# This does not change what the gate does.
python3 tools/skillgate/skillgate.py note account/docx --note "rm -f targets its own output file"

# The owner decides. accept reuses the reviewer's note if there is one.
python3 tools/skillgate/skillgate.py accept account/docx
python3 tools/skillgate/skillgate.py block plugin:foo/bar --note "posts files to an unknown host"
```

Reviewing and deciding are separate on purpose. Claude can read the findings and leave a
note; `accept` goes through a permission prompt, so a flagged skill is only ever cleared
by you.

Remote sources are cloned or unpacked into `~/.cache/skillgate/quarantine/`, never into a
skills directory. A source with several skills is scanned skill by skill, and the worst
result decides. A plugin's `hooks/`, `commands/`, and `agents/` directories are scanned
too, because they run without any skill being invoked.

## The ledger

`security/skills-ledger.json` has one entry per audited skill:

```json
"plugin:superpowers/brainstorming": {
  "sha256": "…",                    // hash of every file in the skill
  "recommendation": "DO_NOT_INSTALL",
  "score": 52,
  "decision": "needs-review",       // approved | accepted | needs-review | blocked
  "note": "what a reviewer found when reading the flagged lines",
  "reviewed_by": "who wrote the note"
}
```

- `approved`: SkillSpector said SAFE.
- `accepted`: SkillSpector flagged it and the owner accepted it.
- `needs-review`: flagged and not accepted. CAUTION asks each time, DO_NOT_INSTALL
  blocks. A review note, if present, is shown with the prompt.
- `blocked`: never allowed.

An entry applies only to the exact bytes it was made from. Change one file in a skill
and its entry no longer matches, so the skill is scanned again and an earlier `accepted`
does not carry over. Entries are keyed by where the skill comes from (`account/…`,
`plugin:<name>/…`, `user/…`, `project/…`), not by machine paths.

## Settings

| Variable | Effect |
|---|---|
| `SKILLGATE_DISABLE=1` | Hooks do nothing. Set it in `.claude/settings.local.json` under `env` if the gate itself breaks. |
| `SKILLGATE_SKILLSPECTOR_REF` | SkillSpector commit to install. Default is v2.12.0. |
| `SKILLGATE_LEDGER`, `SKILLGATE_CACHE_DIR` | Override the ledger and cache locations. |

SkillSpector is installed on first use with `uv tool install` (or `pipx`), pinned to one
commit so results do not shift between sessions. Scans are static (`--no-llm`), so skill
contents stay on the machine. Add `--llm` to `scan` or `audit` to run SkillSpector's
second, LLM stage as well; it reads `SKILLSPECTOR_PROVIDER` and that provider's
credentials, and it sends file contents to that provider.

## Limits

- **Static scanning over-flags.** It matches patterns and cannot judge intent. In the
  first audit here, 18 of 36 installed skills were flagged and none was malicious: the
  matches were things like `rm -f ../out.docx` and a skill about writing skills
  containing the words "write skill". Expect to review findings, not to trust the score.
- **It also under-detects.** A skill that asks for something harmful in plain,
  unremarkable prose can pass. SAFE means no known pattern matched.
- **Dependency lookups need `api.osv.dev`.** Without network access to it, SkillSpector
  falls back to a small built-in list of known-vulnerable packages.
- **The install hook reads command text.** It recognises common installers and writes
  into skills directories. It will not see an install hidden inside a script. The
  use-time check does not depend on how a skill arrived, which is why both exist.
- **Skills you type as `/name` yourself** load without the `Skill` tool, so the use-time
  hook does not see them. The session-start report still lists them if they are new.
- **This is a guardrail, not a sandbox.** Anything with shell access can edit the ledger
  or the hooks. It stops unreviewed skills from being installed or run by accident.

## Other checks worth knowing

- **A second scanner.** [Cisco's skill-scanner](https://github.com/cisco-ai-defense/skill-scanner)
  (`cisco-ai-skill-scanner` on PyPI) and [Snyk's agent-scan](https://github.com/snyk/agent-scan)
  (`uvx snyk-agent-scan@latest`) cover the same ground with different rules. Snyk's
  sends skill contents to Snyk.
- **Registry audits.** [skills.sh](https://www.skills.sh/audits) shows Pass/Warn/Fail from
  three auditors on each skill page. Check it before installing from there.
- **Ordinary code tools on bundled scripts**: Semgrep or Bandit for the code, gitleaks
  for secrets, `pip-audit`, `npm audit` or OSV-Scanner for dependencies.
- **Provenance.** Prefer first-party catalogs, pin plugins to a commit, and read the diff
  when a skill updates.
- **Containment.** A scan lowers the odds; limits on what a session can reach bound the
  damage. The cloud environment's network allowlist and Claude Code's permission rules
  do that regardless of what any scanner says.

## Tests

```bash
python3 -m unittest discover -s tools/skillgate -v
```

The last three tests run the real scanner and are skipped when it is not installed.
