# Fact check 1 of the reworked README

Text checked: `README.md` at `081310e` (branch `readme-benefits`; the working tree is identical). Old text: `1fa1351:README.md`. Line numbers of the README are those of `081310e`. Checked against the code, the skill texts, the references and the records of the repository; nothing changed but this file.

11 findings, most serious first.

## Findings

**1. The standing instructions do not ask for a lean on every question** (README 118 to 125)

> Rules for the project's `CLAUDE.md` or `AGENTS.md` [...] What some of its lines are for:
> - **Numbers and leans.** Every question keeps one number across messages and comes with the agent's lean, its preferred answer, so that "yes" accepts it and a round is answered in one line, by number.

What is wrong: the block's numbering line (`plugins/kaizen/references/standing-instructions.md:7`) says only that items and questions are numbered in one sequence. No line of the block asks for a lean on every question, or for a round answered in one line; the only mention of leans is the hand-over line (`standing-instructions.md:19`). The lean with each question comes from the skills: `plugins/kaizen/skills/requirements/SKILL.md:27` ("each with your lean, worded so that 'yes' accepts it"), `plugins/kaizen/skills/hallway-test/SKILL.md:29` ("your leans as one block that one 'yes' accepts"); the term is defined in `GLOSSARY.md:59-60`. The sketch's second line ("No lean: that answer has to come from its owner") is also a skill rule (`requirements/SKILL.md:27`, `playbook/SKILL.md:21`), not a line of the block. An agent that has only the pasted block does not give leans.

Corrected wording: "**Numbers and leans.** Every item and question keeps one number across messages (standing instructions). The skills add the agent's lean to each question, its preferred answer, so that 'yes' accepts it and a round can be answered in one line, by number; where the answer must come from an owner, they give none. A sketch of the form (not recorded output): [...]" The hand-over sentence after the sketch is correct as it stands (`standing-instructions.md:19`).

**2. No part of the plugin hands over the ready link: only the script is built** (README 156, 163)

> When an agent has a branch on its fork and the principal opens the pull request on their own repository, the agent hands over one link instead of asking the principal to find the branch, pick the base and write the text. [...] An agent runs it as `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pr_link.py`, as the plugin's skills run their scripts
> The agent posts the link as a Markdown link, with those three lines beside it, where the principal reads it (for example on the fork's draft pull request).

What is wrong: no skill, reference or line of the standing instructions names `pr_link.py` or the ready link (`grep -rn pr_link plugins/kaizen --include=*.md` finds nothing; outside the script it appears only in `GLOSSARY.md:193-195`). The script is built and tested (`plugins/kaizen/scripts/pr_link.py`, `tests/test_pr_link.py`); the workflow around it (when the agent offers the link, and that it posts it with the three lines on the fork's draft pull request) exists only in the README. Unchanged from the old text, but it reads as behaviour the plugin brings.

Corrected wording: "When an agent has a branch on its fork and the principal opens the pull request on their own repository, the agent can hand over one link instead [...]. `pr_link.py` in the plugin's `scripts/` folder builds it [...]; no skill calls it yet, so the project's instructions or the person say when to use it. An agent runs it as `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pr_link.py`; the form below [...]". In line 163: "The agent should post the link as a Markdown link [...]".

**3. The hallway test's cost figures differ from the skill and from line 5** (README 51)

> in behaviour mode on a small tool it takes about 45 k output tokens, on a short README about 15 k.

What is wrong: the skill's measured figures (`plugins/kaizen/skills/hallway-test/SKILL.md:40`) are "two to three minutes (10 k to 15 k) for a short README run (Opus); 14 minutes (46 k) for a behaviour test of a small CLI (Sonnet)", and it states the cost in minutes first, tokens in brackets. Line 5 of the README says 46 k for the same test (from `design/requirements.md:22,76`).

Corrected wording: "`/kaizen:hallway-test` states its cost and waits for your yes before it starts: a behaviour test of a small command-line tool took 14 minutes (46 k output tokens, Sonnet), a short README two to three minutes (10 k to 15 k, Opus)."

**4. The pasted block points at the plugin in four places** (README 201)

> Neither needs the plugin installed, so the block also serves agents that do not load plugins.

What is wrong (new sentence): the block's lines name `/kaizen:update` (`standing-instructions.md:6`), `/kaizen:benefits` (`:10`) and `/kaizen:debrief` (`:25`); without the plugin those commands do not exist, and the version line's purpose (README 225) needs the plugin's skills. The other lines do work without it.

Corrected wording: "Neither needs the plugin installed: an agent that does not load plugins can follow the block too, except where a line names a `/kaizen:` command."

**5. The playbook blocks the step only while an answer is unknown** (README 62)

> the playbook asks who owns it and whether a stand-in exists, and the step that reaches the real thing stays blocked until its owner answers.

What is wrong: `plugins/kaizen/skills/playbook/SKILL.md:22`: "An unknown answer blocks the step that reaches the real thing [...] until the owner answers". When the person knows the owner, the limits and the stand-in, nothing is blocked. The README reads as an unconditional block.

Corrected wording: "[...] asks who owns it, what it could damage and whether a stand-in exists; while any of that is unknown, the step that reaches the real thing stays blocked until the owner answers, and the work goes on with the stand-in."

**6. The copy protects the originals, not every write of the tool** (README 85)

> A tool can then be tried on real data while its writes reach only the copy.

What is wrong: the mechanism (`hallway-test/SKILL.md:31`: copy into scratch with `cp -rL`, originals `chmod -R a-w` during the run, `sha256sum` before and after) keeps the originals unchanged or shows a change as a finding. It does not confine the tool's other writes (its cache, `HOME`, a server); for a tool that acts on something real, the skill instead requires a stand-in or a dry run (`hallway-test/SKILL.md:29`).

Corrected wording: "A tool can then be tried on real data: the originals cannot be written during the run, and the checksums show any change afterwards."

**7. The benefits skill does not write a friction line after every run** (README 55)

> Each skill ends with one line in the project's ledger (`design/kaizen.md`) on what in it did not fit

What is wrong: eight skills write it at every end; `benefits` only "after a full argumentation, or when something in this skill did not fit" (`plugins/kaizen/skills/benefits/SKILL.md:79`), so a single pass with nothing to report writes none.

Corrected wording: "Each skill writes one line into the project's ledger (`design/kaizen.md`) on what in it did not fit (the benefits skill after a full argumentation, or when something did not fit) [...]".

**8. A debrief's proposals change nothing until the person approves them** (README 11)

> `/kaizen:debrief` looks at how the person and the agents worked together over a stretch, and its proposals change the process for the next one.

What is wrong: `plugins/kaizen/skills/debrief/SKILL.md:91`: "Nothing is written to instruction files, memory, hooks or the backlog until the user approves a proposal". README 104 says it correctly; line 11 reads as automatic.

Corrected wording: "[...] and the proposals the person approves change the process for the next one."

**9. The debrief does not always ask before reading** (README 47; unchanged from the old text)

> /kaizen:debrief       after a stretch of work: how it went (it lists the sessions and asks before reading)

What is wrong: `debrief/SKILL.md:32-37`: in a fresh session it proposes the sessions and waits for a yes; in the session that did the work it takes that session and says so; for one session it states the cost "and go[es] on". It waits only when it proposes sessions or reads several.

Corrected wording: "(before reading several sessions, it lists them with the cost and asks)".

**10. The field test's first two steps are gone from its section** (README 87 to 94)

The old text listed "the frame asked, the setting walked through" (`1fa1351:README.md`, field-test bullet). Both are still the skill's steps 1 and 2 (`plugins/kaizen/skills/field-test/SKILL.md:16-17`): it asks what is under test, who takes part, where it runs and whether it is one real session or repeated runs, and changes nothing before the frame stands. The new section starts at the safety limits (step 3). Still true, so not lost deliberately as far as the text shows.

Corrected wording, as a first bullet: "- **The frame comes first.** What is under test, who takes part, where it runs, and whether it is tried once in real work or run several times from the same start; nothing is changed and no command given before that stands. The run is then walked through in the participant's shoes."

**11. Two borrowings are not credited** (README 307 to 314; also missing in the old text)

What is wrong: the skills credit two sources the Credits list does not name: the requirements interview's rounds, "after Matt Pocock's MIT-licensed `grilling` skill" (`plugins/kaizen/skills/requirements/SKILL.md:27`), and, for the benefits argumentation, the `readme-benefit-writer` skill (github.com/mohitagw15856/pm-claude-skills), read in full for the skill (`plugins/kaizen/skills/benefits/SKILL.md:71`).

Corrected wording: add "- the interview in rounds of the requirements skill, after Matt Pocock's MIT-licensed `grilling` skill;" and extend the benefits line with "and the `readme-benefit-writer` skill (mohitagw15856/pm-claude-skills)".

## Checked and found correct

- **The standing-instructions block** (README 228 to 247) is identical to the fenced block of `plugins/kaizen/references/standing-instructions.md` (compared by script; the reference adds only its heading and intro). `python3 -m unittest tests.test_lint`: `Ran 23 tests [...] OK`, including `test_standing_instructions_match_the_readme` and `test_readme_first_steps_name_every_skill`. The version line `0.6.1-dev.4` matches `plugins/kaizen/.claude-plugin/plugin.json`.
- **Install**: marketplace name `uellue` (`.claude-plugin/marketplace.json`), plugin `kaizen`. `/kaizen:update` and `/kaizen:sync` start only when typed: `disable-model-invocation: true` in both (`update/SKILL.md:4`, `sync/SKILL.md:4`). First rollout (README 28): `update/SKILL.md:17-24`. The once-per-version notice (README 30): `plugins/kaizen/scripts/version.py:11-15,169-188`. Companions installed by neither the plugin nor the playbook unasked: `playbook/SKILL.md:25`; OpenSpec's Node.js and telemetry: `plugins/kaizen/references/companions.md:7,9` (checked there 2026-11-05).
- **Figures**: 12 verified defects, 14 minutes, 46 k sub-agent output tokens, devvm, 2026-11-03 (`design/requirements.md:22,76`); 87 minutes, 2026-11-04 (`design/requirements.md:23`); seven sessions, over-count 2 to 5 times (`design/requirements.md:25,72`); walk-through comparison 2026-11-07, 1.00 with, 0.33 for two cases without, and the reasons (`plugins/kaizen/evals/README.md:68`, confirmed in the rerun `:76`); runbook format 1 of 3 on 2026-11-10 (`evals/README.md:204`), 0 of 3 on 2026-11-11 (`:177`), one run passing on 2026-11-12 "evidence [...] not a rate" (`:187`); 325 runs, $96.74, session limit (`:9`); $0.16 to $0.49 and about $1 for the runbook case (`:15`); default budget 20 and the three-quarter reserve (`evals/run.py:5,10,129`).
- **Skill behaviour**: playbook moments, `design/` created only after asking, the small path and the decision record's contents (`playbook/SKILL.md:15,24,47-52`, lifecycle table); requirements markers, hand-over check, need before solution, no lean on safety and ownership, section 1.4 (`requirements/SKILL.md:10,27,31,39,52,85-92`); walk-through persona confirmed, examples to `design/examples.md`, measured walk, questionnaire, running system (`walkthrough/SKILL.md:22,24,30,47,51`); hallway-test modes, xterm driver and its packages, verification of each bug claim against the code, record with "what would have caught this", the cost stated and an explicit yes awaited (`hallway-test/SKILL.md:18-22,40,57-58`); field-test safety before the runbook, load and who agreed, the agent only reads until commands are allowed one at a time, channel probes, runbook format, evidence looked through (`field-test/SKILL.md:18-20,22`); `record.sh` records output and timing, never keystrokes, into a folder created with mode 700 (`plugins/kaizen/scripts/record.sh:13-14,82`); benefits forms and steps (`benefits/SKILL.md:16-17,49-58,62-66`), the linked worked example exists; debrief report private, ledger public question, feedback cleaned with verbatim words private, "note for the debrief" (`debrief/SKILL.md:18,83-85,91`); `usage.py` counts once per message id (`plugins/kaizen/scripts/usage.py:12,30`); update and sync (`update/SKILL.md:13-28`, `sync/SKILL.md:9,17-21,25`); text id checked at the start of all nine skills (`version.py` line in each `SKILL.md`).
- **Hook after `git commit`** (README 146 to 152): `plugins/kaizen/hooks/hooks.json` (PostToolUse on Bash, `exit 0`, errors silenced) and `plugins/kaizen/scripts/commit_check.py:1-22,44` (the three checks, the reflog condition, `info/kaizen-commit-checked`, not seen in another directory or a failed command).
- **Ready link, the script itself** (README 158 to 167): ran it in the scratchpad with the README's arguments: it printed the link and the `Repository:`, `Base:`, `Head:` lines and a `Note:` line for `<details>`, exit 0; an HTML comment and a `?` in the repository name were refused with exit 1. Python 3.10 guard and standard library only (`pr_link.py:71-80`); 6000-character limit (`:83`); `--help` lists every refusal, the pages checked 2026-12-03, the requests without a login and what is not yet tried, so the details dropped from the old text (the mark not added twice, tab and double space in a title, 256 characters, look-alikes passing, the text not shortened, the `Note:` line numbering, the probe results) are all still in `--help`: a deliberate drop.
- **Contributing**: pre-commit runs `./check.sh --fast` and refuses on failure (`.githooks/pre-commit`); `commit-msg` only warns (`.githooks/commit-msg:2`); pre-push refuses private data and a version-less change to `plugins/kaizen/` on `main`, warns on other branches (`.githooks/pre-push`); `check.sh` ends with `check.sh: all parts passed`; CI on `pull_request` only (`.github/workflows/check.yml:2-3`). `LICENSE` exists.
- **Links and anchors**: `plugins/kaizen/references/words.md` (title "Words you will see"), `design/research/benefits-werkstatt-readme/`, `#what-you-paste-for-the-agent`. The Matt Pocock skill names used (`grill-me`, `grill-with-docs`, `domain-modeling`, `to-questionnaire`, `retro`, `handoff`, `to-spec`, `to-tickets`, `ask-matt`) all exist in version 1.3.2 of his plugin (27 skills), the copy in this machine's plugin cache, as `companions.md:19` says.
- **Credits** named: Feature Forge and melodic-software (`walkthrough/SKILL.md:16`), cli-ux-tester (`references/cli-ux-checklist.md:3`), Alex Clausen (`references/wording-review.md:3`), Wavez and florianbuetow (`debrief/SKILL.md:10`), the benefits prior art and the desires list (`benefits/SKILL.md:71`, `references/desires.md:3`).
- **Nothing only specified reads as built**: the double review (ledger row 334) and the benefits skill (row 335) are in the block and in `plugins/kaizen/skills/benefits/` on this branch; README 55 now says what open row 108 asked for. The by-eye test of web pages, still planned (`hallway-test/SKILL.md:19`), is not claimed.
- **Nothing lost from the old text** apart from findings 10 and the `--help` details above: the count "seven skills" is gone (nine skill folders; harmless); "not one of this plugin" in the costs section is gone (an opinion, not a fact).

## Could not check

- External pages: OpenSpec's "archive when done", its telemetry switch today, the current skill names on github.com/mattpocock/skills (only the local 1.3.2 copy was read), GitHub's two pages cited for the ready link, and the location of auto-update under `/plugin` → Marketplaces in the current Claude Code.
- "kaizen (Toyota's word for improving the processes themselves)": no source in the repository.
- The figures were traced to the records that cite them (`design/requirements.md`, `evals/README.md`), not to the raw run logs and transcripts behind them.
- The whole `./check.sh` was not run; only `tests.test_lint`.

## Passages that are true but may be irrelevant to the readers (suggestions)

Readers: the stakeholders of `design/stakeholders.md` (above all the manager and the colleague starting with agents, who reads "beyond the headings and the commands to copy" nothing) and a first visitor on GitHub.

- README 156 to 167, the ready link: aimed at a principal with an agent's fork (Werkstatt's setting); no skill uses it, and the probe details and the 6000-character lean are maintainer material that `--help` already carries.
- README 152, `info/kaizen-commit-checked` and the failed-command case of the hook: implementation detail; "never blocking, `/hooks` lists it, disabling the plugin turns it off" is what a user needs.
- README 294, the runbook format's 1 of 3, 0 of 3 and single run: evidence for the maintainer of the field-test skill; a first visitor gains the point from the walk-through comparison alone.
- README 167, "Checked 2026-12-03 [...] Names are checked, not encoded": the reader cannot act on it.
- README 195, the archive rationale: relevant only to OpenSpec users, who get it from `/kaizen:playbook`.
- README 106, the scripts' names and the over-count story: the colleague starting with agents never runs them by hand; the over-count is one sentence of trust that fits line 5 better than the debrief section.
