# Worked example: the benefits argumentation for Werkstatt's README

The first full run of the method behind the `benefits` skill, on the README of Werkstatt (`uellue/werkstatt`), 2026-12-16 and 2026-12-17, in the agent machine `werkstatt-dev`. Published with the principal's permission ("all this can be public"). The files are copied as they were; the paths in them point to that session's scratch folder and to Werkstatt's branch `readme-benefits`, and show how the run was set up. Not reviewed by a person as a set.

In the order they were made:

1. `brief-inventory.md` → `inventory.md`: what Werkstatt offers, one row per item with state and source; its "Sources read" paragraph is the example for the skill's sources (Werkstatt's `design/research/benefits-inventory.md` at `a39a86c`). `stakeholders.md`: Werkstatt's stakeholder record the run used (at `4ce79fb`), with the first visitor on GitHub.
2. `brief-writer.md` → `statements-a.md`, `statements-b.md`: two blind writers on different models; `statements-merged.md`, the 358 statements numbered in shuffled order; `writer-key.json`, which writer wrote which (A or B), kept from the raters.
3. `brief-rater.md` → `ratings-1.md`, `ratings-2.md`: two blind raters; `ratings-combined.md`, the scores (compelling × relevance) side by side and the top.
4. A second round for one desire the principal cared about, profit (`principal-notes.md`): `brief-profit.md` → `statements-profit.md`; `statements-round2.md`, those mixed with anchors from the first round (`round2-key.json`); `brief-rater2.md` → `ratings2-1.md`, `ratings2-2.md`. The raters scored the principal's framing at about 4 of 9, so it stayed out of the opening.
5. `pressure-points.md`: the statements both raters scored highest, built items only, no duplicates or doubted ones; the disputed ones for the body.
6. `brief-readme.md` → `variant-1.md`, `variant-2.md`: two blind drafts; the principal graded them without knowing who wrote which; `variant-key.txt` told after grading (variant 2, by Fable, chosen for its language).
7. `brief-final.md`: the chosen draft reworked after the principal's remark that it read like marketing (`principal-notes.md`, 2026-12-17); the result is Werkstatt's README on its branch `readme-benefits`, not copied here.
8. `brief-factcheck.md` → `factcheck-opus.md`, `factcheck-fable.md`: two blind fact checks against the code, condensed from their reports, each with a list of true but irrelevant passages.
9. `brief-prior-art.md` → `prior-art.md`: research on existing skills and methods, for the skill.
10. `brief-skill.md`: the brief that built the skill from this run.

`principal-notes.md` holds the principal's words through the run, quoted; they are the source of the skill's tone and of where it applies.
