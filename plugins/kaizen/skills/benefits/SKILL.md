---
name: benefits
description: Write text people read so that it says why they should care, matter-of-fact and true. A single pass for every pull request description, issue text and release notes and for an edited section; on the person's yes, a full benefits argumentation for a new or reworked README, public documentation or pitch as a whole (the product matched against its stakeholders' desires and fears, arguments rated blind, drafts graded blind, every claim checked against the code). Use it whenever the user wants a README, documentation or a pitch written or reworked, asks why anyone would use this or wants the benefits brought out, says a text "reads like marketing", or a pull request description, issue text or release notes are to be written.
---

# Benefits argumentation

Text id `5a3ab427`: first run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/version.py benefits 5a3ab427` as it stands and pass on what it prints, if anything (it is silent when all is well; if it fails, carry on).

A reader looks first for whether a text concerns them. This skill puts the reasons that matter to them where they look first, without selling: it lists what the product or change offers, matches each item against what its stakeholders desire and fear, keeps the arguments that independent raters find compelling, relevant and true (the **pressure points**), and writes a text that describes what the product does and what each mechanism is for, so that the reader draws the conclusion. Every claim is then traced to the code or a specification.

Use plain words with the person: explain a term of this plugin the first time you use it with them, as `${CLAUDE_PLUGIN_ROOT}/references/words.md` does; keep a message to about fifteen lines, one step or question at a time; number items as bold labels (`- **7**`, never `7.`), one sequence across messages, never restarting while any is open.

## Which form

- **Single pass**, the default: a pull request description, an issue text, release notes, and an edit of a section of a README or documentation. Cheap: one writer, no blind writers, raters or drafts. A pull request description is not a job for an agency.
- **Full argumentation**: a new or reworked README, public documentation or pitch as a whole, and only on the person's yes. Propose it in one line with its estimate in minutes and dollars at list price, and agree a ceiling (standing instructions). No cost was measured in the worked example, so the estimate is a guess and says so; the first field tests will measure it. After each step, compare the spend with the ceiling and stop with a quarter left.

Say which form you take, in one line, and let the person correct it.

**Who writes.** A README, documentation, a pull request description and release notes (not a commit message) are written by Fable (a Claude model) unless the person says otherwise; a pull request description or release notes through one sub-agent when the session runs another model; an issue text by the session itself. Where the session cannot choose models, say so and use what it has.

**Blind**, in the full argumentation: each blind step is done by two sub-agents, never by the session (it knows the person's preferences and the other outputs), on different models where the session can choose, one of them Fable for the writers and drafters. Each is told only that another agent does the same task independently and that they will not see each other's work.

## The tone

It holds in both forms, and every drafter's brief carries it:

- Describe what the product does and what each mechanism is for, in the third person: "The machine gets none of the host's credentials, so that a session that is tricked cannot act as its owner." Each benefit is the purpose or effect of a mechanism, shown with its example.
- "You" only in steps the reader follows (installing, first steps).
- Plain claims, each with its basis: speed, security or privacy only with the mechanism or measurement behind it; "ensure", "guarantee", "never", "always" and superlatives only where the code makes them true (Google's developer documentation style guide, "Avoid excessive claims"). Rhetorical questions and calls to action are cut too (the person's remark in the worked example).
- Mostly gains: what the reader gains. Fear only for a big, obvious risk, paired with how the product avoids it.
- Show, don't tell: real commands and examples taken from the current text, the docs or the code; output only from a source, or as a sketch marked as such.
- Only what is built reads as available; what is specified is named as coming, and a proposal stays out.
- A pressure point is struck by what comes first, by the choice of word, by the example, and sometimes plainly; never all of them on one line.

## Where the information comes from

Every step reads sources, never memory. The lists are examples, not limits: a project may have others (support tickets, analytics, user surveys, sales notes, a funder's call text), so ask the person in the frame which exist, and name in each output what was read.

- **The inventory** (what the product offers, and how far each item is): the current text and the user documentation, the glossary, the specifications, the requirements and design records with the person's decisions, the plan, the commands' help and usage texts, the code and what it installs or places, the tests (as evidence of what holds), open issues and pull requests (for "specified" and "proposal").
- **The stakeholders, their desires and fears**: the stakeholder record, requirements interviews, walk-throughs, hallway-test and field-test records, debriefs and the ledger, issue and support threads from real users, and the person's own words in the session, quoted.
- **The pressure points and the tone**: the person's remarks and grades, quoted, and the raters' notes.
- **The fact checks**: the code and the specifications, never another text; the tests; the commands' help.
- **A single pass**: the diff, the issue it serves, the commit log, the review findings.

## Full argumentation

Each step's output is a file in the project's research folder (`design/research/benefits-<text>/`, or where the playbook placed `design/`) or the session's scratch folder, said which before the first; the briefs for the sub-agents are in `${CLAUDE_PLUGIN_ROOT}/references/benefits-briefs.md`, the list of desires in `${CLAUDE_PLUGIN_ROOT}/references/desires.md`. Keep each brief next to its output, so the run can be repeated.

1. **Frame.** The text, its readers, where it appears, and whether it is public. If a text exists, everything it does as a text (installing, first steps, options, configuration, updating, licence, contact) the new one does too. Done when the person confirmed the frame and the ceiling.
2. **Inventory.** One row per item a reader would notice (a command, an option, a property, a safeguard, a habit the product enforces, a document they get): what it does for its user in one plain sentence, who meets it, its state (built on the default branch, specified, proposal) and its source (file and section). A sub-agent may write it. Done when every row has a state and a source.
3. **Stakeholders**, from the stakeholder record (`design/stakeholders.md`); for a public text add the first visitor, who has not yet decided to read on. With no record, offer `/kaizen:requirements` (section 1.4) or ask who reads the text, and mark entries you were not told as assumed. Done when the person confirmed the list.
4. **Statements**, by two blind writers, from the inventory, the stakeholders and the list of desires, in the form `<stakeholder> achieves <desire> through <feature> in <scenario> because <argument>`, at most 3 per inventory item. Merge them, number them (S001 …) in shuffled order, and keep which writer wrote which in a key file the raters never see. Done when the merged file and the key exist.
5. **Ratings**, by two blind raters: compelling 0 to 3, relevance 0 to 3, true yes or doubt, duplicate-of. Each rater's score is compelling × relevance; rank by the lower of the two. Leave out items not built and every statement either rater doubts; of a duplicate group, the earliest id stays. The top 10 to 12 are the pressure points (in the worked example, the eleven at 9 and 9). **Disputed** means one rater at 6 or more and the other at 4 or less: those go into the body, not the opening. Done when the person has seen the pressure points and the disputed ones.
6. **A second round**, at most one, when a desire the person cares about scored low: the writer brief for one desire (6 to 12 statements), mixed with anchors (first-round statements whose scores are known) under fresh ids, the key kept apart, rated by two blind raters with the second-round brief and ranked as in step 5. If the raters still score it low, it stays out. Done when it is in the pressure points or recorded as left out.
7. **Drafts**, by two blind drafters, from the current text, the inventory, the stakeholders and the pressure points. The session names the drafts neutrally (variant 1, variant 2) in random order, writes the key file before showing them, checks both against the tone's lines and shows its findings with them, and names no model until the person's grades are in. The chosen draft is reworked by Fable, as a sub-agent, with the person's remarks (the rework brief); the other is only a checklist for a fact or an example the chosen one lacks. The session checks the reworked text against the tone again. Done when the person accepted the reworked text.
8. **Fact checks**, by two blind checkers, against the code and the specifications: every command, option, path, link and output sketch; every claim of what a mechanism does or prevents, traced to the code or a specification, not to another text; nothing only specified reading as built; everything the old text told its readers still there or deliberately dropped ("nothing lost" holds only for what is still true). Each finding quotes the line, says what is wrong, cites `file:line` and gives a corrected wording; a separate list names passages that are true but look irrelevant to the readers, as suggestions. Check each finding against the source yourself before applying it. Done when every finding is applied or answered.
9. **Hand-over.** The text; the pressure points and where each is struck; each fact-check finding and what became of it; the list of passages the person may drop; what you could not check; the cost of each step. Publishing it is the person's act.

A worked example with every brief, the inventory with its "Sources read" paragraph, the ratings, the person's notes and both drafts is at https://github.com/uellue/skills/tree/main/design/research/benefits-werkstatt-readme (an installed plugin does not carry it).

## Single pass

1. **Inventory and readers.** The branch's log and diff (against its base), the issue it serves, and what is only specified around it; the readers are the reviewers, the people who will use the change and the agents who will work on it next.
2. **Write**, in the tone above, as the standing instructions' part for people: first what changes for whom and why they should care, a proposal the person may reorder or cut; then why it was done this way, with the alternative not taken where there was one; then the changes grouped by area, from the log and the diff, so that nothing is left out; size is not importance. The issue line (`Refs` or `Closes`) as the standing instructions say. An issue text says what was observed, whom it affects, what is asked and the code it concerns; done when each is there. Release notes are short and on point: first what changes for users, from the commits since the last release; done when every commit is accounted for.
3. **Check each claim against the diff**: what the description says the change does, the diff does; anything only specified reads as not in this change. Done when every sentence about behaviour points to a hunk or names a source.

**A draft someone else wrote**: the kind of text decides. A README or public documentation gets the two blind fact checkers of step 8 on the person's word; anything else, or without that word, the session checks it alone, with the same checks and the tone's lines. Each finding with a corrected wording.

## Prior art

The Value Proposition Canvas (Osterwalder, Strategyzer: jobs, pains and gains against products, pain relievers and gain creators) gives the vocabulary: desires are gains, fears are pains, a statement is a gain creator or a pain reliever. Features–advantages–benefits is the statement's shape ("through <feature> … because <argument>"). Message testing rates claims on appeal, relevance and believability; the raters here check truth against the code instead of belief. The `readme-benefit-writer` skill (github.com/mohitagw15856/pm-claude-skills) turns features into benefits for one user and asks a stated basis for claims of speed, security or privacy. Read in full for this skill: that skill's `SKILL.md` and Google's page; the other three are named from search summaries (the worked example's `prior-art.md`). What this skill adds: stakeholders × desires as a grid, blind writers and raters on different models, a "true" rating, an inventory with state and source per item, a fact check against the code, and persuasion through a matter-of-fact description of mechanisms.

## Rules

- No claim without a source in the inventory, the diff or the code; a figure without a source is left out.
- The person grades the drafts and decides what is published; nothing is posted or pushed without their word.
- After a full argumentation, or when something in this skill did not fit, one line into the project's ledger under `## Skill friction`: what did not fit, or that nothing did. If the file is new, announce it first (playbook, Rules).
- Offer the debrief in one line (`/kaizen:debrief`) when a full argumentation ends or this was the skill's first use in the project.
