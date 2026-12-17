Write benefit statements for Werkstatt, the second step of a benefits argumentation for its README. Another writer does the same task independently; you will not see each other's work. Read only; change no file in the repository.

Werkstatt's worktree: `/home/dev/werkstatt/.worktrees/readme-benefits`. Read:
- `design/research/benefits-inventory.md`: what Werkstatt offers, one row per item, with its state (built / specified / proposal) and source. Open the sources it names when you need to understand an item.
- `design/stakeholders.md`: the four stakeholders (the manager; a colleague enrolling an agent account in a VM; the LiberTEM maintainer; a first visitor on GitHub).
- `GLOSSARY.md`, for Werkstatt's words.

The desires, the principal's list prepared for marketing material: reliability, convenience, profit, safety, simplicity, prestige, success, flexibility, guidance, independence, time saving, fun, stability, availability, compliance, harmony, health, quality, control, more budget, insights and understanding, protecting the environment, efficiency.

The principal's rules for the argumentation: mostly "pull": what the reader gains ("I like pull with the light side"). "Maybe a bit of fear for big, obvious risk factors, paired with the pull how to avoid it." Never push with fear alone.

The task: for each inventory item, write short sentences in this form, one per stakeholder and desire where a good story exists:

`<stakeholder> achieves <desire> through <feature/functionality/property of Werkstatt> in <specific scenario> because <specific argument/justification>.`

Skip a combination where you cannot find a good story; most items will have only a few, some none. The scenario must be concrete (a moment in a day, a task, an incident), and the argument must say why the feature delivers the desire there, checkable against the item's source. Where an item answers a big, obvious risk, you may name the risk once, in the argument, paired with how Werkstatt avoids it. Mark statements about items that are only specified or a proposal with `[specified]` or `[proposal]`. Use Werkstatt's terms from the glossary; no internal names a reader would not know without saying what they are.

Write your statements to the file named in the message that started you (a markdown table: item (as in the inventory), stakeholder, desire, statement, state, source). Then, as your final message, under 10 lines: the number of statements, per stakeholder and per desire (the five most and least used desires), and the three statements you find the strongest. Also the tokens and minutes you used, if you know them.
