# Inventory: what the kaizen plugin and the marketplace `uellue/skills` offer

Step 2 of the benefits argumentation for this repository's `README.md` (brief: `brief-inventory.md`). Written by a sub-agent that read only; not reviewed by a person.

**Sources read** (worktree `readme-benefits`, at `1fa1351`): `README.md`; `GLOSSARY.md`; `CLAUDE.md`; every `plugins/kaizen/skills/*/SKILL.md` (playbook, requirements, walkthrough, hallway-test, field-test, benefits, debrief, update, sync); every file in `plugins/kaizen/references/` (benefits-briefs, changelog, cli-ux-checklist, companions, debrief-report, decision-record, desires, diagnosis-brief, feedback, field-test-brief, field-test-grade, impatient-brief, ledger, openspec-config.yaml, reader-brief, requirements-questions, standing-instructions, tester-brief, visual-brief, wording-review, words); the docstrings, usage and `--help` texts of every script in `plugins/kaizen/scripts/` (commit_check.py, pr_link.py, record.sh, skim.py, transcript.py, usage.py, version.py, xterm-shots.py), by reading, not running; `plugins/kaizen/.claude-plugin/plugin.json`; `plugins/kaizen/hooks/hooks.json`; `plugins/kaizen/evals/README.md` and the docstring of `evals/run.py`; `design/requirements.md`; `design/examples.md`; `design/testing.md`; `design/stakeholders.md`; `design/kaizen.md` (the ledger: its open rows read by number, proposal and status, the long middle section only as an extract of those three columns); `design/feedback.md`; `design/field-tests/` (the four files, their beginnings); `design/walkthroughs/` (the two files, their beginnings); `design/research/benefits-readme/frame.md`; `check.sh`; `.githooks/` (pre-commit, commit-msg, pre-push, post-merge, the docstring of rehash.py); the docstrings of `tests/coverage.py`, `tests/avoid_words.py`, `tests/external_links.py`; the beginnings of `benchmarks/*/README.md`, `CODING_STANDARDS.md` and `.claude/skills/plugin-selftest/SKILL.md`; `.claude/settings.json`. **Not run:** no script, test, check or eval suite. **Not read:** the issue trackers (`uellue/skills`, `uellue-bot/skills`; no tracker access in this run), so items that live only in an issue are missing; `design/archive/`; the eval cases' prompts and graders; the benchmark keys and results; `design/research/` other than the frame.

**How to read the table.** *Who* uses these short labels: **Mgr** the manager (leads coding agents, decides, reviews); **Col** the colleague starting with agents; **Agt** the coding agent running a skill; **Tst** the fresh tester or reader agent a skill starts; **Mnt** the plugin maintainer; **Rcp** the recipient of agent output outside the project; **Dev** a developer field-testing their own tool; **Vis** the first visitor on GitHub, who has not yet decided to read on. *State*: **built** (on the branch `readme-benefits`), **specified** (decided or requested, recorded, not built), **proposal** (a ledger row or idea not decided). Rows in the last area are records of use, not features; their state is **record**. Ledger rows are cited as "ledger <n>", acceptance examples as "E<n>" (`design/examples.md`).

## 1. Installing and updating

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 1 | Install from the marketplace | Two commands (or two slash commands inside a session) install the plugin for all of a person's projects. | Mgr, Col, Vis | built | README, "Install" |
| 2 | First rollout with `/kaizen:update` | In a project that never used the plugin, one command finds the project's own instruction file, records, tracker and test command, fits the plugin beside them and duplicates nothing. | Mgr, Col | built | `skills/update/SKILL.md`, step 1 "A first rollout"; E51 |
| 3 | Standing instructions placed inside the existing instruction file | The rules for the agent go in as one section of the project's `CLAUDE.md` or `AGENTS.md`, with the project's overlapping rules named so the person keeps theirs, takes the plugin's or merges; no second file. | Mgr, Agt | built | `update/SKILL.md`, step 1 (step 3 bullet); E51 |
| 4 | Public projects asked first | Before anything is written, the rollout asks whether committed files become public and, if so, keeps the plugin's records out of the published tree. | Mgr | built | `update/SKILL.md`, step 1 |
| 5 | Auto-update of the marketplace | The plugin follows new releases when auto-update is switched on in Claude Code's plugin menu. | Mgr, Col | built | README, "Keeping up to date" |
| 6 | Notice when a project is behind | After the plugin was updated, the first kaizen skill run in a project says once per installed version that `/kaizen:update` brings the project up to date; otherwise it stays silent. | Mgr, Col, Agt | built | `scripts/version.py` docstring; E33 |
| 7 | Update shows what changed for the project | `/kaizen:update` reads a per-version list of what a project adopts, changes or keeps, and says which items apply here. | Mgr | built | `update/SKILL.md`, step 1; `references/changelog.md` |
| 8 | Line-by-line merge of the standing instructions | Each new, changed or removed line is listed and numbered; the person picks which to take; the project's own adaptations stay. | Mgr | built | `update/SKILL.md`, step 3; E23 |
| 9 | Deliberate choices kept | Whatever the project chose on purpose (a record kept uncommitted, wording someone liked) is named beside a proposed change and kept until the person confirms, optionally noted as "Kept on purpose". | Mgr | built | `update/SKILL.md`, step 2; E32 |
| 10 | Update on a branch, with a pull request text | Changes go on a working branch; a pull request description naming the applied plugin version is offered. | Mgr, Rcp | built | `update/SKILL.md`, step 6; E31 |
| 11 | Only the person starts update and sync | `/kaizen:update` and `/kaizen:sync` cannot be started by the agent or by asking in words, since they change instructions or talk to the upstream. | Mgr | built | README, "Keeping up to date"; `update` and `sync` SKILL.md frontmatter (`disable-model-invocation`) |
| 12 | Version line | The first line of the pasted block names the plugin version, so later updates know where the project stands. | Mgr, Agt | built | `references/standing-instructions.md`; README, "What you paste for the agent" |
| 13 | Python requirement stated in one line | A bundled script on an older Python than 3.10 stops with one line naming the version, not a traceback. | Col, Agt | built | `scripts/*.py` version guard; E11 |
| 14 | Project declares the plugins it uses | The project would record which plugins and skills it uses where Claude Code reads them, and the update would compare that with what is installed. | Mgr, Col | proposal | ledger 298 |
| 15 | Kaizen without tracked files | Every skill would keep its records under `.claude/` (ignored) for a person who commits nothing yet. | Col | proposal | ledger 294; feedback 2026-11-09 |
| 16 | Codex support | Making the skills work in Codex is deferred until a colleague needs it; today Codex users get only the README's paste blocks. | Col | proposal (deferred) | `design/requirements.md` 2.8 |

## 2. Habits across all skills

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 17 | Plain words, terms explained on first use | A plugin term is explained the first time the agent uses it with the person, from a short word list. | Col, Mgr | built | every SKILL.md, "Use plain words"; `references/words.md`; E18 |
| 18 | Short messages, one step at a time | Messages are about fifteen lines, one question or decision at a time. | Mgr, Col | built | every SKILL.md, "Use plain words"; E22 |
| 19 | Numbered items as bold labels, one sequence | Items are numbered `- **7**` in one sequence across messages, so a display cannot renumber them and the person can answer by number. | Mgr | built | every SKILL.md; standing instructions, line 1; `references/changelog.md` 0.6.0; E21 |
| 20 | Leans with every question | The agent states its preferred answer with each open question, so "yes" accepts it. | Mgr | built | `GLOSSARY.md` "Lean"; `requirements/SKILL.md`, "The interview"; feedback 2026-11-10 |
| 21 | Friction line after each skill run | Each skill ends with one line in the project's ledger on what in it did not fit, so rough edges show at the next debrief. | Mgr, Mnt | built | every SKILL.md, Rules; `references/ledger.md` |
| 22 | Ideas dropped during work captured at once | An idea or an offer left open goes into the ledger's inbox immediately and is routed later. | Mgr | built | `references/ledger.md`; `update` and `sync` Rules; E34 |
| 23 | Text id and stale-text warning | Each skill starts by checking its own text against the one on disk and says when the session runs an older text (run `/reload-plugins`). | Mnt, Agt | built | every SKILL.md, first line; `scripts/version.py`; E16 |
| 24 | Message length follows the terminal | Message length would follow the terminal's rows and the person's recorded preference instead of a fixed fifteen lines. | Mgr | proposal | ledger 259, 266 |
| 25 | Tips for new users | Skills would append one unseen tip (such as "note for the debrief") to a short reply. | Col | proposal | ledger 268 |

## 3. Playbook (`/kaizen:playbook`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 26 | Which moment, which skill | Says where a piece of work stands in its life (stakeholders, requirements, walk-throughs, decisions, build, hallway test, debrief) and which skill fits now; it proposes, the person decides. | Mgr, Col, Vis | built | `skills/playbook/SKILL.md`; README, "First steps" |
| 27 | "What it reaches" safety round | Before work, asks what the tool writes or changes and how a change takes effect; for something real it could damage (an instrument, irreplaceable data, a live site), asks who owns it, what could break and whether a stand-in exists, and blocks the step that reaches it until the owner answers. | Mgr, Dev | built | `playbook/SKILL.md`, step 1; `references/decision-record.md`, safety row |
| 28 | Originals asked before data is touched | Before the agent runs a tool that writes on data, it asks whether the data are the originals and whether another copy exists. | Mgr, Dev | built | `playbook/SKILL.md`, step 1 |
| 29 | Process sized to the change | A small change gets a short path (a five-line need note, one or two personas, one walk-through table, examples, decision record, hallway test); an existing tool gets its hallway test first; a larger change the full table. | Mgr, Col | built | `playbook/SKILL.md`, "Size the process to the change" |
| 30 | Missing documents named, nothing written unasked | Each missing record is named with the skill that writes it; `design/` is created only after asking, and only where its files will not become public unwanted. | Mgr | built | `playbook/SKILL.md`, step 3 |
| 31 | Case or rule question | When a request names a case or a solution, the agent asks whether it is the whole need or an example. | Mgr, Agt | built | `playbook/SKILL.md`, step 5 |
| 32 | End planned at the start | When something will be handed over, the hallway test, the debrief and the text for people are planned as part of the work. | Mgr | built | `playbook/SKILL.md`, step 6 |
| 33 | Field vocabulary before new terms | Before defining a term, the agent looks for the project's glossary and the field's own vocabulary and asks which one the project uses. | Mgr, Agt | built | `playbook/SKILL.md`, step 7 |
| 34 | Working without a person | In agent-only runs a simulated principal may answer, marked `[assumed]`, but may not confirm personas, accept leans or unblock the build. | Mnt, Agt | built | `playbook/SKILL.md`, "Working without a person" |
| 35 | "Which skill would have caught this" | Every defect, gap or misunderstanding gets a note on which moment should have caught it. | Mgr, Mnt | built | `playbook/SKILL.md`, "Which skill would have supported this" |
| 36 | Cost of the full path stated | The playbook would state the cost of the full path and its follow-ups before starting. | Mgr | specified | ledger 59, 93, 110 (planned for 0.6, not built) |
| 37 | Feasibility spike | A five-line need note and a throwaway prototype against a simulator would answer "can an agent do this at all?" before the full form. | Mgr | proposal | ledger 51, 59 |
| 38 | Safety as advice, not a gate | The safety questions would become advice the manager's word settles, keeping apart this session's host and later use elsewhere. | Mgr, Dev | specified (the principal's request, not built) | ledger 208; feedback 2026-11-07 |
| 39 | Audit skill | A read-only pass would list contradictions across requirements, tests, README, ledger and tracker, both sources cited. | Mgr | proposal | ledger 289 |

## 4. Requirements interview (`/kaizen:requirements`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 40 | Short rounds of unblocked questions | Each round asks only the questions whose prerequisites are settled, numbered, with a lean each, about fifteen lines. | Mgr | built | `skills/requirements/SKILL.md`, "The interview" |
| 41 | No lean on safety and ownership | For safety limits, who may authorise what the software does and who owns the system it acts on, the agent gives no lean; the answer must come from a person. | Mgr, Dev | built | `requirements/SKILL.md`, "The interview" |
| 42 | Drafted from the record first | Known facts (instruction files, issues, git history, earlier tests) are drafted first; the person corrects instead of repeating. | Mgr | built | `requirements/SKILL.md`, "The interview"; E6 |
| 43 | Requirements reconstructed for a tool that grew | A tool that started as "can you quickly solve this" gets its requirements rebuilt from its history, code and conversations, a source on every line. | Mgr | built | `requirements/SKILL.md`, "Who answers"; requirements S2; feedback 2026-11-05 |
| 44 | Existing document checked | An existing requirements document is read against the questionnaire: what it answers, what it skips, which answers are solutions in disguise. | Mgr | built | `requirements/SKILL.md`, "Who answers" |
| 45 | Markers per item | Every item is marked answered, record, assumed, unknown or deferred, so nobody builds on an unconfirmed line. | Mgr, Agt | built | `requirements/SKILL.md`, "Output" |
| 46 | Need before solution | When an answer names a solution, the agent asks why until the need appears, and keeps the solution as one option. | Mgr | built | `requirements/SKILL.md`, habits |
| 47 | Numbers as numbers | "Fast" and "many" stay uncertainties until they have a figure; the agent's own figures are marked as estimates. | Mgr | built | `requirements/SKILL.md`, habits |
| 48 | Deferrals kept | "Not now" is recorded with the stage and the owner, so it does not live only in chat. | Mgr | built | `requirements/SKILL.md`, habits; feedback 2026-11-05 |
| 49 | Two hats | Answers are read back as the person who needs the tool and as the one who builds it, which surfaces the real risk. | Mgr | built | `requirements/SKILL.md`, habits |
| 50 | The repository's own tools found | The formatter, linter, git hooks, pre-commit check and CI are recorded with their source and used; hooks are switched on only with the person's yes. | Mgr, Agt | built | `requirements/SKILL.md`, habits; E100 |
| 51 | Prior art searched | Before writing "nothing exists", the agent searches for projects, libraries and services and names what each lacks. | Mgr | built | `requirements/SKILL.md`, habits |
| 52 | Play back and confirm | Each round ends with a summary in the person's words, to confirm before the next. | Mgr | built | `requirements/SKILL.md`, habits; feedback 2026-11-07 |
| 53 | Document along the ER-C form | The result follows the sections of a demand and requirements form written at ER-C (a checklist, not an institute requirement); a Word version on request. | Mgr | built | `requirements/SKILL.md`, "Output"; `references/requirements-questions.md` |
| 54 | Hand-over check | Before "ready", every unconfirmed item is quoted in full, stale markers and unchecked quotes listed, and whether the build may start is stated. | Mgr | built | `requirements/SKILL.md`, "Hand-over" |
| 55 | Questions for someone not in the room | Questions for an owner or facility manager come as a short text ready to send. | Mgr | built | `requirements/SKILL.md`, "Hand-over", item 6 |

## 5. Walk-through (`/kaizen:walkthrough`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 56 | Persona confirmed before walking | The agent shows the recorded personas and asks which to take; it never walks in an assumed one. | Mgr, Col | built | `skills/walkthrough/SKILL.md`, Inputs 1; E1; eval case `asks-for-persona` |
| 57 | Walk against the running system | Where the system runs, the walk does what the persona would do instead of reading about it; a stand-in where something real could be damaged. | Mgr | built | `walkthrough/SKILL.md`, Inputs 3 |
| 58 | Step table | For each step: what they do, what they need to know, what goes wrong, what they would ask. | Mgr, Agt | built | `walkthrough/SKILL.md`, "The walk" |
| 59 | Questions instead of invented answers | Where the documents are silent, the walk records a question rather than guessing. | Mgr | built | `walkthrough/SKILL.md`, "The walk"; eval grader |
| 60 | Measured walk | A fresh agent carries the process out under injected faults, with time and tokens measured. | Mgr, Tst | built | `walkthrough/SKILL.md`, "A measured walk"; `references/diagnosis-brief.md` |
| 61 | Acceptance examples written | Each walk adds concrete examples with IDs to `design/examples.md`, which tests and specs then cite. | Mgr, Agt | built | `walkthrough/SKILL.md`, "Output" |
| 62 | Imagined versus observed | After a hallway test, each step gets a line comparing what was expected to go wrong with what did. | Mgr | built | `walkthrough/SKILL.md`, "After the walk" |
| 63 | Readers of output as stakeholders | For output others read, the walk would ask who reads it and what they look for. | Mgr | proposal | ledger 179 |

## 6. Hallway test (`/kaizen:hallway-test`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 64 | Fresh first user | A sub-agent that sees only the requirements and user documentation tries the tool and reports bugs, surprises and gaps; source, tests and history are forbidden to it. | Mgr, Tst | built | `skills/hallway-test/SKILL.md`, item 2; `references/tester-brief.md` |
| 65 | Reading of "test" said first | The agent says in one line that it reads "test" as a first-user trial, not automated tests, and lets the person correct it. | Mgr | built | `hallway-test/SKILL.md`, "Before launching" |
| 66 | Expectations written before running | The tester writes its expectations to a file before its first run; the main session checks the order. | Mgr, Tst | built | `hallway-test/SKILL.md`, "The run" |
| 67 | CLI usability pass | An eleven-point checklist (discoverability, error messages, help, consistency, accessibility, safety) scored with evidence. | Mgr | built | `references/cli-ux-checklist.md` |
| 68 | By eye in a real terminal | The tester drives the tool in a real xterm and judges screenshots, catching scrolled-off output, wrapping and pagers. | Mgr, Tst | built | `hallway-test/SKILL.md`, modes; `scripts/xterm-shots.py`; `references/visual-brief.md` |
| 69 | A web page by eye | Judging a rendered web page by screenshot is planned; today a page is judged by its source and text, and the person looks at the preview. | Mgr | specified | `hallway-test/SKILL.md`, modes ("planned") |
| 70 | Diagnosis mode | Faults that look real are injected; the tester gets only the symptom and the user documentation, and its log, verdict, time and tokens are the measurement. | Mgr, Tst | built | `hallway-test/SKILL.md`, modes; `references/diagnosis-brief.md` |
| 71 | Hint-following (the impatient user) | The tester sees the README only as a skim view and then follows only what the program prints; every point where the output gives no next step is a finding. | Mgr, Col | built | `hallway-test/SKILL.md`, modes; `scripts/skim.py`; `references/impatient-brief.md`; feedback 2026-11-05 |
| 72 | Documents and instruction files | A README is followed from a clean checkout; an instruction file is evaluated as variants × tasks with a key written first and a blind grader. | Mgr, Mnt | built | `hallway-test/SKILL.md`, modes |
| 73 | Wording pass | Every text the tool shows is reread as its reader (correct, no session jargon, short, one term per thing, right tone). | Mgr, Col | built | `references/wording-review.md`; `references/tester-brief.md` |
| 74 | Original data protected | Data is copied into scratch, originals made read-only and compared by checksum afterwards; without another copy, one is made first. | Mgr, Dev | built | `hallway-test/SKILL.md`, item 3 |
| 75 | Cost, model and duration before launch | The expected minutes (tokens in brackets) and model are stated, and the run waits for an explicit yes. | Mgr | built | `hallway-test/SKILL.md`, item 9 |
| 76 | Tester may ask during the run | The tester asks the main session when the requirements are silent; what cannot be answered goes to the person as decisions. | Tst, Mgr | built | `hallway-test/SKILL.md`, item 6, "The run" |
| 77 | Bug claims verified, record kept | Each bug claim is checked against the code; the record in `design/hallway/` names per defect what would have caught it; the experiment is kept re-runnable. | Mgr, Mnt | built | `hallway-test/SKILL.md`, "After"; E3 |
| 78 | Requirements reconstructed afterwards | For a tool with no requirements, the test's findings seed a reconstruction. | Mgr | built | `hallway-test/SKILL.md`, "After", item 7 |
| 79 | Page or reader tester brief | A tester brief shaped for pages and readers rather than CLIs. | Mgr | proposal | ledger 109 |

## 7. Field test (`/kaizen:field-test`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 80 | Frame asked in plain words | The skill says how a field test differs from a hallway test and asks what is under test, who takes part, where, what to learn, and whether to try it once on real work or repeat from a reset. | Dev, Mgr | built | `skills/field-test/SKILL.md`, step 1; E43 |
| 81 | Fitted to the setting | The run is walked through in the participant's shoes, at a depth that fits a one-shot or repeated test. | Dev | built | `field-test/SKILL.md`, step 2; E47 |
| 82 | Safety limits before any runbook | On a shared machine, what the subject may touch, how much load, how a run stops, what must never happen and who agreed are written first; the agent only reads there until allowed commands one at a time. | Dev, Mgr | built | `field-test/SKILL.md`, step 3; E44 |
| 83 | Channels checked before the run | Each way data travels (terminal view, logs, ports, folders) is tested with a harmless probe and the result shown. | Dev | built | `field-test/SKILL.md`, step 4; E45 |
| 84 | Terminal recording without keystrokes | `record.sh` records what the terminal shows and its timing, never keystrokes, into a private run folder, and packs a run into one archive. | Dev | built | `scripts/record.sh`; `field-test/SKILL.md`, step 4 |
| 85 | Runbook as plain commands | Variables first, one command per line with a comment, in code blocks, shown in the reply and gone through together; never a script handed over as "run this". | Dev | built | `field-test/SKILL.md`, step 5; E46; feedback 2026-11-10 |
| 86 | Brief for a participant | A brief gives the starting point and the method (recording, notes, what must not leave, hand-back, "Did we do OK?") and nothing about how to behave. | Dev, Mgr | built | `references/field-test-brief.md`; E42; `design/field-tests/brief-lessons.md` |
| 87 | The start | The run begins only when the person says the first step runs; the agent looks after that, at each step or when asked. | Dev | built | `field-test/SKILL.md`, step 6; `GLOSSARY.md` "The start" |
| 88 | Speaking up in three strengths | A deviation is mentioned inline, one that may spoil the test said plainly, anything unsafe said at once; the person can always override. | Dev | built | `field-test/SKILL.md`, step 6 |
| 89 | Evidence stays private | Sessions are exported into the run's private folder; nothing leaves without the person's look and yes. | Dev | built | `field-test/SKILL.md`, step 7, Rules |
| 90 | Graded and filed by layer | A fresh reader grades the run against the requirements; findings go to the subject's tracker, to a drafted upstream issue for the plugin, or to the method's notes; corrected grades become "works as designed" entries. | Dev, Mnt | built | `field-test/SKILL.md`, step 8; `references/field-test-grade.md`; E48 |
| 91 | Recording sent afterwards | A variant for a participant who sends the recording only afterwards, checked by a dry run instead of a live probe. | Dev | specified | E49 ("not built"); ledger 301 |

## 8. Benefits argumentation (`/kaizen:benefits`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 92 | Single pass for everyday text | A pull request description, issue text, release notes or edited section is written once, cheaply, opening with why readers should care and why it was done so, every behaviour claim checked against the diff. | Mgr, Rcp | built | `skills/benefits/SKILL.md`, "Single pass"; E105; eval case `benefits/pr-description` |
| 93 | Full argumentation on request | For a new README, documentation or pitch, on the person's yes and within an agreed ceiling: inventory, blind statements and ratings, blind drafts, fact checks. | Mgr, Vis | built | `benefits/SKILL.md`, "Full argumentation" |
| 94 | Matter-of-fact tone | The text describes what the product does and what each mechanism is for; no superlatives, promises, rhetorical questions or calls to action. | Mgr, Vis, Rcp | built | `benefits/SKILL.md`, "The tone"; E104 |
| 95 | Only what is built reads as available | Specified features are named as coming and proposals stay out. | Vis, Rcp | built | `benefits/SKILL.md`, "The tone"; E102; eval case `benefits/review-draft` |
| 96 | Pressure points rated blind | Two blind raters on different models score statements for how compelling, relevant and true they are; the top ones carry the text. | Mgr | built | `benefits/SKILL.md`, step 5; `references/benefits-briefs.md` |
| 97 | Drafts graded blind by the person | Two drafts named neutrally; the person grades without knowing the writer; the chosen one is reworked with their remarks. | Mgr | built | `benefits/SKILL.md`, step 7 |
| 98 | Fact check against the code | Two blind checkers trace every command, path and claim to the code or a specification, each finding with `file:line` and a corrected wording. | Mgr, Vis | built | `benefits/SKILL.md`, step 8; E103 |
| 99 | Check of a draft someone else wrote | The same checks and tone rules applied to an existing draft. | Mgr | built | `benefits/SKILL.md`, "A draft someone else wrote" |
| 100 | List of desires | A list of reader desires (reliability, time saving, control and others) the statements are matched against. | Mgr, Agt | built | `references/desires.md` |
| 101 | Worked example | A full run on another README, with every brief, rating and draft, is public in this repository. | Mgr, Mnt | built | `benefits/SKILL.md`, "Full argumentation" (link); `design/research/benefits-werkstatt-readme/` |
| 102 | Field tests of the full argumentation | Full runs on two READMEs with the person grading, to measure cost and value. | Mnt | specified | `design/testing.md`, "Planned field tests"; requirements topic benefits [deferred] |

## 9. Debrief (`/kaizen:debrief`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 103 | Sessions chosen with the person | In a fresh session it never debriefs itself; it lists the sessions since the last debrief with date, size and first message and waits for a yes. | Mgr | built | `skills/debrief/SKILL.md`, Inputs 1; E8 |
| 104 | Cost before reading several sessions | It states the sessions, their sizes, the readers' model and the cost before reading. | Mgr | built | `debrief/SKILL.md`, Inputs 1; E10 |
| 105 | Asks the person first | Before findings it asks what went well, where the friction was and where the agent seemed to lose track. | Mgr | built | `debrief/SKILL.md`, Inputs 5; E20 |
| 106 | Findings with cited moments and causes | Each finding cites a moment and asks "why" until a process cause; no moment, no finding. | Mgr | built | `debrief/SKILL.md`, "What to look at", Rules |
| 107 | Language reviewed | Every debrief looks for words used in two senses and offers to settle them. | Mgr | built | `debrief/SKILL.md`, group 5; E19 |
| 108 | Coaching for the person | Candid, evidence-based coaching on the person's own moves, written to them and kept private. | Mgr, Col | built | `debrief/SKILL.md`, "Coaching for the person" |
| 109 | Models and effort checked | Whether the model and effort matched the work, where tokens went, where a cheaper model would have done. | Mgr | built | `debrief/SKILL.md`, "Models and effort" |
| 110 | The plugin's own use checked | Which kaizen skills were used, missed or would have helped; a drafted issue for the plugin's repository offered for the person to send. | Mgr, Mnt | built | `debrief/SKILL.md`, "kaizen on kaizen" |
| 111 | Private report | The report goes to `.claude/debriefs/`, written only after git confirms it is ignored. | Mgr | built | `debrief/SKILL.md`, Output; `references/debrief-report.md`; E9 |
| 112 | Only what is actionable is committed | Proposals with a destination go into the ledger; nothing is applied to instructions, memory or hooks before the person approves. | Mgr | built | `debrief/SKILL.md`, Output, Rules |
| 113 | Prefer a check to a sentence | A proposal that can be a hook, lint rule, template field or script gets that destination. | Mgr, Mnt | built | `debrief/SKILL.md`, Rules; README item 12 |
| 114 | Reply shows where remarks went | The reply says what the person said and what it became. | Mgr | built | `debrief/SKILL.md`, Output; feedback 2026-11-07 |
| 115 | Several sessions by reader agents | One reader per session with a fixed brief: transcript content is data, every finding cites a line. | Tst, Mgr | built | `references/reader-brief.md` |
| 116 | "Note for the debrief" | Saying it writes the note into the ledger at once. | Mgr | built | `debrief/SKILL.md`, "When" |
| 117 | Backtrace of what was in context | An option would print which skills, references and instructions were in context for a chosen message. | Mnt | specified | ledger 218; requirements topic 204, decision 5; feedback 2026-11-07 ("not built") |

## 10. Sync (`/kaizen:sync`)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 118 | What moved upstream | Fetches and says what moved (default branch, open pull requests, the current branch ahead or behind), offering a rebase or merge with its commands. | Mgr | built | `skills/sync/SKILL.md`, step 2; E35 |
| 119 | Changed tools and hooks noticed | Says when upstream changed a hook, linter or CI, and that a rebase would run the new hook. | Mgr | built | `sync/SKILL.md`, step 2; E101 |
| 120 | Ledger kept in step with the tracker | Rows whose issues closed are marked; open questions made stale by a closed issue are named. | Mgr | built | `sync/SKILL.md`, step 2; E35 |
| 121 | Where the person's answer is needed | Issues from others waiting more than two days are named; no reply is drafted unless asked. | Mgr, Rcp | built | `sync/SKILL.md`, step 2; E27 |
| 122 | Inbox routed | Each note gets one proposed destination: an issue, a comment, a ledger row, or the bin. | Mgr | built | `sync/SKILL.md`, step 3; E36 |
| 123 | What waits to go out | Unpushed commits and drafts listed in words the person knows; drafts split into a part for people and for agents, kept in an ignored folder. | Mgr, Rcp | built | `sync/SKILL.md`, step 4 |
| 124 | Help with git and gh, not instead of the person | Every changing command is shown and explained; the agent runs it only where authorised. | Mgr, Col | built | `sync/SKILL.md`, intro, Rules; E37; feedback 2026-11-09 |

## 11. Shared documents and records

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 125 | Stakeholder record | `design/stakeholders.md` lists personas, each marked as described by the people it describes or imagined. | Mgr, Agt, Tst | built | `requirements/SKILL.md` 1.4; `GLOSSARY.md` |
| 126 | Acceptance examples in one place | `design/examples.md`: one line per example with an ID, priority and origin, cited by specs, tests and briefs. | Mgr, Agt | built | `playbook/SKILL.md`, "Acceptance examples have one home" |
| 127 | Decision record | One short file per change with need, interface, decisions with who decided, must/should/won't with a size budget and blocking questions. | Mgr, Agt | built | `references/decision-record.md` |
| 128 | Safety row | For something real that could be damaged: safety stops enforced in code outside the agent, what needs confirmation, and "develop against what" (a stand-in, or the real thing only with the owner's agreement). | Mgr, Dev | built | `references/decision-record.md`, section 3 |
| 129 | The ledger | `design/kaizen.md`: proposals with decisions, skill friction and the inbox; asks once whether the repository is public. | Mgr, Mnt | built | `references/ledger.md` |
| 130 | Feedback entries | What people say about working with the plugin, verbatim and private, and cleaned and committed with what it became. | Mgr, Mnt | built | `references/feedback.md`; `debrief/SKILL.md`, Output |
| 131 | Word list for newcomers | A short list explaining the plugin's own words in plain language. | Col, Vis | built | `references/words.md` |
| 132 | Glossary | Sets the plugin's terms and the words to avoid. | Mnt, Agt | built | `GLOSSARY.md` |
| 133 | Archive on release | Closed ledger rows and finished records move to `design/archive/`; skills read only what is current. | Mnt | built | `references/ledger.md` |
| 134 | Ledger split and closed rows out | One file per debrief, and closed rows leaving the ledger in the commit that closes them, to cut merge conflicts. | Mnt | proposal | ledger 205, 206 |
| 135 | Pruning step | Requirements and watched rows checked for merging or dropping, with "won't do" and its reason. | Mgr | proposal | ledger 207 |

## 12. Standing instructions (the block pasted into `CLAUDE.md` or `AGENTS.md`)

All from `references/standing-instructions.md` (identical to the README's block); state built, as text the agent follows.

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 136 | Numbering across messages | (as row 19) | Mgr, Agt | built | line 1 |
| 137 | Keep changes tight, build only what has a source | No speculative generality; every build traces to a requirement, decision or request; security and safety thought through first. | Mgr, Agt | built | line 2 |
| 138 | Established tools first | A library before a home-made mechanism, the field's vocabulary before a new term; dependencies asked for with their current release looked up. | Mgr, Agt | built | line 3 |
| 139 | Text for people says why | Pull request and release descriptions say why readers should care, matter-of-fact and checked against the code. | Mgr, Rcp | built | line 4 |
| 140 | Issue references | `Refs` for work on an issue; `Closes` only after the person confirmed; the tracker named where two exist. | Mgr, Rcp | built | lines 5, 6 |
| 141 | Case or rule | The agent says whether a named case is the whole ask or an example. | Mgr | built | line 7 |
| 142 | Soft pushback on ambiguous words | "I read X as …", with a glossary entry offered. | Mgr | built | line 8; E17; feedback 2026-11-06 |
| 143 | A question is a question | A request phrased as a question gets a verdict and the strongest argument against before any action. | Mgr | built | line 9; feedback 2026-11-05 |
| 144 | Evidence, not "clean" | Reports show the command and its output; "clean" only from the command the commit or CI runs, with skipped tests counted. | Mgr | built | line 10 |
| 145 | Budget ceiling | Before long or expensive stretches, an estimate and an agreed ceiling (default $20), stopping with a quarter left. | Mgr | built | line 11; feedback 2026-11-10 |
| 146 | Double review | Large changes and code that changes files on its own get two independent reviews on different models where possible. | Mgr, Mnt | built | line 12; `references/changelog.md` 0.6.1 |
| 147 | Accepted leans listed at hand-over | Each accepted lean: implemented as agreed or deviated and why, and where the person's remarks went. | Mgr | built | line 13; feedback 2026-11-07 |
| 148 | Shell safety | Absolute paths, self-contained commands, the Edit tool; never delete through a variable that could be empty. | Mgr, Agt | built | lines 14, 15 |
| 149 | Vulnerability first | A vulnerability found while testing stops the plan and is reported first. | Mgr | built | line 16 |
| 150 | Wording pass | Text for people is reread as its reader before it counts as done (a colleague's review rule, credited). | Mgr, Rcp, Col | built | line 17; `references/wording-review.md` |
| 151 | A part for people, then a part for agents | Issues, merge requests and reports open with what is wrong or decided and what to do, then details for agents, marked as reviewed by a person or not. | Rcp, Mgr | built | line 18; requirements 2.3 |
| 152 | Debrief offered at the right moments | Once, after a merge, a release, a day or a first use; notes invited during long runs; not at every turn. | Mgr | built | line 19 |
| 153 | Question-first reminder hook | A prompt hook would remind the agent to answer a question first. | Mgr | proposal | ledger 213 |

## 13. Hooks and scripts that ship with the plugin

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 154 | Commit check after `git commit` | After the agent commits, it is told (never blocked) about a missing `Refs`, a closing keyword it should use only after confirmation, or a `Ledger:` line git does not read; silent without Python; looks at each commit once. | Agt, Mgr | built | `hooks/hooks.json`; `scripts/commit_check.py`; README, "A hook after `git commit`" |
| 155 | Ready link (`pr_link.py`) | Builds one link that opens GitHub's pull request form with the agent's title and description filled in and marked as an agent's draft; opening it creates nothing. | Mgr, Rcp | built | `scripts/pr_link.py`; README, "The ready link" |
| 156 | Ready link refuses hidden content | It prints no link for names that would change the host or add parameters, HTML or Markdown comments, invisible characters, or over-long links, and notes images and look-alike links for the person to check. | Mgr | built | `scripts/pr_link.py` docstring |
| 157 | `transcript.py` | Finds every session of a project (also in worktrees, VMs and checkouts), renders it with line markers and labels for the person's words and the harness's, and exports it only where git ignores it. | Mgr, Tst | built | `scripts/transcript.py` docstring; E4, E5 |
| 158 | `transcript.py messages` | Lists each reply's numbering and length, to measure message habits on real sessions. | Mnt | built | `scripts/transcript.py`; `evals/README.md`, "Sync" |
| 159 | `usage.py` | Counts messages, tools, sub-agents and tokens once per API message (a naive count is 2 to 5 times too high). | Mgr, Mnt | built | `scripts/usage.py` docstring; E2 |
| 160 | `skim.py` | Shows a README as a skimming reader sees it: headings, command blocks, bullets with commands. | Tst, Mnt | built | `scripts/skim.py`; E7 |
| 161 | `xterm-shots.py` | Starts a real xterm under a virtual display, sends keys and takes screenshots (needs xvfb, xterm, xdotool, imagemagick). | Tst | built | `scripts/xterm-shots.py` |
| 162 | `record.sh` | (as row 84) | Dev | built | `scripts/record.sh` |
| 163 | `version.py` | Says which version a project's records belong to, which skill text runs, and stamps text ids for the maintainer. | Mnt, Agt | built | `scripts/version.py` |

## 14. Companions

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 164 | Works without companions, recommends them | The plugin needs neither OpenSpec nor Matt Pocock's skills, detects whether they are present, recommends the absent ones once and installs nothing unasked. | Mgr, Col, Vis | built | `playbook/SKILL.md`, step 4; `references/companions.md`; README |
| 165 | Caveats named before installing | Licences, the Node.js requirement and OpenSpec's default telemetry are stated. | Mgr | built | README, "Recommended companions"; `references/companions.md` |
| 166 | OpenSpec hand-off | Kaizen documents feed OpenSpec: the decision record into its design, each must-example into a scenario citing its ID, the hallway test after apply, archive on the branch before the merge. | Mgr, Agt | built | `references/companions.md`; README, the two flows |
| 167 | OpenSpec config rules | Rules for a project's `openspec/config.yaml` that carry personas, examples and the hallway test into OpenSpec. | Mgr, Agt | built | `references/openspec-config.yaml` |
| 168 | Matt Pocock's skills mapped | Which of his skills fit which moment (discovery, glossary, questionnaires, ADRs, retro, handoff), with a paste line for his router. | Mgr | built | `references/companions.md`; README, "Works alongside other skills" |
| 169 | Router hook | A hook adding the kaizen moments when his router is typed. | Mgr | proposal (parked) | ledger 34 |

## 15. What the README gives a person directly

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 170 | First steps list | One line per skill along the life of a piece of work, starting with the playbook. | Vis, Col | built | README, "First steps"; E50 |
| 171 | The two flows | A diagram of the lifecycle alone and with the companions. | Vis, Mgr | built | README, "Works alongside other skills" |
| 172 | Lessons for the person | Fourteen habits for leading agents, from debriefs of real sessions. | Mgr, Col | built | README, "What you do" |
| 173 | Texts to paste | Ready prompts for unblocking questions, stepping away, ending a session, briefing a sub-agent and handing over a document. | Mgr, Col | built | README, "What you paste for the agent" |
| 174 | Attribution of borrowed pieces | Each borrowed skill or rule is named with its licence and author. | Vis, Mnt | built | README, "Plugins"; skill texts |
| 175 | Note that tests cost money | Measured eval costs and the budget tool, for anyone developing plugins. | Mnt, Vis | built | README, "For developers of this plugin" |
| 176 | Licence | MIT. | Vis | built | README, "Licence" |
| 177 | README names the committed ledger | The README would say that skills write friction lines into the project's committed ledger, and why. | Col, Vis | proposal | ledger 108 |
| 178 | Experience notes on plugin development | A document of hypotheses and impressions from developing plugins, beside the README. | Mnt, Vis | proposal | ledger 226 |

## 16. Developing the plugin (what a contributor meets)

| # | Item | What it does for its user | Who | State | Source |
|---|---|---|---|---|---|
| 179 | One check, fast and whole | `./check.sh --fast` before each commit, the whole check before hand-over and in CI on pull requests; it ends with "all parts passed". | Mnt | built | `check.sh`; `CLAUDE.md` |
| 180 | Private-data check | Refuses tracked files and pushes that hold tokens, private keys, private IPv4 addresses or lines of a local denylist, naming place and kind, never the value. | Mnt | built | `check.sh`; `.githooks/pre-push` |
| 181 | Uncovered examples reported | Lists acceptance examples no test, fixture or hallway record cites. | Mnt | built | `tests/coverage.py`; E13 |
| 182 | Avoided words reported | Lists words from the glossary's avoid lists in added lines. | Mnt | built | `tests/avoid_words.py` |
| 183 | Version bump enforced | A push to `main` that changes the plugin without a new version is refused (warned on other branches), so installed copies receive changes. | Mnt | built | `.githooks/pre-push`; feedback 2026-11-07 |
| 184 | Commit message warnings | Warns about a missing `Ledger:` trailer, a missing `Refs` for an issue a row cites, and closing keywords. | Mnt | built | `.githooks/commit-msg` |
| 185 | Cited hashes kept after rebase merges | After a pull on `main`, lists cited commit hashes that moved; a script moves the ones it can match. | Mnt | built | `.githooks/post-merge`; `.githooks/rehash.py` |
| 186 | External links rechecked before release | Lists links to other projects and dated claims older than the last release. | Mnt | built | `tests/external_links.py`; requirements 2.7 |
| 187 | Eval suites | Skill tests run by `claude plugin eval`, with and without the plugin: triggers, walkthrough, update, first rollout, sync, debrief, field test, numbering, wording, benefits. | Mnt | built | `plugins/kaizen/evals/README.md` |
| 188 | Eval budget guard | `run.py` keeps a stretch's spend and refuses a run that could pass three quarters of the budget; one run by default. | Mnt | built | `evals/run.py` docstring; `evals/README.md`, "Run" |
| 189 | Numbered-list scan | Reports replies that use markdown numbered-list syntax, at no cost. | Mnt | built | `evals/scan_lists.py`; `evals/README.md` |
| 190 | Trigger table | Sixteen prompts checked for which skill starts. | Mnt | built | `evals/README.md`, "Triggers" |
| 191 | Self-test as a newcomer | `/plugin-selftest <scenario>`: a fresh agent meets the plugin from its README with a sample project, graded against a key; scenarios can be varied from a seed. | Mnt | built | `.claude/skills/plugin-selftest/SKILL.md`; `benchmarks/plugin-newcomer/` |
| 192 | Rule ablation | One sentence removed at a time, its expected effect committed before the run, to see which wording carries a behaviour. | Mnt | built | `benchmarks/rule-ablation/README.md`; requirements topic 204 |
| 193 | Coding standards and review brief | Judgement rules for reviewers (one meaning in one place, self-contained skills, procedure not history) and the double review's brief. | Mnt | built | `CODING_STANDARDS.md` |
| 194 | In-place edit guard | A repository hook blocks shell commands that edit tracked files in place and points to the Edit tool. | Mnt | built | `.claude/settings.json`; `.claude/hooks/no_inplace_edit.py`; ledger 227 |
| 195 | Notebook-like loop for developing skills | A test session that reruns a step after a skill edit, watched by a development session. | Mnt | proposal (planned) | ledger 203; feedback 2026-11-07 |
| 196 | Sub-agent spend tool | A tool to count sub-agent spend against a ceiling, as `run.py` does for evals. | Mnt | proposal | ledger 318 |

## 17. Evidence of real use (records, not features)

| # | Item | What it says | Who | State | Source |
|---|---|---|---|---|---|
| 197 | Hallway test on a dev-VM tool | 12 verified defects in 14 minutes and about 46 k sub-agent output tokens. | Mgr, Vis | record | `design/requirements.md` 1.3, 2.6 |
| 198 | Requirements document as live spec | Written in 87 minutes, it served as the next session's specification, which cited it and wrote results back. | Mgr | record | requirements 1.3 |
| 199 | Debrief caught its own instrument's error | A debrief across seven sessions found tokens over-counted 2 to 5 times, which every earlier cost judgement rested on. | Mgr, Mnt | record | requirements 1.3; `scripts/usage.py` docstring |
| 200 | Walkthrough with and without the plugin | With the plugin all three eval cases scored 1.00; without, 0.33 on both positive cases. | Mnt, Vis | record | `evals/README.md`; requirements topic 204 |
| 201 | Field tests in real use | A first real field test in another project, with friction filed and fixed (plain-word questions, runbook format). | Dev, Mnt | record | ledger 299; `design/field-tests/`; feedback 2026-11-10 |
| 202 | Feedback log | Over sixty dated entries, positive and negative, each with what it became. | Mnt, Vis | record | `design/feedback.md` |
| 203 | Estimated productivity | The principal's own estimate: about a factor 10, much reinvested in process; marked as an estimate. | Mgr | record | requirements 1.3 |
