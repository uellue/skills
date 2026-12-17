# Briefs for a benefits argumentation

The briefs the `benefits` skill gives its sub-agents, from a README (the worked example: https://github.com/uellue/skills/tree/main/design/research/benefits-werkstatt-readme). Generalized from its `brief-*.md` files; not yet run as written: the cap of 3 statements per item, the rater's final message, the tone in the drafter's brief (added after grading there) and the rework brief (from `brief-final.md`). Fill in the angle brackets; keep each filled brief next to its output. Every sub-agent reads only, writing only the file its brief names. Two sub-agents doing the same step are told "another agent does the same task independently; you will not see each other's work", and nothing more of each other.

## Inventory

Make an inventory of what <product> offers, as the first step of a benefits argumentation for <text>. Sources: <the ones the skill lists for the inventory and the person named>. Start the file with a "Sources read" paragraph naming each, and what was not run. Write <file>: one row per item a reader would notice (a command, an option, a property, a safeguard, a habit the product enforces, a document they get), grouped by area. Per row: a short name, what it does for its user in one plain sentence (no internal names), who meets it (<the stakeholders>), its state (built on the default branch, specified but not built, or only a proposal) and its source (file and section). Completeness over polish. Final message: rows per area and per state.

## Writer of statements

Write benefit statements for <product>. Read <the inventory>, <the stakeholder record>, <the glossary>. The desires: <the list from desires.md>. Mostly gains: what the reader gains, as the purpose or effect of a feature, without superlatives or promises; fear only for a big, obvious risk, named once in the argument and paired with how <product> avoids it. For each inventory item, at most 3 statements, each for one stakeholder and desire where a good story exists, in the form `<stakeholder> achieves <desire> through <feature> in <specific scenario> because <specific argument>`. Skip combinations without a good story. The scenario is concrete (a moment in a day, a task, an incident); the argument says why the feature delivers the desire there, checkable against the item's source. Mark statements about items only specified or proposed. Use the glossary's words. Write <file> as a table: item, stakeholder, desire, statement, state, source. Final message: the count per stakeholder and per desire, and the three strongest.

**Second round** (one desire): the same, for <desire> only, with the person's view of it in their words: <quote>. 6 to 12 statements in all, not per item; no figure you cannot source (the person's claim stays theirs). Final message: the number of statements.

## Rater

Rate the benefit statements in <file>. Read <the stakeholder record> and put yourself in each stakeholder's shoes; open <the inventory> where you need to check a claim. Rate each statement as the stakeholder it names would feel reading it:
- compelling 0 to 3: 0 shrug, 1 nice, 2 a real reason, 3 a reason to try it today;
- relevance 0 to 3: how often and how much the scenario matters in that stakeholder's work, 0 rarely, 3 daily or decisive;
- true: yes, or doubt when the argument overclaims against the inventory (say why in a few words);
- duplicate-of: the earlier id it essentially repeats.

Write <file> as a table: id, compelling, relevance, true, duplicate-of, note (at most 12 words). Every id once. Final message: each stakeholder's strongest reason in one sentence.

**Second round**: the same brief on <the mixed file>; its rows are not told apart. Final message: the 3 ids you find most compelling.

## Drafter

Write <text> for <product>; another writer does the same, and the person grades both without knowing who wrote which. Read <the current text>, <the stakeholder record>, <the inventory>, <the glossary>, <the pressure points>. Everything the current text does as a text it does too; facts, commands and links come from it and the files it points to, not from memory. Only built items read as available. The first screen carries the main pressure points; strike them so that they resonate, sometimes plainly, sometimes by the choice of word or of which property to show. The tone: <the tone section of the skill, pasted>. Examples are real; output only from a source or as a marked sketch. Write <file>. Final message: word count, headings, which pressure points the first three paragraphs carry.

## Rework of the chosen draft

Turn <the chosen draft> into <text>. The person chose it blind; their remarks: <quotes>. Keep its pressure points and examples; change what the remarks ask. The tone: <the tone section, pasted>. From the other draft, <file>, take only a fact or example the chosen one lacks and the current text covers. Check commands, paths and links against <the current text>; nothing only specified reads as available; sketches stay marked. Reread it as each stakeholder in <the stakeholder record>. Write <file>. Final message: word count, what you took and corrected, what you could not check.

## Fact checker

Fact-check <text> (<commit>) against the code and documents of <the repository> (<the folders>); the text it replaces is <old version>. Check every command, option, path, output sketch and link; trace every claim of what a mechanism does or prevents to the code or a specification, not to another text; check that nothing only specified or proposed reads as built; check that everything the old text told its readers is still there or deliberately dropped ("nothing lost" holds only for what is still true; a statement the code no longer backs is correctly absent). Known open points: <list>. Do not judge tone. Final message: each finding with the quoted line, what is wrong, the source (`file:line`) and a corrected wording; what you checked and found correct; what you could not check; then, separately, passages that are true but look irrelevant to the readers, each with one line on why, as suggestions.
