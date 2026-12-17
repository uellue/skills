Write a new README for Werkstatt. Another writer does the same task independently; the principal grades both without knowing who wrote which. Change no file in the repository; write your README to the file named in the message that started you.

Werkstatt's worktree: `/home/dev/werkstatt/.worktrees/readme-benefits`. Read:
- `README.md`: the current README. Everything it does as a README (what Werkstatt is, installation, first steps, the commands and options, configuration, updating, where the documents are, licence and contact) the new one must do as well; facts, commands and links come from it and from the files it points to, not from memory.
- `design/stakeholders.md`: the four readers (the manager; a colleague enrolling an agent account in a VM; the LiberTEM maintainer; a first visitor on GitHub, who decides within a minute).
- `design/research/benefits-inventory.md`: what Werkstatt offers, with state (built / specified / proposal) and source. Only built things are presented as available; a specified thing may be mentioned as coming, marked so.
- `GLOSSARY.md`: Werkstatt's words; use them, not the ones it lists under _Avoid_.
- `/tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/readme/pressure-points.md`: the benefit statements that two independent raters found most compelling and relevant, per reader.

The principal's rules, in their words:
- The README should "clearly communicate the benefits to users, in particular in the first paragraphs."
- "cook a readme that somehow strikes/touches these points so that they will resonate with the reader. Sometimes just plainly stated, sometimes e.g. by choice of word, and also by choosing which properties to highlight because they bring a large benefit (many desires strongly activated)."
- Mostly pull ("I like pull with the light side"); "maybe a bit of fear for big, obvious risk factors, paired with the pull how to avoid it."
- "of course it should cover all the other bits", "everything else being the normal functionality of a README", "like installation, functionality, ...".
- "'show don't tell' where possible: Include content in the README that allows/shows users to actually do and see that for themselves (examples etc), not only talk about it."
- It should "read smooth and natural while still hitting all the pressure points".

Rules of the repository for text: correct against the sources (no claim the inventory does not back, no figure without a source); no terms coined in a session or internal names without saying what they are; short sentences, no filler; one term for each thing. Examples must be real: command lines as the current README and `docs/` give them, and output only where a source shows it (or as a clearly marked sketch); never invent output that looks like a real run.

When done, final message under 8 lines: the README's word count, its structure (the headings), and which pressure points the first three paragraphs carry.
