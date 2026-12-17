# Fact check 2 of `README.md` (commit `081310e`, branch `readme-benefits`)

## For people

Twelve findings, none of them a command, path or link that fails. Three change what a reader would believe:

- **1** The hallway test's cost is given as "about 45 k" and "about 15 k" output tokens; the skill and the requirements say 46 k and 10 k to 15 k, and the README's own first section says 46 k.
- **2** "Numbers and leans" presents "every question comes with the agent's lean" as a line of the standing instructions. No line of the block says so; the rule is in the requirements and hallway-test skills.
- **3** "Neither needs the plugin installed, so the block also serves agents that do not load plugins": three lines of the block name `/kaizen:…` commands, which do not exist without the plugin.

The other nine are imprecise wordings, one conditional rule stated as unconditional, and true statements of the old text that were dropped without a visible reason. The fenced standing-instructions block is identical to `plugins/kaizen/references/standing-instructions.md`. Every figure matches its cited file except finding 1.

## For agents (not reviewed by a person)

Written in the agent machine `werkstatt-dev`. Line numbers of the README are those of `git show 081310e:README.md`; the working tree was clean and at that commit. Read only; nothing under `design/research/benefits-readme/` was read except the brief.

### Findings

**1. Hallway-test cost (README:51)**

> in behaviour mode on a small tool it takes about 45 k output tokens, on a short README about 15 k.

Wrong figure, and it contradicts README:5 ("about 46 k sub-agent output tokens"). Sources: `plugins/kaizen/skills/hallway-test/SKILL.md:42` ("two to three minutes (10 k to 15 k) for a short README run (Opus); 14 minutes (46 k) for a behaviour test of a small CLI (Sonnet); anything else is a guess"), `design/requirements.md:76`. The skill also gives the cost in minutes first, tokens in brackets.

Corrected: "measured so far: 14 minutes (46 k output tokens) for a behaviour test of a small command-line tool, two to three minutes (10 k to 15 k) for a short README."

**2. Leans as a standing instruction (README:120)**

> **Numbers and leans.** Every question keeps one number across messages and comes with the agent's lean, its preferred answer, so that "yes" accepts it and a round is answered in one line, by number.

The paragraph stands under "What some of its lines are for". The block has the numbering line (`plugins/kaizen/references/standing-instructions.md:6`) and the hand-over line on accepted leans (`:19`), but no line that tells the agent to give a lean with each question. That rule is in `plugins/kaizen/skills/requirements/SKILL.md:27` ("numbered, each with your lean, worded so that "yes" accepts it") and `plugins/kaizen/skills/hallway-test/SKILL.md:28`; the term is defined in `plugins/kaizen/references/words.md:5`.

Corrected: "**Numbers.** Every question keeps one number across messages, so that a round is answered in one line, by number. The skills add a lean to each question, the agent's preferred answer, so that "yes" accepts it. A sketch …" (the second half, on the hand-over, is backed by line 19 and can stay).

**3. The block without the plugin (README:201)**

> Neither needs the plugin installed, so the block also serves agents that do not load plugins.

Three lines of the block name commands that only the plugin provides: the version line ("/kaizen:update brings them up to date", README:228), the line on text for people ("(`/kaizen:benefits`, in full on their yes). Fable writes them", README:232) and the debrief offer (README:247). `design/requirements.md:88` says only that "what must reach Codex users goes to `AGENTS.md` and the guide". Not in the old text.

Corrected: "Both can be used without the plugin; the three lines of the block that name a `/kaizen:` command (the version line, text for people, the debrief offer) then need adapting."

**4. The friction line in every skill (README:55)**

> Each skill ends with one line in the project's ledger (`design/kaizen.md`) on what in it did not fit

Eight skills say so unconditionally; `benefits` does not: `plugins/kaizen/skills/benefits/SKILL.md:79` ("After a full argumentation, or when something in this skill did not fit, one line"). A single pass in which everything fitted writes nothing.

Corrected: "Each skill ends with one line in the project's ledger on what in it did not fit (the single pass of `/kaizen:benefits` only when something did not), so that …"

**5. When a bug claim is checked (README:5)**

> Each bug it reports is checked against the code before the person sees it

`plugins/kaizen/skills/hallway-test/SKILL.md:55`: "Verify each bug claim against the code before accepting it". Nothing says the report is withheld from the person; with no design, the person answers the tester's questions during the run (`SKILL.md:39`).

Corrected: "Each bug it reports is checked against the code before it is accepted into the record".

**6. The blocked step (README:62)**

> the playbook asks who owns it and whether a stand-in exists, and the step that reaches the real thing stays blocked until its owner answers.

The block is conditional: `plugins/kaizen/skills/playbook/SKILL.md:25`, "An unknown answer blocks the step that reaches the real thing … until the owner answers". When the person owns it and answers, nothing is blocked (`:22`).

Corrected: "… and while one of these is unknown, the step that reaches the real thing stays blocked until its owner answers."

**7. What the tester sees without requirements (README:77)**

> (with no requirements yet, it sees the README alone)

`plugins/kaizen/skills/hallway-test/SKILL.md:31`: the tester may read "the user documentation, the command's help, sample data they would have". "Only the README" is the fallback persona when the person cannot say who the first user is (`:30`). Carried over from the old text.

Corrected: "(with no requirements yet, the user documentation and the command's help alone)".

**8. Credits (README:309 to 314)**

> the two-hat interview and the "simulated stakeholders are lower confidence" rule of the walk-through, from Feature Forge (jeffallan) and melodic-software's requirements-elicitation skills;

`plugins/kaizen/skills/walkthrough/SKILL.md:16` attributes one to each: the two hats to jeffallan's MIT-licensed Feature Forge skill, the ranking of a simulated stakeholder's words to melodic-software's skills. The two hats are also a habit of the requirements interview (`plugins/kaizen/skills/requirements/SKILL.md:35`).

Corrected: "the two hats of the walk-through and the requirements interview, from the MIT-licensed Feature Forge skill (jeffallan), and the rule that a simulated stakeholder's words rank below a real one's, from melodic-software's requirements-elicitation skills;"

Two sources the skills name and the list leaves out: the interview's rounds are "after Matt Pocock's MIT-licensed `grilling` skill" (`plugins/kaizen/skills/requirements/SKILL.md:27`), and the benefits skill read the `readme-benefit-writer` skill in full as prior art (`plugins/kaizen/skills/benefits/SKILL.md:73`). Neither was in the old text. README:312 says "the `retrospective` plugin by florianbuetow", the skill says "two MIT-licensed skills, `debrief` by Wavez and `retrospective` by florianbuetow" (`plugins/kaizen/skills/debrief/SKILL.md:10`); which is right I could not check.

**9. Field test: two steps dropped, one prerequisite missing (README:87 to 94)**

The old text said "the frame asked, the setting walked through"; both are still steps of the skill (`plugins/kaizen/skills/field-test/SKILL.md:16` and `:17`: the frame with the question "try it once … or run it several times from the same starting point", then a walk-through of the run) and are gone from the new section. `record.sh` needs util-linux `script`, so Linux (`SKILL.md:20`; `plugins/kaizen/scripts/record.sh`, help text "Needs util-linux script (Linux)"); the README names the by-eye driver's packages (README:80) but not this.

Corrected, as a first bullet: "**The frame comes first**: what is under test, who takes part, where it runs, and whether it is tried once on real work or several times from the same starting point; the run is then walked through in the participant's shoes." And in the evidence bullet: "`record.sh` (needs util-linux `script`, so Linux) records …"

**10. The list of shared documents (README:55)**

> (`stakeholders.md`, `requirements.md`, `walkthroughs/`, `examples.md`, `changes/`, `hallway/`, `kaizen.md`)

Carried over from the old text and no longer complete: the skills also write `design/field-tests/` (`plugins/kaizen/skills/playbook/SKILL.md:45`), `design/feedback.md` (`plugins/kaizen/skills/debrief/SKILL.md:85`; README:104 names it) and `design/research/benefits-<text>/` (`playbook/SKILL.md:43`). The README never says where a field test's runbook goes.

Corrected: add `field-tests/`, `feedback.md`, `research/` to the list.

**11. "Fable" unexplained (README:232, and the section at README:96 to 98)**

The block says "Fable writes them, READMEs and documentation"; the README's section on `/kaizen:benefits` does not say who writes, so the name stands unexplained. `plugins/kaizen/skills/benefits/SKILL.md:21`: these texts "are written by Fable (a Claude model) unless the person says otherwise … Where the session cannot choose models, say so and use what it has." The section also skips the rework between grading and fact check (`SKILL.md:57`) and names only "the code" where the skill checks "against the code and the specifications" (`SKILL.md:58`).

Corrected, one sentence added to the section: "These texts are written by Fable, a Claude model, unless the person says otherwise or the session cannot choose models." And: "… graded blind by the person, the chosen one reworked with their remarks, then fact-checked twice against the code and the specifications."

**12. The opening figure is the best of three measurements (README:5)**

> in the first comparison for the walk-through (2026-11-07), every run with the plugin scored 1.00

True as dated (`plugins/kaizen/evals/README.md:68`; rerun 2026-11-09 the same, `:76`). At the acceptance of 2026-11-10, with the plugin "asks for the persona 2 of 3 … the unrelated edit 2 of 3" (`:208`; the first failure put down to the default judge, the second of unknown cause). README:294 says "Not every case holds as well" and then names only the field test. No correction needed if the date is read as the limit of the claim; otherwise add to README:294: "and at the acceptance of 2026-11-10 two walk-through cases passed 2 of 3 with the plugin".

### Checked and found correct

- **The fenced block** (README:228 to 247) is identical to the block in `plugins/kaizen/references/standing-instructions.md` (`diff` of the two: no difference inside the fence); its version `0.6.1-dev.4` is that of `plugins/kaizen/.claude-plugin/plugin.json`. `tests.test_lint` (23 tests, among them `test_standing_instructions_match_the_readme` and `test_readme_first_steps_name_every_skill`) passes, run as `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest tests.test_lint`.
- **Figures**: 12 defects, 14 minutes, 46 k, 2026-11-03 (`design/requirements.md:22`, `:76`); 87 minutes, 2026-11-04 (`:23`); seven sessions, 2 to 5 times (`:25`, `:72`); 1.00 and 0.33, and what the 0.33 cases did (`plugins/kaizen/evals/README.md:68`); runbook format 1 of 3, 0 of 3, then one passing run "evidence … not a rate" (`:204`, `:177`, `:187`); 325 runs, $96.74, session limit (`:9`); $0.16 to $0.49 and about $1 (`:15`); three quarters of the budget, default 20, `--new-stretch`, `--status` (`plugins/kaizen/evals/run.py:5` to `:10`, `DEFAULT_BUDGET`, `RESERVE`); $20 ceiling (the block).
- **Commands and options**: `claude plugin marketplace add`, `claude plugin install … --scope user`, `claude plugin eval` exist in Claude Code 2.1.345 (`--help` of each); the marketplace is named `uellue` and lists `kaizen` (`.claude-plugin/marketplace.json`); nine skills exist under `plugins/kaizen/skills/`, `update` and `sync` with `disable-model-invocation: true`; the `pr_link.py` example uses only options its `--help` lists, and every statement of README:156 to 167 about it is in that help (output lines, the mark, refusals with status 1, the `Note:` lines, 6000, the sources and dates, what a person has not tried); Python 3.10 guard and standard-library imports only.
- **Paths and links**: `plugins/kaizen/references/words.md`, `references/changelog.md`, `references/wording-review.md`, `design/research/benefits-werkstatt-readme/`, `LICENSE`, `plugins/kaizen/evals/README.md`, `scripts/transcript.py`, `usage.py`, `record.sh`, `xterm-shots.py`; the anchor `#what-you-paste-for-the-agent` matches the heading at README:223.
- **Mechanisms traced to the skill text or code**: what the hallway tester may read and the forbidden rest, expectations written first, the five modes, the copy in scratch with read-only originals and checksums, "what would have caught this" (`hallway-test/SKILL.md:16` to `:56`); safety limits before any runbook, read-only until commands are allowed one at a time, load and who agreed, channel probes, the runbook's form, the private recording without keystrokes (`field-test/SKILL.md:18` to `:22`, `record.sh`); the small path, the question of what the work reaches, the decision record, `design/` created only after asking, companions never installed unasked (`playbook/SKILL.md:20` to `:53`); the interview's rounds, markers, no lean on safety and ownership, the hand-over check, reconstruction from the record (`requirements/SKILL.md:19` to `:92`); the confirmed persona, examples with IDs, the measured walk (`walkthrough/SKILL.md:22`, `:47`, `:51`); the full argumentation and the single pass (`benefits/SKILL.md:16` to `:67`); the private report, the ledger, feedback entries, nothing applied before approval, "note for the debrief" (`debrief/SKILL.md:18`, `:83` to `:91`); the first rollout and the update (`update/SKILL.md:17` to `:34`); sync (`sync/SKILL.md:11` to `:25`); the once-per-version notice and the text id (`scripts/version.py:1` to `:25`, `:168` to `:210`); the commit hook's three warnings, its limits and `info/kaizen-commit-checked` (`hooks/hooks.json`, `scripts/commit_check.py:1` to `:45`); `usage.py` counts once per message id (`scripts/usage.py:12`, `:30`).
- **Contributing** (unchanged from the old text): `.githooks/pre-commit`, `commit-msg`, `pre-push`, `check.sh` (its last line), `.github/workflows/check.yml` (pull requests and manual runs only).
- **Companions**: the names `grill-me`, `grill-with-docs`, `domain-modeling`, `to-questionnaire`, `retro`, `handoff`, `to-spec`, `to-tickets`, `ask-matt` are in `plugins/kaizen/references/companions.md:19` to `:31`, and each exists as a skill in the copy of their plugin installed on this machine (version 1.3.2).
- **Nothing only specified reads as built**: the double review is built as a line of the block (ledger row 334, "Built in 0.6.1-dev.3"), `benefits` as a skill (row 335, "Built in 0.6.1-dev.4"); the by-eye judging of a rendered web page, which the skill calls planned (`hallway-test/SKILL.md:17`), is not claimed.
- **Old text against new** (`git diff 1fa1351 081310e -- README.md`): dropped and still true are the two field-test steps (finding 9) and, from the ready link, the details now left to `--help` (the mark not added twice, which characters pass, look-alikes such as full-width letters pass, the text is not shortened, the definition of a Markdown comment, the title's limits, how `Note:` counts lines, the branch's character set, the 200 and 404 answers). The README says "`--help` says the rest" and "`--help` lists every refusal", and the help does. Dropped without loss: "Seven skills", "by the author" (now in Credits), "the other skills say once per new version" (still at README:30), "the plugin works without either" (still at README:32).

### Could not check

- External facts: the auto-update switch under `/plugin` → Marketplaces, the licences and the pages of Matt Pocock's skills and OpenSpec (Node.js, usage statistics), GitHub's two documentation pages, the licences and kinds of the credited third-party skills. All but the last group are unchanged from the old text. `tests/test_external_links.py` was not run.
- The record of the hallway test of 2026-11-03 (12 defects) is in another project; only the figure in `design/requirements.md` was compared.
- "An agent writes more code than the person leading it will read" (README:5) and "The skills and the standing instructions are revised from such debriefs" (README:11): the first is a premise; the second fits the ledger's sections (`design/kaizen.md`, debriefs of 2026-11-07 to 2026-12-01 with rows marked done) but was not traced row by row.
- Whether `/kaizen:benefits` behaves as its text says: ledger row 335 records that its eval cases had not been run.

### True, but possibly irrelevant to the readers (suggestions)

Readers: the personas of `design/stakeholders.md` and a first visitor on GitHub.

- README:167 ("Checked 2026-12-03 against GitHub's pages … unauthenticated probe on 2026-12-02"): a maintainer's verification record, already in `--help`; the colleague starting with agents reads "a README beyond the headings and the commands to copy" never.
- README:165 (the list of what the link script refuses): the agent that runs the script gets it from `--help`; a person needs one sentence.
- README:152 ("It remembers the last commit it looked at in the repository's git directory (`info/kaizen-commit-checked`)"): an implementation detail no reader acts on.
- README:106 (why `usage.py` counts once per message): the history of an instrument; the manager needs only that the count is right.
- README:67 ("Section 1.4 writes the project's stakeholder record"): a section number of a form the reader has not seen.
- README:98 (two blind writers, two blind raters, the rating criteria): the method in the skill's detail; a first visitor needs what the text gains.
- README:195 (where to archive with OpenSpec): only for readers who already use OpenSpec; the playbook says it.
- README:171 and README:32 to 35: the companions are introduced twice.
- README:288 (what a push is refused for) and README:290 (the text id): contributors only, and the hooks say it when they refuse.
- README:294 (1 of 3, 0 of 3, one passing run): the maintainer's evidence; the evals README holds it.
