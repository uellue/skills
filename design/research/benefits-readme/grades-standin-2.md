# Grades of the two drafts, by a stand-in (2)

Blind grades of `variant-1.md` and `variant-2.md` by a stand-in for the principal, who is away. Not reviewed by a person: every line marked `[stand-in]` waits for the principal's own grading. The stand-in does not know who or what wrote either draft. Guide: the principal's words on tone (`principal-notes.md`: matter-of-fact, describing the project, pressure points "not in your face", show don't tell, everything a README normally does), `pressure-points.md`, `pressure-points-check.md` and `tone-check.md`.

## Summary

- Variant 1: grade 3. [stand-in]
- Variant 2: grade 4. [stand-in]
- Chosen for the rework: variant 2. [stand-in]
- Most important for the rework: shorten it (the standing instructions now appear three times), bring the safety limits and the eval figure back into the opening while making the opening shorter, and remove the few sentences that tell the reader what to conclude. [stand-in]

## Variant 1: grade 3 [stand-in]

Does well:

- The first sentence says what the repository is, whose it is and where it comes from, personal and without a claim: "the way I lead coding agents, written down as skills and improved from debriefs of real sessions." [stand-in]
- The opening shows both recorded figures with date and file, so the reader can check them: "every run with the plugin scored 1.00, while without it both cases that called for the skill scored 0.33 (`plugins/kaizen/evals/README.md`)." [stand-in]
- It shows the form of a question round instead of describing it, and the example carries the safety point without naming it: "- **5** Who may run it on the shared machine? No lean: that answer has to come from its owner." [stand-in]

Does badly:

- The opening is three blocks of long sentences with eight pressure points; the reader gets all of them at once, which is the "in your face" the principal objected to, only in a flat voice: "Reports follow the same rule: the agent shows the command and its output, says "clean" only from the command the commit or CI runs, and gives the number of skipped tests." (fifth sentence of the first paragraph). [stand-in]
- The skill entries stay single paragraphs of 150 to 250 words with new sentences pushed in, so the pressure points of the body cannot be found: "The decision record keeps, in one short file per change, the need, the interface, each decision with who decided, must / should / won't and the questions that block the build, so that a change picked up again weeks later starts from the record rather than from memory." (in the middle of the playbook bullet). [stand-in]
- It keeps what the tone's lines exclude and says things twice: the rhetorical question "Not sure where you are? Start with `/kaizen:playbook`.", "we would not want to work without them", and the attributions both in the entries and in "Credits". [stand-in]

## Variant 2: grade 4 [stand-in]

Does well:

- One pressure point per short paragraph, each starting from the reason and ending in the mechanism, so that the conclusion is the reader's: "An agent writes more code than the person leading it will read, so the plugin judges a tool by what it does." [stand-in]
- It shows the thing itself: three standing instructions quoted as the agent reads them, and a two-part issue marked as a sketch: "A dry run should change nothing, but it deletes the cache. Please confirm that a dry run must not write at all; a fix waits on the branch `dry-run-cache`." [stand-in]
- The body is structured so that a reader finds a skill and what each of its mechanisms is for, and it reports a weak result beside the good ones, which makes the good ones credible: "Not every case holds as well: at one acceptance run the field test's runbook format passed 1 of 3, and the evals README records it as the known weak point." [stand-in]

Does badly:

- It is 45 % longer than the current README, and the standing instructions are now told three times: quoted in the opening, explained in a section of their own, and in the block: "Besides the three lines quoted at the top, this is what some of them are for:". [stand-in]
- The opening loses what both raters put at 9 and what shows instead of tells: the safety limits on a shared machine are gone from it, and the evals come without their figure: "each case of the plugin's eval suites can run with the plugin and without it ([Developing the plugin](#developing-the-plugin-tests-cost-money))." Install starts only at line 19, after six paragraphs and a quote block. [stand-in]
- A few sentences tell the reader what to think, or recommend: "The tool is judged in a first user's hands, which is the view no reading of generated code gives." and "`/kaizen:hallway-test` shows the plugin at work soonest". [stand-in]

## Choice

Variant 2 is reworked. Its language is the more natural one, it describes what each mechanism is for, and its examples are the better ones; its faults (length, repetition, two pressure points missing from the opening) can be repaired without rewriting it. Variant 1's opening would have to be written anew. [stand-in]

## Remarks for the rework of variant 2

- **1** Shorter. Aim at no more than about 20 % above the current README. The first place to cut is the triple telling of the standing instructions: either quote in the opening or explain in the section, not both for the same line; the block stays verbatim. [stand-in]
- **2** The opening in three or four short paragraphs, so that Install comes sooner: behaviour judged, not text (hallway test with its figure, evidence, evals); the decisions stay with the person (a question is a question, the ceiling, the safety limits, the playbook as the one entry); text a person reads in a minute; improved from debriefs. [stand-in]
- **3** Put back into the opening, one sentence each, matter-of-fact: the safety limits on a shared machine (written before any runbook, the agent only reads until commands are allowed one at a time), and the eval figure (1.00 with the plugin, 0.33 without, 2026-11-07, with the file), instead of only a link to the developers' section. [stand-in]
- **4** The quoted instructions are a good idea, show don't tell, but they are long and addressed to the agent, and nothing keeps them identical to the block. Quote less (the question line and the ceiling line carry it; the evidence line with its bracket on users and groups is too much for an opening), mark an omission, and extend the check that guards the block to the quoted copies, or do not call them word for word. [stand-in]
- **5** Remove the sentences that tell or recommend: "which is the view no reading of generated code gives", "shows the plugin at work soonest", and look again at "which matters on a machine that holds other people's data". Describe what the mechanism does and stop there. [stand-in]
- **6** Take from variant 1 the sketch of a question round with leans, including its "No lean: that answer has to come from its owner" line, for the "Leans" item; it shows in two lines what the paragraph now describes. Also its sentence that the block is there "for reading, and for agents that do not load plugins". [stand-in]
- **7** No number that goes stale without a check: "Three of the nineteen standing instructions" and "Nine skills" are counted by hand. Drop the count or let the check count it. [stand-in]
- **8** For the fact checkers, before any of it counts as true: whether "passed 1 of 3 ... the known weak point" is still the state (the evals README also records a later run where the runbook format passed); "between $0.16 and $0.49 for most suites"; that the linked folder `design/research/benefits-werkstatt-readme/` exists on the branch and may be public; "is created only after asking" for `design/`. Not checked by the stand-in. [stand-in]
- **9** One voice for the author: the first line says "I", later it is "its author" and "the plugin's author". Keep the personal, modest first line; in the rest use one form. And untangle the First steps sentence where the link to "Words you will see" hangs in a bracket after the token figures. [stand-in]
- **10** Keep as they are: the profit angle as what the person no longer does by hand ("the person reads a list of findings instead of trying the tool by hand", "The maintainer reads such scores instead of rerunning a skill by hand"), the headed skill sections with their bold lead-ins, the list of hallway-test modes, the honest weak result, and everything the current README does. "Tokens are cheaper than human time" stays out, as agreed. [stand-in]
