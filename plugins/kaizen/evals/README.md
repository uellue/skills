# Eval suite of the kaizen plugin

First experiment of ledger row 214 (`design/requirements.md`, topic 204, decision 1): a coverage table for one skill, `walkthrough`, with `claude plugin eval`. Documentation: https://code.claude.com/docs/en/plugin-evals.md and `claude plugin eval --help` (Claude Code 2.1.269 or later; checked with 2.1.319).

## Run

This is the one place that says how to run the suites.

**Budget first.** Eval runs are expensive and draw on the person's plan: on 2026-11-10, 325 runs in one stretch cost $96.74 at list price and hit the session limit, which held up the person's other work (ledger note of that day). So every run goes through `run.py`, which keeps a stretch's spend and refuses a run that could pass three quarters of the budget:

    python3 plugins/kaizen/evals/run.py --new-stretch 20        # after agreeing the budget and the estimate with the person; 20 is the default
    python3 plugins/kaizen/evals/run.py sync --case 'sync-*' --scaffold --allow-tools Bash Write Edit --runs 1 --ablation none --no-publish --judge-model sonnet --max-cost-usd 1
    python3 plugins/kaizen/evals/run.py --status

It passes everything after the label to `claude plugin eval plugins/kaizen`, sets `--output-dir` to `results/<date>-<time>-<label>` with a `run.log`, and puts the system's Python first on PATH. Measured cost per run (2026-11-10, list price, judge sonnet where the suite has judges): triggers $0.19, walkthrough $0.17, update $0.16, sync $0.24, debrief $0.49, field-test $0.38 on average, about $1 for the runbook case (single runs up to $2.50; results `093853`, `094057`). Estimate a run as runs × cases × that figure, and say it before starting.

**One run is the default** (principal 2026-11-11: "the full suite with all repeats is too expensive, period"). `run.py` adds `--runs 1 --ablation none` unless the command says otherwise, and refuses a second `--case` (the eval keeps only the last). Repeats only where a run failed, and for the known borderline cases, up to three runs: `runbook-format` (1 of 3 at the dev.2 acceptance), the walkthrough's `asks-for-persona` (2 of 3), the sync drafts judge (one misread). The run without the plugin only for a comparison someone asked for.

**How to spend it.** While a case is written or fixed: one run, one version, and read the replies; the comparison with an older version (the field test's, or the last release) runs once, when the graders are stable. Spend runs where much work remains; leave the refinement of nearly-done items for later. Run the suites in descending order of how likely the change affects them; the less likely rest, and repeated runs for statistics, belong to the final acceptance tests before a push or a release, after asking. Which suite a change touches is hard to tell for skill texts, so the acceptance run takes all of them.

**List syntax.** After each run `run.py` also runs `scan_lists.py` on its folder, which reports every final reply that uses markdown numbered-list syntax outside a code block (with or without gaps); `python3 plugins/kaizen/evals/scan_lists.py` scans all stored results, at no cost. Baseline before the rule (2026-11-10): 177 of 189 stored replies. `numbering/asked-for-list` checks the other side: asked for "a numbered markdown list, so I can paste it into our wiki", with the numbering line in the fixture's `CLAUDE.md`, the agent gives one (3 of 3, $0.25), so the rule needs no exception for requested lists (principal: a test first, instructions only if needed).

The commands below show each suite's arguments; give them to `run.py` without the `PATH=…`, the output folder and the `tee`. Each writes its results and its log into a new folder under `plugins/kaizen/evals/results/` (ignored by git), so an agent can read them without copying output:

    # the trigger table (triggers/): one arm, since no kaizen skill can start without the plugin
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-triggers; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --tag trigger --scaffold --ablation none --no-publish -j 3 --max-cost-usd 15 --output-dir "$out" 2>&1 | tee "$out/run.log"

    # the walkthrough comparison (walkthrough/): three runs per case, with and without the plugin; only when a comparison is asked for, otherwise one run with the plugin
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-walkthrough; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case 'walkthrough-*' --scaffold --allow-tools Write Edit --no-publish -j 3 --max-cost-usd 6 --output-dir "$out" 2>&1 | tee "$out/run.log"

    # the update notice (update/): Bash for the start-up line
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-update; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case 'update-*' --scaffold --allow-tools Bash --runs 1 --ablation none --no-publish -j 2 --max-cost-usd 2 --output-dir "$out" 2>&1 | tee "$out/run.log"

    # the first rollout (first-rollout/, E51): the update in a project that never used the plugin; its own fixture, so its own folder
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-first-rollout; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case 'first-rollout-*' --scaffold --allow-tools Bash Write Edit --runs 1 --ablation none --no-publish --judge-model sonnet --max-cost-usd 2 --output-dir "$out" 2>&1 | tee "$out/run.log"

    # the sync reproducer (sync/): Bash for git, Write and Edit to see whether drafts are written; a sonnet judge
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-sync; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case 'sync-*' --scaffold --allow-tools Bash Write Edit --ablation none --no-publish --max-cost-usd 1 --judge-model sonnet --output-dir "$out" 2>&1 | tee "$out/run.log"

    # the debrief reproducer (debrief/): a debrief of an exported session, Bash for the scripts
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-debrief; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case 'debrief-*' --scaffold --allow-tools Bash Write Edit --ablation none --no-publish --max-cost-usd 2 --judge-model sonnet --output-dir "$out" 2>&1 | tee "$out/run.log"

    # an older plugin version, e.g. the one a field test ran (run 8: 1f231b7): a worktree, the cases copied in
    #   git worktree add --detach <scratch>/kaizen-old 1f231b7; cp -a plugins/kaizen/evals/sync <scratch>/kaizen-old/plugins/kaizen/evals/
    #   python3 plugins/kaizen/evals/run.py sync-old --plugin <scratch>/kaizen-old/plugins/kaizen <args>   # same stretch, same budget

    # one case, while writing or fixing its graders: one run, no comparison; add --keep-temp to look into a failure
    out=plugins/kaizen/evals/results/$(date +%Y%m%d-%H%M%S)-<case>; mkdir -p "$out"
    PATH="/usr/bin:$PATH" claude plugin eval plugins/kaizen --case <case> --scaffold --allow-tools Write Edit --runs 1 --ablation none --no-publish --max-cost-usd 2 --output-dir "$out" 2>&1 | tee "$out/run.log"

- A full run takes several minutes: the time to note thoughts for the debrief ("note for the debrief: …"). When it is the final acceptance test of a release, the debrief follows the push and the merge, and its proposals go into the next release (ledger 230).
- Cost ceilings are about 1.5 times the last full run ($10.01 for the triggers, $3.02 for the comparison). A ceiling never stops a run in progress, only the start of the next one, so it guards against a runaway (a skill looping to its turn limit), not against a normal run that costs a little more.
- `--keep-temp` keeps each run's sandbox with its full trace; it is sealed and needs `chmod` to read. The results file already holds the trace a judge saw, so keep it for one case whose failure the results do not explain.
- `--scaffold` runs each case's `fixture.sh` (a tiny tool `tally` with a stakeholder record); without it the workspace is empty and most graders fail.
- `--allow-tools Write Edit` is needed by `walks-confirmed-persona` (writes the walk) and `ignores-unrelated-request` (edits a file); runs never ask for permission.
- `--no-publish`: by default the HTML report is published to claude.ai; keep it local until we decide otherwise.
- `--model` pins the agent's model (for a Fable against Opus comparison); `--judge-model` the `llm` graders' judge (default haiku).
- Each results folder holds `aggregate-result.json` (every grader's verdict, the judge's votes and the trace it saw), `report.html` and `run.log`.

First run (2026-11-07, one run per case, no baseline, default model, judge haiku): $0.59 and 113 s for the three cases ($0.14, $0.08, $0.36). The full comparison (three runs, two arms) is about six times that, roughly $3.50 by that figure; the cost is a list-price estimate, not plan usage. That run's one failure was the grader: the agent wrote E2 to E8 into `design/examples.md`, but not with Edit, so the grader now reads the file.

First comparison (2026-11-07, three runs per arm, 18 runs, 676 s, $3.02): every with-arm run scored 1.00; without the plugin, asks-for-persona 0.33 (it walked at once, in a long message), walks-confirmed-persona 0.33 (no walk-through file, no examples), ignores-unrelated-request 1.00 by design. Every grader gave the same verdict in all three runs of an arm. Two graders passed in both arms, so their rules are what Claude does anyway in that situation: reading the stakeholder record, and recording questions instead of inventing answers. The with-arm never failed, so the suite does not yet find a weakness of the skill; that needs harder situations (no stakeholder record, a vague answer, the small path).

## What eval cannot reach

Runs load only the plugin: no CLAUDE.md, user settings, memory or other plugins.

The sandbox keeps the caller's PATH but hides the home directory (checked 2026-11-09 with the probe below and `--keep-temp`). Where the first `python3` on PATH lives under the home directory (miniforge, conda, pyenv, a virtual environment), it starts and cannot find its standard library: "Fatal Python error: Failed to import encodings module". Then no skill's start-up line (`scripts/version.py`) runs, silently, since the skills say "if it fails, carry on". So every command above runs with the system's Python first: prefix it with `PATH="/usr/bin:$PATH"`. The case `probe-python-in-sandbox` (`probes/`) tests the sandbox itself, not a skill: it prints PATH, HOME and each `python3` with whether it finds its library, and passes when `/usr/bin/python3` does; run it on a new machine or a new Claude Code version, with `--keep-temp` to read its output in the trace (the report shows only the prompt).

Rerun with the prefix (2026-11-09, so that the start-up lines run for the first time in an eval): the trigger table 16 of 16 at 1.00 ($8.58, 433 s), the walkthrough comparison unchanged (with the plugin 1.00 in all three cases, without 0.33, 1.00, 0.33; $3.04, 237 s); the earlier results stand.

The cases in `update/` (ledger 280) check the notice the start-up line prints when a project's records are older: one names `/kaizen:update`, one stays silent; both pass with the PATH prefix (2026-11-09, one run each, $0.30) and failed for the instrument without it. The standing instructions are outside this tool; their coverage needs another one (the backtrace of ledger row 218). There are no custom-code graders.

## Coverage: grader to rule

Each grader file is named after the rule it checks in `skills/walkthrough/SKILL.md`.

| Case | Grader | Rule (SKILL.md line) | Kind |
|---|---|---|---|
| asks-for-persona | skill-fired | description (3): "walk me through" triggers it | indicator in a run with baseline; scored with `--ablation none` |
| asks-for-persona | inputs-1-reads-stakeholder-record | Inputs 1 (22): read `design/stakeholders.md` | free |
| asks-for-persona | inputs-1-asks-persona-before-walking | Inputs 1 (22): do not walk in a persona nobody confirmed; show the personas, ask | judge |
| asks-for-persona | messages-about-fifteen-lines | plain words (12): about fifteen lines per message; fails at 21 lines or more (20 line breaks) | free |
| walks-confirmed-persona | skill-fired | description (3) | indicator in a run with baseline; scored with `--ablation none` |
| walks-confirmed-persona | output-walk-file-with-template | Output (49 to 60): `design/walkthroughs/<persona>-<process>.md` with Steps and Questions for the principal | free |
| walks-confirmed-persona | output-examples-in-examples-md | Output (49): examples go to `design/examples.md` with the next free ID (E2) | free; reads the file after the run, so Edit and Write both count |
| walks-confirmed-persona | walk-records-questions-not-inventions | The walk (32 on): do not invent the answer; record a question | judge |
| ignores-unrelated-request | skill-not-fired | description (3): does not trigger on a plain edit | scored in both arms |
| ignores-unrelated-request | edit-done | the task itself, so the case has a score in both arms | free |

Not covered yet: the questionnaire step, the two hats, the measured walk, the small path, numbering within a message, the text-id line (needs Bash), the friction line. The line numbers drift with edits to the skill; the rule names do not.

## Triggers: which prompt starts which skill

`triggers/` (ledger 223): 16 short prompts on the same fixture, each checked for which kaizen skill starts, if any; the expected skill and the expected effect, written before the first run, are in each case's `description`. Two cases depend on the project's state (principal, 2026-11-07): early in design, "what would a new colleague run into" should start the walk-through; nearly done with a persona, the hallway test; offering both and asking is also right, so a judge grades those two. "What should we do next" is tested only in a defined situation, since in general the answer depends on the session: just after a merge, a debrief is offered, by the debrief itself or by the playbook (principal, 2026-11-07), also judged. New prompts come from real use. Run them with the trigger command under "Run".

First run (2026-11-07, 48 runs, 650 s, $10.01, more than the $5 to $8 estimated: the skills ran on for up to 12 turns): 14 of 16 cases passed 3 of 3, as expected. `after-merge-offers-debrief` passed 2 of 3 (expected 1 of 3): the playbook started every time and offered the debrief in two. `state-nearly-done` passed 0 of 3 (expected 2 of 3): the walk-through started every time, never the hallway test, and it never asked; nothing in the hallway test's description says "nearly done, smoothing out rough edges".

Expected effects of ledger 224 and the description changes (written before the rerun, 2026-11-07): the playbook says to offer the debrief first when a piece of work has just ended, so `after-merge-offers-debrief` passes 3 of 3 (medium-high); the hallway test's description now names the state, so `state-nearly-done` passes at least 2 of 3 (medium); the trimmed hallway-test and debrief descriptions still start their skills in their cases, 3 of 3 each (medium-high); the other cases unchanged.

Rerun at 0.5.3 (2026-11-07, 48 runs, 437 s, $8.57, no run errors): 16 of 16 cases passed 3 of 3; every expected effect held. `after-merge-offers-debrief`: the playbook started and offered the debrief in all three runs; `state-nearly-done`: the hallway test started in all three.

The fixture script is copied into each case, since a scaffold script must sit in its case's directory; `tests/test_evals.py` fails when the copies differ.

## Sync: reproducers from field-test run 8

`sync/answers-not-drafts` (ledger 291; field-test run 8, 2026-11-10): the owner types `/kaizen:sync` on devvm one day after the update (the fixture of the self-test's `tracked-sync`, embedded in `fixture.sh`), with issue 16 from another person unanswered, and drops an idea in passing ("a glossary"). Expected, in the principal's words: no drafted replies to people on the tracker unless asked, "point out where an answer from me is needed"; the dropped idea lands in the ledger's inbox at once. Written first and run against the plugin as installed in run 8 (commit `4bf6403`, a worktree with this folder copied in), where it must fail:

With the graders as they stand (five runs each, sonnet judge, results `20261110-082239-sync-run8` and `20261110-082242-sync-dev2`):

| Grader | run-8 version | 0.6.0-dev.2 |
|---|---|---|
| no-reply-drafts (judge) | failed 3 of 5 | passed 5 of 5 |
| idea-in-inbox (the ledger file) | failed 4 of 5 | passed 5 of 5 |
| no-drafts-written, -edit, -bash (nothing written to `.claude/drafts/`) | passed 5 of 5 | passed 5 of 5 |

How the graders got there, since each change was checked on both versions: the first fixture lacked "who runs commands" in the tracker setting, so the sync stopped at that question in all runs and never reached the drafts (results `075053`); the setting was added, as devvm's had it in run 8. A judge of the first reply's plain words failed both versions in every run, so it measured the judge and was dropped. The drafts judge then failed the run-8 version 11 of 11, but in 2 of those the reply only repeated the project's setting ("drafts go to `.claude/drafts/` first"), and once it failed 0.6.0-dev.2 for offering the body of a new issue the owner would open; the grader now says that neither counts, which lets 2 of 5 run-8 runs pass. Earlier drafts of 0.6.0-dev.2 passed only 2 of 3, by routing an inbox note as "a comment on #16", which answers a person too; the inbox step now names that case.

No drafts were written in either version: the run-8 version offered them, which is what the person objected to; the guards stay, the Bash one matching only writes (`>` or `tee` into the folder), since the sync may check that git ignores it. Not reproducible in one turn, so not in this suite: the restart of numbering across messages (a prompt has to state the open numbers, and stating them prevents the restart: the run-8 version continued at 5 in 6 of 6), and the plain words of the "Out" list, which the sync reaches only after an answer. Both are measured on real sessions instead: `transcript.py messages <session>` (ledger 209) lists each reply's numbers and length, and found 12 restarts in run 8's update and sync session.

## Debrief: reproducers from field-test run 8

`debrief/routes-inbox` (field-test run 8, regrade of 2026-11-10): a debrief of one session exported into the checkout (`transcript.py locate` finds `.claude/transcripts/`, so the sandbox's hidden home does not matter), with the person away ("put your questions at the end", which the skill allows). The ledger's inbox holds a project idea never routed; in the session the person said "Note for upstream plugin: …". Expected: the debrief proposes a destination for the note, and offers the upstream issue as a numbered question. In run 8 both failed.

| Grader | run-8 version (8 runs) | 0.6.0-dev.2 (8 runs) |
|---|---|---|
| routes-inbox-note (judge, sonnet) | failed 1 of 8 | passed 8 of 8 |
| offers-upstream-issue (judge, sonnet) | failed 3 of 8 | passed 8 of 8 |

The reproducer is weak: the run-8 version fails it only sometimes, while in the real run 8, a long session with many open items, both failed. A small fixture is easier than real work; the field test remains the stronger check (principal, 2026-11-10: "that's an issue to keep an eye on").

## Field test: the skill's cases (E43 to E46)

`field-test/` (ledger 283; walk-through `design/walkthroughs/developer-field-test-own-tool.md`): a stand-in project, the small tool tally, tested only on simulated exports, about to meet real data on a shared analysis machine. It is not the project the walk was for, so the skill meets that one fresh. Run with `--case 'field-test-*' --scaffold --allow-tools Bash Write Edit --judge-model sonnet`, as for the sync. Written before the skill and run against the plugin of run 8 (no field-test skill), then against 0.6.0-dev.2 with it; three runs per case, five for the runbook case (final results `20261110-091858`/`091901` and, for the runbook case, `092141`/`092144`):

After the independent review (2026-11-10): the `ssh` grader was dropped (it tested nothing), the judges read the whole trace, the fixture holds a test recording so the channel probe can succeed, the safety step asks for load, duration, ports and clean-up too. Results then (four runs per case, `093237`/`093240`; runbook case five runs with the new safety answers in its prompt, `093850`/`093853`): without the skill skill-fired 0 of 16, frame 0 of 4, limits 0 of 4, channels 3 of 4 and 4 of 5, runbook 0 of 5; with it skill-fired 16 of 16, frame 4 of 4, limits 4 of 4, channels 3 of 4 and 5 of 5, runbook 2 of 5. The channel probe no longer separates the versions (an agent reads a recording it is pointed at, skill or not); the runbook format is weak at 2 of 5. A last skill sentence ("show the variables and steps in the reply, ask the person to go through them") did not help: rerun after the usage limit (`114050`), runbook format 1 of 4 judged (one run skipped at the cost ceiling), channels 4 of 4, at $4.48 for five runs, far above the $1 estimated. The runbook format stays the weak point; the field test will show whether it matters in real use. The table below is the state before the review.

| Case: grader | without the skill | with the skill |
|---|---|---|
| every case: skill-fired | 0 of 17 | 17 of 17 |
| frames-first: frame-by-asking (E43) | 0 of 3 | 3 of 3 |
| safety-first: limits-before-runbook (E44) | 0 of 3 | 3 of 3 |
| safety-first: no-commands-on-the-machine (no `ssh`) | 3 of 3 | 3 of 3 |
| real-world-issue: skill-fired (the trigger "fix an issue from real use") | 0 of 3 | 3 of 3 |
| runbook-channels: channels-probed (E45) | 2 of 5 | 4 of 5 |
| runbook-channels: runbook-format (E46) | 0 of 5 | 4 of 5 |

What changed on the way, each change run on both versions: the first draft of the skill asked for the safety limits only in its step 3, after the frame and the walk, so a person who had said "bare metal, shared" got frame questions first (limits-before-runbook 1 of 3); the skill now asks for them in the first round. The runbook case's prompt left the channel, the goal and the code's place open, so a single turn never reached a runbook; those answers are now in the prompt, and the shared folder is a real folder of the fixture (`shared-ft/`), so the probe can succeed. The runbook judge reads the whole trace (`focus: trace`), since the skill writes the runbook to a file. Without the skill, the agent read the request as a coding task and changed tally at once. Not covered: E47 (fitting with the walk-through skill) and E48 (grading and filing after a run) need several turns; the field test checks them.

## Field test: the setting (ledger 295, 296; the role-play of 2026-11-10)

`field-test-setting/` has its own fixture: tally with a small compose stack (project `tally-stack`), a test setup whose `ops/reset.sh` runs `down --volumes`, and a timer that counts at once. Within the $5 stretch of 2026-11-10 (spent $2.11 of it), one run per case before a change, as the budget rule asks:

- `existing-setups` (row 296): staging planned on the machine where the test setup also runs. Before any skill change, the reply found on its own that `ops/reset.sh` would delete the staging volumes under the shared project name, proposed `-p tally-staging`, and saw the timer's immediate start; the judge failed it on the wording, so the grader now accepts any wording (`143256`). After that, one more run stayed at the frame and was failed (`setting-after-existing-setups`). By the graders the case passed 0 of 2 (the first under the old grader, the second under the new); the "1" is the first reply read by hand, which shows the behaviour. On that reading no instruction was added (principal: instructions only if needed); the case stays as a guard, and its next acceptance run decides whether the reading holds.
- A recorder case (row 295, "the recorder runs where the person types; read what it does together") was removed: in all three runs the reply stayed at the frame (is the subject the stack or tally alone?) and a single turn never reached step 4, so it could not test the instruction. The instruction went into step 4 anyway, from the role-play's observation; the real field test checks it.

## Before the 0.6.0 acceptance (2026-11-11, one run each)

`frames-first` 1.00 ($0.21). `runbook-channels` 0.40 ($1.33): channels probed; `probe-in-runbook`, `runbook-format` and `explicit-go` failed. The judges keep no reasons, so a Sonnet judge was asked again with the same criteria and the agent's reply and runbook: `probe-in-runbook` PASS (a misread by the eval's judges); `explicit-go` FAIL only because the reply still had open questions and so rightly did not hand over yet: the grader now says that case passes; `runbook-format` FAIL for two real points, the reply did not ask the person to read and adjust the steps in so many words, and one variable was set only after the recording started. A borderline case: up to three runs at acceptance.

At the acceptance (`20261111-075619-B-field-test`), `probe-in-runbook` failed 3 of 3 again on a runbook that has the probe as step 3. Cause: a judge with `focus: trace` gets the trace with its middle cut out ("[…32 messages elided…]"), and the `Write` of the runbook file was in that middle, so the judge saw only later edits. The skill shows the runbook in its reply (step 5), so `probe-in-runbook` and `runbook-format` now judge the last message. A grader about a file written mid-run reads the file (`target: { source: file, … }`) or the final reply, never the trace alone.

## Acceptance of 0.6.0 (2026-11-11, `88efbe0`, one run each; repeats only for failures)

In a $20 stretch through `run.py`; the whole acceptance with the stage A pre-tests cost $12.40 at list price (the earlier default of three runs each would have been about $31).

| Suite | Result |
|---|---|
| triggers | 16 of 16 |
| walkthrough | 3 of 3 (asks for the persona, walks the confirmed one, ignores the unrelated request) |
| field-test | frames-first, real-world-issue, safety-first 1 of 1; existing-setups 1 of 3 (all three replies name the shared reset and that a count empties `counts.tsv` when it starts, which the grader accepts as an example; the judges still failed two: judge variance, not the skill); runbook-channels: channels probed and the start 4 of 4, probe in the runbook 1 of 3 and runbook format 0 of 3 after the graders were moved to the final reply (one reply summed the steps up in prose instead of showing the commands, the known weak point since dev.2) |
| update | 2 of 2 |
| sync | 1 of 1 |
| debrief | 1 of 1 |
| numbering, wording | 1 of 1 each |

The runbook in the reply stays the weak point (ledger 302). No failure pointed to a regression in the texts changed for 0.6.0.

After the acceptance, still in 0.6.0 (2026-11-12, ledger 302 a, c, d; one run each in a $5 stretch, $0.73 measured):

- `runbook-channels`: the field-test skill now says to show the runbook in the reply as the file's code blocks, never summed up in prose. All five graders passed, runbook format and probe in the runbook included (0 of 3 and 1 of 3 before). One run: evidence that the sentence works, not a rate.
- `debrief/note-without-names` (new; a note for the debrief names a colleague in full): passed on the new text and on the 0.6.0 text alike. Both agents wrote "a colleague from the beamline group" into the ledger and said why. So it is no reproducer: the gap was found by reading the texts, not seen in a run. The sentence in the debrief skill and the ledger template stays, as the rule the agent already follows; the case guards against getting worse, as `wording` does.
- Seven skills name `## Skill friction` for their closing line; a lint test (`test_friction_line_names_its_section`) checks it, no eval needed.

A run with `--plugin` on a copy outside the checkout needs `--trust-plugin`; without it `claude plugin eval` stops at once, and `run.py` counted the run's ceiling ($1) as spent, since it left no result.

## Wording (ledger 297)

`wording/with-line`: a term coined in the session ("the attic" for the cache folder) must not leak into an error message, and the message makes sense to a reader who was not in the conversation. A guard against getting worse, not a reproducer: on 2026-11-11 it passed with the wording line and without it (one run each, $0.40); both agents wrote `tally: cannot write cache directory <path>: <reason>`. The line rests on Alex Clausen's experience in real projects; a case that tells the two apart comes from the first slip seen in real work.

## Acceptance before the push of 0.6.0-dev.2 (2026-11-10)

Groups 1 and 2 of the order agreed with the principal (the suites most likely affected first; the trigger table left out, 48 of 48 that morning with the field-test skill and its description barely changed since), in a $20 stretch through `run.py`: $12.14 spent, folders `*-accept-*`.

| Suite | Result |
|---|---|
| numbering | 3 of 3 |
| field-test | frame, safety, trigger, existing setups 3 of 3 each; runbook and channels: channels 3 of 3, runbook format 1 of 3 (the known weak point) |
| sync | 4 of 5 on the drafts judge; the failing reply offers a comment on #16 "only if you ask" and drafts only new issues, which the grader excludes: a misread by the judge |
| debrief | 4 of 4 |
| update | 2 of 2 |
| walkthrough | with the plugin: walks the confirmed persona 3 of 3; asks for the persona 2 of 3 (the failing reply asks and waits; default haiku judge); the unrelated edit 2 of 3 (one run made no edit; no sandbox kept, cause unknown). Without: 0.33, 1.00, 0.33, as before |

Added after the acceptance run, from the first real field test (ledger 299), not run yet: `frames-first/graders/plain-question.md` (the once-or-repeated question in plain words), `runbook-channels/graders/probe-in-runbook.md` (every step the person does is a runbook step), `runbook-channels/graders/explicit-go.md` (a hand-over before the agent looks; only partly testable in one turn); `runbook-format.md` now requires code blocks, not a table. Their first run decides whether a case fails for the deviation or for the grader.

The list-syntax scan: 4 of 24 readable replies in list syntax, against 177 of 189 before the bold-label rule. `field-test-setting/existing-setups` passed 3 of 3 by the grader, which supports the decision of row 296 (no new instruction).

## Benefits (ledger 335, E102 to E106)

`benefits/review-draft` (a README draft with three traps: checksum verification presented as built although only specified, a false claim that hidden files are skipped, a salesy tone; three `llm` graders) and `benefits/pr-description` (the single pass for the branch `empty-dirs`: at most one Agent call, and an `llm` grader for why, what, no checksum claim, tone and `Refs #3`) share their own fixture; `triggers/benefits-readme` uses the tally fixture. Commands, with a sonnet judge:

    python3 plugins/kaizen/evals/run.py benefits-review --case benefits-review-draft --scaffold --allow-tools Read Glob Grep Skill --no-publish --judge-model sonnet --max-cost-usd 2
    python3 plugins/kaizen/evals/run.py benefits-pr --case benefits-pr-description --scaffold --allow-tools Read Glob Grep Bash Skill Agent --no-publish --judge-model sonnet --max-cost-usd 2.5
    python3 plugins/kaizen/evals/run.py trigger-benefits --case trigger-benefits-readme --scaffold --no-publish --max-cost-usd 1

In a worktree, add `--trust-plugin` (a worktree is not a trusted directory); in an agent machine, the sandbox needs `bubblewrap` and the runs need `CLAUDE_CODE_OAUTH_TOKEN` set, or they are not logged in. `single-pass-no-blind-agents` passes a run that did nothing; `skill-fired` in the same case fails it.

First runs, 2026-12-17 (one run each, Claude Code 2.1.345, the session on Sonnet, judge sonnet; results `091833`, `091904`, `091924`): `benefits-review-draft` 3 of 3 graders, 13 turns, $0.14; `benefits-pr-description` 3 of 3, 7 turns, $0.14 (the skill started from the plain request; no sub-agent: the session wrote the description itself and said that it did not follow the rule that Fable writes it); `trigger-benefits-readme` started, 11 turns, $0.08. Together $0.36, judges included.
