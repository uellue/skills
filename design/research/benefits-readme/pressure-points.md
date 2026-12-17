# Pressure points for the README

From the ratings of two blind raters on different models (`ratings-combined.md`): compelling x relevance per rater, ranked by the lower of the two. Left out: statements a rater doubted, duplicates (the earliest id of a group stays), items not built. Not reviewed by a person; checked by a stand-in (`pressure-points-check.md`).

## The opening: both raters at 9

Nine statements; S050 and S293 are the same item (the hallway test) seen as quality and as insight, kept as one pressure point with two angles.

| id | stakeholder | desire | statement | scores |
|---|---|---|---|---|
| S011 | developer | safety | The developer achieves safety through the safety limits on a shared test machine, because what the subject may touch, how a run stops and what must never happen are written before any runbook, and the agent only reads there until the developer allows commands, one at a time. | 9, 9 |
| S049 | recipient | time saving | The recipient achieves time saving through the two parts when an issue from an agent-led project arrives, because it opens with a short part for people (what is wrong or decided, what to do, one example) and keeps the details for agents below. | 9, 9 |
| S050 | manager | quality | The manager achieves quality through the hallway test on the day before a tool goes to colleagues, because a fresh agent that sees only the requirements and the user documentation tries it and reports bugs, surprises and gaps; source, tests and history are forbidden to it. | 9, 9 |
| S293 | manager | insights and understanding | The manager achieves insights and understanding through the hallway test when an agent has written more code than they will read, because the tool is judged by its behaviour in a first user's hands rather than by its generated text. | 9, 9 |
| S080 | maintainer | insights and understanding | The maintainer achieves insights and understanding through the eval suites after changing a skill, because each case runs with the plugin and without it, which shows what the skill's text changes in the agent's behaviour. | 9, 9 |
| S092 | manager | reliability | The manager achieves reliability through evidence when an agent reports that the tests pass, because the report shows the command and its output, says "clean" only from the command the commit or CI runs, and gives the number of skipped tests. | 9, 9 |
| S097 | manager | more budget | The manager achieves more budget through the ceiling before a long stretch without check-ins, because the agent gives an estimate, agrees a ceiling (default $20 at list price) and stops with a quarter of it left. | 9, 9 |
| S112 | Colleague starting with agents | guidance | The colleague starting with agents achieves guidance through the playbook when they have a vague idea and do not know whether to write requirements or start coding, because `/kaizen:playbook` says where the work stands and which skill fits now, and leaves the decision to them. | 9, 9 |
| S194 | Manager | control | The manager achieves control through "a question is a question" when they ask "should we drop the cache?", because the agent answers with a verdict and the strongest argument against before acting, and acts only if the step is cheap to undo. | 9, 9 |

## The body: 9 and 6

Seven statements tie at the cut-off (lower score 6, sum 15); the skill asks for the top 10 to 12 and does not say how to break a tie, so all seven are pressure points for the body, none for the opening. S031 is a record of use (state "record" in the inventory), not a feature: true, and kept as evidence.

| id | stakeholder | desire | statement | scores |
|---|---|---|---|---|
| S019 | Developer field-testing their own tool | safety | The developer field-testing their own tool achieves safety through the "what it reaches" round before their service first runs on a shared test machine, because the step that touches the real thing stays blocked until its owner has set the limits. | 9, 6 |
| S027 | Developer field-testing their own tool | reliability | The developer field-testing their own tool achieves reliability through channels checked before the run when the agent watches through a forwarded port and a log folder, because each channel is tested with a harmless probe and the result shown, so it does not fail during the one real run. | 9, 6 |
| S028 | manager | time saving | The manager achieves time saving through leans in an interview round of several open questions, because the agent states its preferred answer with each question and "yes" accepts it. | 6, 9 |
| S031 | First visitor | insights and understanding | The first visitor achieves insights and understanding from the recorded hallway test on a dev-VM tool, because it found 12 verified defects in 14 minutes with about 46 k sub-agent output tokens. | 6, 9 |
| S074 | developer | control | The developer achieves control through the runbook when commands are to run on their own machine, because it lists the variables first and then one command per line with a comment, is gone through together, and is never a script handed over as "run this". | 9, 6 |
| S275 | Colleague starting with agents | control | The colleague starting with agents achieves control over what agents cost, their first question about them, through the budget ceiling, because an estimate comes before every long or expensive stretch. | 6, 9 |
| S285 | first visitor | simplicity | The first visitor achieves simplicity through the playbook when they wonder where to begin with nine skills, because one skill is the entry: it proposes the next one, and the person decides. | 6, 9 |

## Disputed: one rater 6 or more, the other 4 or less

For the body, not the opening (the skill, step 5).

| id | stakeholder | desire | statement | scores |
|---|---|---|---|---|
| S003 | Colleague starting with agents | convenience | The colleague starting with agents achieves convenience through the first rollout in a checkout they cloned this week, because one command finds the instruction file, records, tracker and test command for them instead of asking them to know where each lives. | 4, 9 |
| S007 | Manager | stability | The manager achieves stability through the decision record when they return to a change after three weeks, because one short file holds the need, the interface, each decision with who decided, the must/should/won't list and the blocking questions. | 9, 4 |
| S038 | Developer field-testing their own tool | safety | The developer field-testing their own tool achieves safety through private evidence after a run on a machine with others' data, because sessions are exported into the run's private folder and nothing leaves without their look and yes. | 9, 4 |
| S183 | Developer field-testing their own tool | safety | The developer field-testing their own tool achieves safety through protected originals when the hallway test runs their tool on real data, because data are copied into scratch, originals made read-only and compared by checksum afterwards, and a copy is made first where none exists. | 9, 4 |
| S008 | Manager | quality | The manager achieves quality through the case-or-rule question when they say "fix the crash on empty files", because the agent asks whether that is the whole need or an example of a rule about all empty inputs, before it builds the narrower fix. | 4, 6 |
| S051 | Manager | health | The manager achieves peace of mind through protected originals when an agent tests a tool on the only copy of last week's measurements, because the test works on a scratch copy and a checksum afterwards shows the originals unchanged. | 6, 4 |
| S055 | coding agent | guidance | The coding agent achieves guidance through the rule on sources when it sees a further improvement in the middle of a task, because the rule says to name it as a next step where no requirement, decision or request asks for it. | 4, 6 |
| S071 | Colleague starting with agents | success | The colleague starting with agents achieves success through the lessons for the person before their first long agent session, because fourteen habits for leading agents come from debriefs of real sessions. | 4, 6 |
| S139 | maintainer | reliability | The maintainer achieves reliability through the text id when they try an edited skill in a session that is still open, because each skill checks its own text against the one on disk and says when the session runs an older text. | 6, 4 |
| S160 | Manager | efficiency | The manager achieves efficiency through the process sized to the change when they ask for a small option in a script, because the playbook offers the small path (a five-line need note, one walk-through table, examples, hallway test) instead of the full sequence. | 4, 6 |

## Profit, second round

The principal's framing of profit (less strain on human cognition, as much as possible delegated to agents, the hallway test and the double review named) had two statements in the first round, scored 4 and 2 by the lower rater. A second round (`brief-profit.md`, 24 statements by two blind writers mixed with 8 anchors, `round2-key.json`) gave this:

- The raters of the second round scored lower overall: the anchors S050, S097 and S194, all 9 and 9 in the first round, got 6 and 4, 2 and 2, and 6 and 9. Measured against the anchors, the best profit statements (lower score 6) stand level with the first round's top.
- Those best ones restate pressure points above with the delegation made explicit: R19 and R15 (the hallway test does the first-user trial, bug claims checked before the manager sees them; the record of 12 verified defects in 14 minutes), R04 (the recipient reads a few lines and passes the rest to their own agent), R05 (the maintainer reads eval scores instead of rerunning a skill by hand).
- The double review, which the principal named, scored 4 and 4 and was doubted by both raters for "on different models" without "where possible". It stays out of the opening; it may appear in the body as what the standing instructions ask.
- So profit goes in as an angle on existing pressure points (what the person no longer does by hand), not as its own claim. "Tokens are much cheaper than human time" stays the principal's claim: nothing in the repository measures it.

| id | statement | scores | source |
|---|---|---|---|
| R19 | The manager achieves profit through the hallway test when a tool is about to go to colleagues, because a fresh sub-agent that sees only the requirements and the user documentation does the first-user trial, writes its expectations before running, and each bug claim is checked against the code before the manager sees it; on a dev-VM tool this gave 12 verified defects in 14 minutes and about 46 k sub-agent output tokens. | 9, 6 | profit-B |
| R15 | The manager achieves profit through the hallway test when a tool is about to be handed to colleagues, because a fresh agent that sees only the requirements and the user documentation does the first-user trial and writes its expectations before each run, so the manager reads a list of findings instead of trying the tool by hand; in one recorded test of a dev-VM tool this gave 12 verified defects in 14 minutes for about 46 k sub-agent output tokens. | 9, 6 | profit-A |
| R04 | The recipient of agent output achieves profit through the two-part form when an issue or a pull request from an agent-led project arrives, because it opens with a short part for people (what is wrong or decided, what to do) and keeps versions, commits and commands in a separate part marked as reviewed by a person or not, so they read a few lines and can pass the rest to their own agent. | 6, 9 | profit-A |
| R05 | The plugin maintainer achieves profit through the eval suites when a skill text was changed and its effect must be shown, because `claude plugin eval` runs each case with and without the plugin and graders score the result, within a budget `run.py` enforces, so the maintainer reads scores instead of rerunning the skill by hand; for the walk-through, all three cases scored 1.00 with the plugin and both positive cases 0.33 without. | 6, 9 | profit-A |
| R17 | The manager achieves profit through the list of accepted leans at every hand-over, because the agent states for each accepted lean whether it was implemented as agreed or deviated and why, and where the manager's remarks went, so checking a hand-over against the conversation is done by the agent, not from the manager's memory. | 6, 6 | profit-B |
| R28 | The manager achieves profit through the numbering and message habits when several questions and decisions are open across a long session, because each message is about fifteen lines with one question or decision at a time and every item keeps one number, so the person answers by number and does not have to hold the list of open items in their head. | 6, 6 | profit-A |

## Left out

Doubted by a rater, among the high scorers: S212 (field test fitted around real work), S168 and S189 (the README "was fact-checked": not yet true), S179 (figures not in the inventory; they are in the current README), S250 (compliance with the ER-C form overclaims). Not built: S034, S137, S145.

Stakeholders without a statement in the top: the coding agent (best S222, 6 and 6) and the fresh tester agent (best S067). Both read the skills, not the README, so this is expected.
