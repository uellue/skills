Write benefit statements for the kaizen plugin (the marketplace `uellue/skills`), the second step of a benefits argumentation for the repository's README. Another agent does the same task independently; you will not see each other's work. Read only; check nothing out, change no file except the one named in the message that started you, post nothing.

Worktree: `/home/dev/skills/.worktrees/readme-benefits`. Read:
- `design/research/benefits-readme/inventory.md`: what the plugin offers, one row per item, with its state (built / specified / proposal) and source. Open the sources it names when you need to understand an item.
- `design/research/benefits-readme/frame.md`, section "Stakeholders", and `design/stakeholders.md` for the full entries.
- `GLOSSARY.md`, for the plugin's words.
Read nothing else under `design/research/`.

The desires (a list the plugin's author prepared for marketing material): reliability, convenience, profit, safety, simplicity, prestige, success, flexibility, guidance, independence, time saving, fun, stability, availability, compliance, harmony, health, quality, control, more budget, insights and understanding, protecting the environment, efficiency.

Mostly gains: what the reader gains, as the purpose or effect of a feature, without superlatives or promises; fear only for a big, obvious risk, named once in the argument and paired with how the plugin avoids it. For each inventory item, at most 3 statements, each for one stakeholder and desire where a good story exists, in the form `<stakeholder> achieves <desire> through <feature> in <specific scenario> because <specific argument>`. Skip combinations without a good story; most items have only a few, some none. The scenario is concrete (a moment in a day, a task, an incident); the argument says why the feature delivers the desire there, checkable against the item's source. Mark statements about items only specified or proposed (`[specified]`, `[proposal]`). Use the glossary's words. The repository is public: no details of other projects.

Write the file named in the message that started you, as a markdown table: item (as in the inventory), stakeholder, desire, statement, state, source. Final message, under 10 lines: the count per stakeholder and per desire (the five most and least used desires), and the three strongest.
