Rate benefit statements about Werkstatt, the third step of a benefits argumentation for its README. Another rater does the same task independently; you will not see each other's ratings. Read only; change no file in the repository.

Read first:
- `/home/dev/werkstatt/.worktrees/readme-benefits/design/stakeholders.md`: the four stakeholders (the manager; a colleague enrolling an agent account in a VM; the LiberTEM maintainer; a first visitor on GitHub). Put yourself in each one's shoes.
- `/home/dev/werkstatt/.worktrees/readme-benefits/design/research/benefits-inventory.md`, only where you need to understand an item or check a claim.

The statements: `/tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/readme/statements-merged.md` (358 rows, each "<stakeholder> achieves <desire> through <feature> in <scenario> because <argument>"). Several may say nearly the same thing.

Rate each statement, as the stakeholder it names would feel reading it:
- **compelling** 0 to 3: would this make them want Werkstatt? 0 = shrug, 1 = nice, 2 = a real reason, 3 = a reason to try it today.
- **relevance** 0 to 3: how often and how much the scenario matters in that stakeholder's actual work (their entry in the record), 0 = rarely or never, 3 = daily or decisive.
- **true** yes / doubt: doubt when the argument overclaims against the inventory (say why in a few words).
- **duplicate-of**: the id of a statement it essentially repeats, if any (the earlier id).

Write your ratings to the file named in the message that started you, as a markdown table: id, compelling, relevance, true, duplicate-of, note (at most 12 words, only where useful). Every id must appear once.

Final message, under 12 lines: the 10 ids you would build the README's opening on (highest compelling × relevance, across stakeholders, no duplicates), and in one sentence per stakeholder what their strongest reason to want Werkstatt is. Also tokens and minutes used, if you know them.
