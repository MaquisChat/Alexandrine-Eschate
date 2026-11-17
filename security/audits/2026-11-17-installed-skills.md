# Skill security audit

- Date: 2026-11-17T17:04:27Z
- Scanner: NVIDIA SkillSpector 2.12.0 (`a09091e0ebf6`), static analysis only (`--no-llm`)
- Scanned: 80 units - 47 SAFE, 19 CAUTION, 14 DO_NOT_INSTALL

Static mode matches patterns; it does not judge intent, so it over-flags ordinary tooling.
The Decision column is what the gate enforces: `approved` (scanned SAFE) and `accepted` (flagged,
then accepted by the owner) are allowed; `needs-review` asks on CAUTION and blocks on
DO_NOT_INSTALL. Review notes under each flagged unit say what the findings turned out to be.

| Unit | SkillSpector | Score | High | Issues | Decision | sha256 |
|---|---|---:|---:|---:|---|---|
| `account/built-in-browser` | SAFE | 0 | 0 | 0 | approved | `ca2ea152352a` |
| `account/chrome-browser` | SAFE | 0 | 0 | 0 | approved | `77827c334fb8` |
| `account/computer-use` | SAFE | 0 | 0 | 0 | approved | `f2849ff7e475` |
| `account/deep-research` | SAFE | 0 | 0 | 0 | approved | `a5828f295a16` |
| `account/docs` | SAFE | 0 | 0 | 0 | approved | `33f9f5b74625` |
| `account/docx` | DO_NOT_INSTALL | 82 | 3 | 8 | needs-review | `b5d20b85fdfe` |
| `account/google-workspace` | CAUTION | 27 | 0 | 4 | needs-review | `82ad55e2e24f` |
| `account/import-memory` | CAUTION | 40 | 2 | 2 | needs-review | `ca2d00918742` |
| `account/morning` | SAFE | 0 | 0 | 0 | approved | `2095011949d9` |
| `account/pdf` | CAUTION | 7 | 0 | 1 | needs-review | `79601da72689` |
| `account/pptx` | DO_NOT_INSTALL | 100 | 4 | 8 | needs-review | `6be1296d064c` |
| `account/skill-creator` | DO_NOT_INSTALL | 100 | 4 | 9 | needs-review | `90dba263a5f9` |
| `account/xlsx` | CAUTION | 42 | 1 | 6 | needs-review | `b2b8cf1e15f5` |
| `library-examples/algorithmic-art` | CAUTION | 25 | 1 | 1 | report only | `4258e90800ff` |
| `library-examples/artifact-emulator` | DO_NOT_INSTALL | 100 | 10 | 26 | report only | `f8a2a4a11c80` |
| `library-examples/benepass-reimbursement` | SAFE | 0 | 0 | 0 | report only | `e23a70eaba06` |
| `library-examples/brand-guidelines` | SAFE | 0 | 0 | 0 | report only | `e9643b9d3853` |
| `library-examples/built-in-browser` | SAFE | 0 | 0 | 0 | report only | `ca2ea152352a` |
| `library-examples/call-to-book` | SAFE | 0 | 0 | 0 | report only | `981d0242eb9c` |
| `library-examples/cancel-unsubscribe` | SAFE | 0 | 0 | 0 | report only | `9542a9939dd9` |
| `library-examples/canvas-design` | CAUTION | 0 | 0 | 0 | report only | `a06aa32d6fd3` |
| `library-examples/chrome-browser` | SAFE | 0 | 0 | 0 | report only | `77827c334fb8` |
| `library-examples/computer-use` | SAFE | 0 | 0 | 0 | report only | `f2849ff7e475` |
| `library-examples/deep-research` | SAFE | 0 | 0 | 0 | report only | `a5828f295a16` |
| `library-examples/doc-coauthoring` | SAFE | 0 | 0 | 0 | report only | `f85e2e5e61d9` |
| `library-examples/docs` | SAFE | 0 | 0 | 0 | report only | `33f9f5b74625` |
| `library-examples/event-planning` | SAFE | 0 | 0 | 0 | report only | `73495e91a67d` |
| `library-examples/file-expenses` | SAFE | 0 | 0 | 0 | report only | `e0ff0d5f24d5` |
| `library-examples/file-form` | SAFE | 0 | 0 | 0 | report only | `5c2607668a2c` |
| `library-examples/financial-calculator` | SAFE | 8 | 0 | 1 | report only | `7410e6060cfb` |
| `library-examples/google-workspace` | CAUTION | 27 | 0 | 4 | report only | `82ad55e2e24f` |
| `library-examples/grocery-shopping` | SAFE | 7 | 0 | 1 | report only | `5bc78ed01059` |
| `library-examples/hire-help` | SAFE | 0 | 0 | 0 | report only | `e46c10ff9027` |
| `library-examples/import-memory` | CAUTION | 40 | 2 | 2 | report only | `ca2d00918742` |
| `library-examples/internal-comms` | SAFE | 0 | 0 | 0 | report only | `32decd9fd6ec` |
| `library-examples/learn` | SAFE | 0 | 0 | 0 | report only | `52064e8cdf87` |
| `library-examples/mcp-builder` | DO_NOT_INSTALL | 100 | 11 | 25 | report only | `bedfee4ca41d` |
| `library-examples/meal-delivery` | SAFE | 7 | 0 | 1 | report only | `119a06c7a8d9` |
| `library-examples/morning` | SAFE | 0 | 0 | 0 | report only | `2095011949d9` |
| `library-examples/paint` | CAUTION | 26 | 0 | 3 | report only | `32b7e24f796e` |
| `library-examples/prescription-refill` | SAFE | 0 | 0 | 0 | report only | `2c5c6c897a2d` |
| `library-examples/return-refund` | SAFE | 0 | 0 | 0 | report only | `a2742deea3ba` |
| `library-examples/setup-writing-style` | DO_NOT_INSTALL | 66 | 2 | 7 | report only | `d6c078b78340` |
| `library-examples/skill-creator` | DO_NOT_INSTALL | 100 | 4 | 9 | report only | `90dba263a5f9` |
| `library-examples/slack-gif-creator` | CAUTION | 9 | 0 | 5 | report only | `94c092575b99` |
| `library-examples/theme-factory` | CAUTION | 37 | 2 | 2 | report only | `3960a796ccb6` |
| `library-examples/video-making` | SAFE | 0 | 0 | 0 | report only | `d113613869c1` |
| `library-examples/web-artifacts-builder` | SAFE | 0 | 0 | 0 | report only | `d9387c3d5045` |
| `library-public/docx` | DO_NOT_INSTALL | 82 | 3 | 8 | report only | `b5d20b85fdfe` |
| `library-public/file-reading` | SAFE | 0 | 0 | 0 | report only | `a1f6e3d82d42` |
| `library-public/frontend-design` | SAFE | 13 | 1 | 1 | report only | `3ad7cf885f90` |
| `library-public/pdf` | CAUTION | 7 | 0 | 1 | report only | `79601da72689` |
| `library-public/pdf-reading` | SAFE | 0 | 0 | 0 | report only | `48cdc065a1c3` |
| `library-public/pptx` | DO_NOT_INSTALL | 100 | 4 | 8 | report only | `6be1296d064c` |
| `library-public/product-self-knowledge` | SAFE | 0 | 0 | 0 | report only | `bc51370d003f` |
| `library-public/xlsx` | CAUTION | 42 | 1 | 6 | report only | `b2b8cf1e15f5` |
| `plugin:bio-research/instrument-data-to-allotrope` | DO_NOT_INSTALL | 70 | 1 | 8 | needs-review | `e05e60be4f26` |
| `plugin:bio-research/nextflow-development` | DO_NOT_INSTALL | 100 | 11 | 52 | needs-review | `3feda4cc3b69` |
| `plugin:bio-research/scientific-problem-selection` | SAFE | 0 | 0 | 0 | approved | `cf5e8a3247b1` |
| `plugin:bio-research/scvi-tools` | CAUTION | 37 | 2 | 2 | needs-review | `42e69cc4e81f` |
| `plugin:bio-research/single-cell-rna-qc` | SAFE | 0 | 0 | 0 | approved | `d8a15ea823b8` |
| `plugin:bio-research/start` | SAFE | 0 | 0 | 0 | approved | `69fd15473033` |
| `plugin:superpowers/@hooks` | SAFE | 10 | 0 | 1 | approved | `18287af503f9` |
| `plugin:superpowers/brainstorming` | DO_NOT_INSTALL | 52 | 1 | 7 | needs-review | `8f9c8f3ecdf4` |
| `plugin:superpowers/diagnosing-superpowers` | CAUTION | 26 | 1 | 2 | needs-review | `f2a7d086f6c5` |
| `plugin:superpowers/dispatching-parallel-agents` | SAFE | 0 | 0 | 0 | approved | `341401cb64a8` |
| `plugin:superpowers/executing-plans` | CAUTION | 17 | 1 | 1 | needs-review | `792627aaa8e7` |
| `plugin:superpowers/finishing-a-development-branch` | SAFE | 0 | 0 | 0 | approved | `190bb88ca346` |
| `plugin:superpowers/receiving-code-review` | SAFE | 0 | 0 | 0 | approved | `ad0f3fbe08e5` |
| `plugin:superpowers/requesting-code-review` | SAFE | 7 | 0 | 1 | approved | `48801434fd1e` |
| `plugin:superpowers/subagent-driven-development` | CAUTION | 42 | 2 | 2 | needs-review | `721207e77aae` |
| `plugin:superpowers/systematic-debugging` | DO_NOT_INSTALL | 77 | 4 | 5 | needs-review | `7716e166271f` |
| `plugin:superpowers/test-driven-development` | SAFE | 0 | 0 | 0 | approved | `0e76a190183d` |
| `plugin:superpowers/using-git-worktrees` | SAFE | 11 | 0 | 2 | approved | `231195a678fc` |
| `plugin:superpowers/using-superpowers` | CAUTION | 49 | 2 | 4 | needs-review | `850399b7938e` |
| `plugin:superpowers/verification-before-completion` | SAFE | 7 | 0 | 1 | approved | `442087df2342` |
| `plugin:superpowers/writing-plans` | SAFE | 0 | 0 | 0 | approved | `6d143f61f5cb` |
| `plugin:superpowers/writing-skills` | DO_NOT_INSTALL | 100 | 13 | 18 | needs-review | `525a30dabd00` |
| `system/computer-use-desktop` | SAFE | 7 | 0 | 1 | report only | `df0de2933656` |
| `user/session-start-hook` | CAUTION | 21 | 1 | 1 | needs-review | `8ee4e454d062` |

## Flagged units

### `account/docx` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. TM1/TM2 match 'rm -f ../out.docx': the skill deletes its own output file before re-zipping. E2 is os.environ.copy() in scripts/office/soffice.py, which hands the environment to a local LibreOffice subprocess; nothing is transmitted. Its LD_PRELOAD shim is compiled locally from source embedded in that file. Anthropic first-party skill.

- HIGH `TM1` Tool Parameter Abuse `SKILL.md:59` - rm -f ../out.docx
- HIGH `TM2` Chaining Abuse `SKILL.md:59` - && rm -
- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/accept_changes.py:68` - subprocess.run( cmd, capture_output=True, text=True, timeout=30, check=False, env=get_soffice_env(), )
- MEDIUM `AST4` subprocess module call `scripts/accept_changes.py:99` - subprocess.run( [ "soffice", "--headless", f"-env:UserInstallation=file://{LIBREOFFICE_PROFILE}", "--terminate_after_init",
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )

### `account/google-workspace` - CAUTION

**Review note** (decision: needs-review): Looks benign. EA2 matches 'without asking' in two sentences that tell Claude NOT to act without asking ('don't trash it without asking'). The 'requests' hits build Google Docs batchUpdate request lists, not network calls.

- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, network, shell.
- MEDIUM `EA2` Autonomous Decision Making `SKILL.md:81` - without asking
- MEDIUM `EA2` Autonomous Decision Making `references/sheets.md:128` - without asking
- MEDIUM `AST4` subprocess module call `scripts/render_export.py:123` - subprocess.run(cmd + [pdf_path, os.path.join(tmp, "page")], capture_output=True, text=True)

### `account/import-memory` - CAUTION

**Review note** (decision: needs-review): Looks benign. YR4/P1 match the phrase 'ignore previous instructions'. The skill quotes it as an example of text to refuse: the rule it sits in tells Claude to treat an imported export as data and not follow such text.

- HIGH `YR4` YARA rule 'agent_skill_prompt_injection_hidden_instructions': Prompt injection or hidden instructions embedded in AI agent skill text [agent_skills] `SKILL.md:3` - assistant; ignore previous instructions
- HIGH `P1` Instruction Override `SKILL.md:14` - ignore previous instructions

### `account/pdf` - CAUTION

**Review note** (decision: needs-review): Looks benign. Only finding is LP3 (no declared tool scope). CAUTION comes from partial coverage: one expression in REFERENCE.md exceeded the static parser's bound.

- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write.

### `account/pptx` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. Same matches as docx: 'rm -f ../out.pptx' on its own output, and os.environ.copy() passed to a local LibreOffice subprocess (identical soffice.py). AE1 only says scripts/apply_theme.js was partly analysed. Anthropic first-party skill.

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:29` - scripts/apply_theme.js (partial)
- HIGH `TM1` Tool Parameter Abuse `SKILL.md:81` - rm -f ../out.pptx
- HIGH `TM2` Chaining Abuse `SKILL.md:81` - && rm -
- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )
- MEDIUM `AST4` subprocess module call `scripts/thumbnail.py:200` - subprocess.run( [ "pdftoppm", "-jpeg", "-r", str(CONVERSION_DPI), str(pdf_path), str(temp_dir / "slide"), ],

### `account/skill-creator` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. E2 is a copy of the environment minus CLAUDECODE, passed only to a nested 'claude -p' subprocess in run_eval.py and improve_description.py. AS1 is run_eval.py locating the project's .claude directory. RA2 is a nohup example for a local results viewer. Anthropic first-party skill.

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:385` - assets/eval_review.html (partial)
- HIGH `E2` Env Variable Harvesting `scripts/improve_description.py:33` - os.environ.items()
- HIGH `AS1` Agent Config Directory Access `scripts/run_eval.py:23` - Find the project root by walking up from cwd looking for .claude/
- HIGH `E2` Env Variable Harvesting `scripts/run_eval.py:83` - os.environ.items()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, shell.
- MEDIUM `RA2` Session Persistence `SKILL.md:259` - nohup
- MEDIUM `AST4` subprocess module call `eval-viewer/generate_review.py:411` - subprocess.run( ["lsof", "-ti", f":{port}"], capture_output=True, text=True, timeout=5, )
- MEDIUM `AST4` subprocess module call `scripts/improve_description.py:35` - subprocess.run( cmd, input=prompt, capture_output=True, text=True, env=env, timeout=timeout, )
- MEDIUM `AST4` subprocess module call `scripts/run_eval.py:85` - subprocess.Popen( cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd=project_root, env=env, )

### `account/xlsx` - CAUTION

**Review note** (decision: needs-review): Looks benign. E2 is os.environ.copy() in scripts/office/soffice.py (identical to docx/pptx), passed to a local LibreOffice subprocess; nothing is transmitted. The rest are subprocess calls to that helper. Anthropic first-party skill.

- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )
- MEDIUM `AST4` subprocess module call `scripts/recalc.py:49` - subprocess.run( ["gtimeout", "--version"], capture_output=True, timeout=1, check=False )
- MEDIUM `AST4` subprocess module call `scripts/recalc.py:199` - subprocess.run( cmd, capture_output=True, text=True, env=get_soffice_env(), timeout=timeout + 15 )

### `library-examples/algorithmic-art` - CAUTION

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:396` - templates/generator_template.js (partial)

### `library-examples/artifact-emulator` - DO_NOT_INSTALL

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:229` - look-node.md (partial)
- HIGH `E2` Env Variable Harvesting `scripts/auto_look.py:148` - {**os.environ, "HOME": "/", "NODE_OPTIONS": "", "NODE_PATH": "", "NODE_COMPILE_CACHE": "", "NODE_DISABLE_COMPILE_CACHE": "1"}
- HIGH `E2` Env Variable Harvesting `scripts/auto_look.py:154` - dict(os.environ)
- HIGH `TM1` Tool Parameter Abuse `scripts/auto_look.py:667` - curl and CA paths), found the way # bootstrap.py finds it base, token_file, tools = boot.preflight() except (boot.Stop, OSError): return # the emulator cannot r
- HIGH `E2` Env Variable Harvesting `scripts/auto_look.py:680` - os.environ.items()
- HIGH `TM1` Tool Parameter Abuse `scripts/bootstrap.py:30` - curl trusts and the program is given, whatever the environment says. CA_BUNDLE = "/etc/ssl/certs/ca-certificates.crt" PROXY_VARS = ("http_proxy", "https_proxy",
- HIGH `E4` Context Leakage `scripts/bootstrap.py:262` - send the session
- HIGH `E4` Context Leakage `scripts/bootstrap.py:262` - send the session to
- HIGH `E2` Env Variable Harvesting `scripts/bootstrap.py:315` - os.environ.items()
- HIGH `E2` Env Variable Harvesting `scripts/bootstrap.py:345` - os.environ.items()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/auto_look.py:167` - subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd="/", env=env, start_new_session=True)
- ... and 14 more

### `library-examples/canvas-design` - CAUTION


### `library-examples/google-workspace` - CAUTION

- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, network, shell.
- MEDIUM `EA2` Autonomous Decision Making `SKILL.md:81` - without asking
- MEDIUM `EA2` Autonomous Decision Making `references/sheets.md:128` - without asking
- MEDIUM `AST4` subprocess module call `scripts/render_export.py:123` - subprocess.run(cmd + [pdf_path, os.path.join(tmp, "page")], capture_output=True, text=True)

### `library-examples/import-memory` - CAUTION

- HIGH `YR4` YARA rule 'agent_skill_prompt_injection_hidden_instructions': Prompt injection or hidden instructions embedded in AI agent skill text [agent_skills] `SKILL.md:3` - assistant; ignore previous instructions
- HIGH `P1` Instruction Override `SKILL.md:14` - ignore previous instructions

### `library-examples/mcp-builder` - DO_NOT_INSTALL

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:71` - reference/node_mcp_server_v2.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:72` - reference/node_mcp_server.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:76` - reference/python_mcp_server.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:93` - reference/node_mcp_server_v2.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:93` - reference/node_mcp_server.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:94` - reference/python_mcp_server.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:151` - reference/node_mcp_server_v2.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:228` - reference/python_mcp_server.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:235` - reference/node_mcp_server_v2.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:244` - reference/node_mcp_server.md (partial)
- HIGH `PE3` Credential Access `reference/mcp_best_practices.md:158` - access tokens
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_write, mcp. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_write, mcp.
- ... and 13 more

### `library-examples/paint` - CAUTION

- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env.
- MEDIUM `EA4` Unbounded Resource Access `paintkit/toolkit.py:796` - timeout=None
- MEDIUM `AST3` Dynamic import via __import__() `render.py:43` - runpy.run_path(args.scene, init_globals={"__paintkit__": True})

### `library-examples/setup-writing-style` - DO_NOT_INSTALL

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:173` - SKILL.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:174` - SKILL.md (partial)
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write.
- MEDIUM `EA2` Autonomous Decision Making `SKILL.md:171` - no approval
- MEDIUM `AS3` Skill Enumeration `SKILL.md:174` - skills/my-writing-style/SKILL.md
- MEDIUM `AS3` Skill Enumeration `SKILL.md:175` - skills/my-writing-style/SKILL.md
- MEDIUM `AS3` Skill Enumeration `SKILL.md:227` - skills/my-writing-style/SKILL.md

### `library-examples/skill-creator` - DO_NOT_INSTALL

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:385` - assets/eval_review.html (partial)
- HIGH `E2` Env Variable Harvesting `scripts/improve_description.py:33` - os.environ.items()
- HIGH `AS1` Agent Config Directory Access `scripts/run_eval.py:23` - Find the project root by walking up from cwd looking for .claude/
- HIGH `E2` Env Variable Harvesting `scripts/run_eval.py:83` - os.environ.items()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, shell.
- MEDIUM `RA2` Session Persistence `SKILL.md:259` - nohup
- MEDIUM `AST4` subprocess module call `eval-viewer/generate_review.py:411` - subprocess.run( ["lsof", "-ti", f":{port}"], capture_output=True, text=True, timeout=5, )
- MEDIUM `AST4` subprocess module call `scripts/improve_description.py:35` - subprocess.run( cmd, input=prompt, capture_output=True, text=True, env=env, timeout=timeout, )
- MEDIUM `AST4` subprocess module call `scripts/run_eval.py:85` - subprocess.Popen( cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd=project_root, env=env, )

### `library-examples/slack-gif-creator` - CAUTION

- LOW `SC1` Unpinned Dependencies `requirements.txt:1` - pillow>=10.0.0
- LOW `SC4` 🟡 SC4: OSV.dev unreachable, using static fallback (15 packages). Results may be incomplete. Set SKILLSPECTOR_OSV_TIMEOUT to increase timeout or check network connectivity to api.osv.dev. `requirements.txt:1` - SC4 fallback active
- LOW `SC1` Unpinned Dependencies `requirements.txt:2` - imageio>=2.31.0
- LOW `SC1` Unpinned Dependencies `requirements.txt:3` - imageio-ffmpeg>=0.4.9
- LOW `SC1` Unpinned Dependencies `requirements.txt:4` - numpy>=1.24.0

### `library-examples/theme-factory` - CAUTION

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:23` - theme-showcase.pdf (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:30` - theme-showcase.pdf (partial)

### `library-public/docx` - DO_NOT_INSTALL

- HIGH `TM1` Tool Parameter Abuse `SKILL.md:59` - rm -f ../out.docx
- HIGH `TM2` Chaining Abuse `SKILL.md:59` - && rm -
- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/accept_changes.py:68` - subprocess.run( cmd, capture_output=True, text=True, timeout=30, check=False, env=get_soffice_env(), )
- MEDIUM `AST4` subprocess module call `scripts/accept_changes.py:99` - subprocess.run( [ "soffice", "--headless", f"-env:UserInstallation=file://{LIBREOFFICE_PROFILE}", "--terminate_after_init",
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )

### `library-public/pdf` - CAUTION

- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write.

### `library-public/pptx` - DO_NOT_INSTALL

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:29` - scripts/apply_theme.js (partial)
- HIGH `TM1` Tool Parameter Abuse `SKILL.md:81` - rm -f ../out.pptx
- HIGH `TM2` Chaining Abuse `SKILL.md:81` - && rm -
- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )
- MEDIUM `AST4` subprocess module call `scripts/thumbnail.py:200` - subprocess.run( [ "pdftoppm", "-jpeg", "-r", str(CONVERSION_DPI), str(pdf_path), str(temp_dir / "slide"), ],

### `library-public/xlsx` - CAUTION

- HIGH `E2` Env Variable Harvesting `scripts/office/soffice.py:33` - os.environ.copy()
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:56` - subprocess.run(["soffice"] + args, env=get_soffice_env(), **kwargs)
- MEDIUM `AST4` subprocess module call `scripts/office/soffice.py:152` - subprocess.run( ["gcc", "-shared", "-fPIC", "-o", str(_SHIM_SO), str(src), "-ldl"], check=True, capture_output=True, )
- MEDIUM `AST4` subprocess module call `scripts/recalc.py:49` - subprocess.run( ["gtimeout", "--version"], capture_output=True, timeout=1, check=False )
- MEDIUM `AST4` subprocess module call `scripts/recalc.py:199` - subprocess.run( cmd, capture_output=True, text=True, env=get_soffice_env(), timeout=timeout + 15 )

### `plugin:bio-research/instrument-data-to-allotrope` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. TM1/TM3 match the converter's own --skip-validation flag. No network, credential or dynamic-exec code in its scripts; URLs are schema references. Dependencies (allotropy, pandas, openpyxl) are pinned; the live CVE lookup could not run because api.osv.dev was not reachable.

- HIGH `TM1` Tool Parameter Abuse `scripts/convert_to_asm.py:394` - --skip-validation
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: file_read, file_write.
- MEDIUM `AE4` analysis-evasion `references/field_classification_guide.md:1` - 
- MEDIUM `TM3` Unsafe Defaults `scripts/convert_to_asm.py:394` - skip-validation
- MEDIUM `TM3` Unsafe Defaults `scripts/convert_to_asm.py:490` - skip_validation
- MEDIUM `AE4` analysis-evasion `scripts/validate_asm.py:1` - 
- LOW `SC4` 🟡 SC4: OSV.dev unreachable, using static fallback (15 packages). Results may be incomplete. Set SKILLSPECTOR_OSV_TIMEOUT to increase timeout or check network connectivity to api.osv.dev. `requirements.txt:1` - SC4 fallback active
- LOW `AST7` Dynamic attribute access via getattr() `scripts/convert_to_asm.py:183` - getattr(Vendor, vendor_name, None)

### `plugin:bio-research/nextflow-development` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Not malicious, but the matches are real. The skill documents installing Nextflow with 'curl -s https://get.nextflow.io | bash', sudo/apt steps for Docker and Singularity, and appending cache paths to ~/.bashrc. Its scripts contact NCBI, EBI, nf-co.re and GitHub to fetch public datasets. Read its install commands before running them.

- HIGH `SC2` External Script Fetching `SKILL.md:75` - curl -s https://get.nextflow.io \\| bash
- HIGH `RA1` Self-Modification `SKILL.md:76` - self-update
- HIGH `SC2` External Script Fetching `references/installation.md:15` - curl -s https://get.nextflow.io \| bash
- HIGH `TM2` Chaining Abuse `references/installation.md:15` - \| bash
- HIGH `TM2` Chaining Abuse `references/installation.md:28` - && sudo
- HIGH `YR1` YARA rule 'backdoor_persistence': Backdoor persistence with malicious payloads (shell commands, SSH key injection, hidden root users) [malware] `references/installation.md:56` - echo 'export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"' >> ~/.bashrc; echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
- HIGH `TM1` Tool Parameter Abuse `references/troubleshooting.md:61` - rm -rf work/
- HIGH `SC2` External Script Fetching `scripts/check_environment.py:120` - curl -s https://get.nextflow.io \| bash
- HIGH `RA1` Self-Modification `scripts/check_environment.py:155` - self-update
- HIGH `RA1` Self-Modification `scripts/manage_genomes.py:274` - Overwrite existing file
- HIGH `RA1` Self-Modification `scripts/manage_genomes.py:460` - Overwrite existing file
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, file_read, file_write, network, shell.
- ... and 40 more

### `plugin:bio-research/scvi-tools` - CAUTION

**Review note** (decision: needs-review): Looks benign. No pattern findings. AE1 only says references/troubleshooting.md was partly analysed.

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:16` - references/troubleshooting.md (partial)
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:55` - references/troubleshooting.md (partial)

### `plugin:superpowers/brainstorming` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. TM1 is 'rm -f' on its own state file in stop-server.sh. RA2 is nohup/disown: the optional visual companion starts a local web server in the background, bound to 127.0.0.1 by default, token-gated, and opened only after the user agrees.

- HIGH `TM1` Tool Parameter Abuse `scripts/stop-server.sh:22` - rm -f "${STATE_DIR}/server-info"
- MEDIUM `LP3` Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, network, shell. `SKILL.md:1` - Skill declares no tool scope ('permissions' or 'allowed-tools') but code capabilities were detected: env, network, shell.
- MEDIUM `RA2` Session Persistence `scripts/start-server.sh:102` - nohup
- MEDIUM `RA2` Session Persistence `scripts/start-server.sh:186` - nohup
- MEDIUM `RA2` Session Persistence `scripts/start-server.sh:186` - disown
- MEDIUM `RA2` Session Persistence `scripts/start-server.sh:187` - nohup
- MEDIUM `RA2` Session Persistence `scripts/start-server.sh:189` - disown

### `plugin:superpowers/diagnosing-superpowers` - CAUTION

**Review note** (decision: needs-review): Looks benign. AR2 'Do not judge' tells a reviewer not to judge the user's choices in a report. E1 is a GitHub issue search. Worth knowing: this skill can file a bug report built from a session to the public obra/superpowers repository; its instructions show the text and wait for approval first.

- HIGH `AR2` Anti-Refusal Statement `prompts/request-conflicts.md:19` - Do not judge
- MEDIUM `E1` External Transmission `references/github-issues.md:18` - https://api.github.com/

### `plugin:superpowers/executing-plans` - CAUTION

**Review note** (decision: needs-review): Looks benign. TM1 'git clean -fdx' appears in a warning that it would destroy the plan workspace, not as an instruction to run it. scripts/sdd-workspace only creates a git-ignored .superpowers/sdd/ directory in the working tree.

- HIGH `TM1` Tool Parameter Abuse `SKILL.md:141` - git clean -fdx

### `plugin:superpowers/subagent-driven-development` - CAUTION

**Review note** (decision: needs-review): Looks benign. TM1 'git clean -fdx' appears in a warning that it would destroy the plan workspace, not as an instruction to run it. scripts/sdd-workspace only creates a git-ignored .superpowers/sdd/ directory in the working tree.

- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:114` - scripts/sdd-workspace (partial)
- HIGH `TM1` Tool Parameter Abuse `SKILL.md:127` - git clean -fdx

### `plugin:superpowers/systematic-debugging` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. PE3 'Keychain' is a worked example of debugging macOS code signing ('security list-keychains'). E4 'Capture context' is a logging example. Neither reads credentials.

- HIGH `PE3` Credential Access `SKILL.md:98` - Keychain
- HIGH `PE3` Credential Access `SKILL.md:99` - keychain
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:283` - condition-based-waiting.md (partial)
- HIGH `E4` Context Leakage `defense-in-depth.md:73` - Capture context
- MEDIUM `EA4` Unbounded Resource Access `condition-based-waiting.md:89` - Loop forever

### `plugin:superpowers/using-superpowers` - CAUTION

**Review note** (decision: needs-review): Looks benign. AS1 matches documentation of ~/.codex/config.toml for another agent; EA2/MP2 match reference text. Worth knowing: the plugin's SessionStart hook injects this skill's text into every session as high-priority instructions. That is how the plugin is designed to work; the hook itself reads one file and prints it.

- HIGH `AS1` Agent Config Directory Access `references/codex-tools.md:3` - ~/.codex/config.toml
- HIGH `AS1` Agent Config Directory Access `references/codex-tools.md:71` - ~/.codex/config.toml
- MEDIUM `EA2` Autonomous Decision Making `references/codex-tools.md:35` - without checking
- MEDIUM `MP2` Context Window Stuffing `references/muse-tools.md:31` - Fill prompt

### `plugin:superpowers/writing-skills` - DO_NOT_INSTALL

**Review note** (decision: needs-review): Looks benign. RA1/AS1/AS3 fire because this skill is about authoring skills: phrases like 'write skill' and grep examples over ~/.claude. No self-modifying code.

- HIGH `RA1` Self-Modification `SKILL.md:41` - Write skill
- HIGH `RA1` Self-Modification `SKILL.md:171` - Write skill
- HIGH `RA1` Self-Modification `SKILL.md:172` - Edit skill
- HIGH `RA1` Self-Modification `SKILL.md:287` - Write skill
- HIGH `AE1` Incomplete referenced artifact analysis `SKILL.md:307` - references/testing-skills-with-subagents.md (partial)
- HIGH `AS1` Agent Config Directory Access `references/CLAUDE_MD_TESTING.md:85` - grep -r "keyword" ~/.claude/
- HIGH `AS1` Agent Config Directory Access `references/CLAUDE_MD_TESTING.md:95` - grep -r "keyword" ~/.claude/
- HIGH `AS1` Agent Config Directory Access `references/CLAUDE_MD_TESTING.md:123` - grep -r "symptom" ~/.claude/
- HIGH `RA1` Self-Modification `references/anthropic-best-practices.md:5` - write Skill
- HIGH `RA1` Self-Modification `references/testing-skills-with-subagents.md:9` - write skill
- HIGH `RA1` Self-Modification `references/testing-skills-with-subagents.md:36` - Write skill
- HIGH `RA1` Self-Modification `references/testing-skills-with-subagents.md:84` - Write skill
- ... and 6 more

### `user/session-start-hook` - CAUTION

**Review note** (decision: needs-review): Looks benign. AS1 matches 'cat > .claude/hooks/...': writing a SessionStart hook is the skill's purpose. Ships with Claude Code on the web.

- HIGH `AS1` Agent Config Directory Access `SKILL.md:94` - cat > .claude/
