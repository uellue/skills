Build a new skill of the kaizen plugin, `benefits`, on the branch `benefits-skill` in the worktree `/home/dev/skills/.worktrees/benefits` (made from upstream/main adb1598). Commit there; do not push, do not post anywhere, do not check out anything in `/home/dev/skills`, `/home/dev/werkstatt` or `/home/dev/devvm` (other worktrees and the main checkouts are someone else's).

Follow the skills repository's own rules: its `CLAUDE.md` in the worktree (version stamp `python3 plugins/kaizen/scripts/version.py --stamp`, the `Ledger:` trailer, `GLOSSARY.md` changes in the same piece of work, `design/requirements.md` and `design/examples.md` with IDs and sources, `./check.sh`). Switch the hooks on in the worktree (`git config core.hooksPath .githooks`). Use the `mattpocock-skills:writing-for-agents` skill for the skill text; read two existing skills (`plugins/kaizen/skills/hallway-test/SKILL.md`, `.../requirements/SKILL.md`) for the house style.

## What the skill does

The benefits argumentation, the principal's method from product management, adapted: systematically match a product (or a change) against its stakeholders' desires and fears, derive arguments, and write a text that strikes these pressure points while reading naturally and staying factual. It was run once in full on Werkstatt's README; the material of that run is the worked example (below).

The full path (READMEs, documentation, pitches):
- an inventory of what the product offers, each item with its state (built / specified / proposal) and source;
- the stakeholders from the project's `design/stakeholders.md` (the plugin's existing record), adding the first visitor where the text is public;
- statements `<stakeholder> achieves <desire> through <feature> in <scenario> because <argument>`, by two blind writers (different models), from the list of desires;
- two blind raters: compelling 0-3, relevance 0-3, true yes/doubt, duplicate-of; the top statements become the pressure points, which the person checks;
- two drafts written blind and graded blind by the person (who wrote which is told after grading);
- the tone: matter-of-fact, describing what the product does and what each mechanism is for, "you" only in steps the reader follows, no promises, superlatives, rhetorical questions or calls to action; the pressure points are struck so that the reader draws the conclusion;
- mostly pull; fear only for a big, obvious risk, paired with how the product avoids it;
- show, don't tell: real commands and examples, output only from a source or as a marked sketch;
- two blind fact checks (different models) against the code, each claim traced to code or spec; "nothing lost" only for what is still true; a separate list of true but irrelevant passages for the person to drop.

The small path (pull request descriptions, issue texts, release notes): cheap. "PR descriptions should remain cheap! You wouldn't let a PR agency write them." The diff and the issue are the inventory, the reviewers and users are the stakeholders; one pass that names why a person or agent should care and why it was done this way, in the same tone, with the claims checked against the diff. No blind writers, no raters.

Model choice, the principal's words: "use Fable for important public human facing text (README, documentation, PR (but not commit message), unless instructed otherwise". The skill says so: products written for people are Fable's (one of the two blind writers and drafters on the full path, the writer on the small path); the skill text itself is for agents.

## Where it goes besides the skill

- **The playbook** (`plugins/kaizen/skills/playbook/SKILL.md`) and **the standing instructions** (`plugins/kaizen/references/standing-instructions.md`): whenever text for people is written, pull request descriptions included, the skill's small path applies; the full path for READMEs and public documentation. The principal: "put it in the playbook and instructions for whenever human facing text is written, i.e. also PR descriptions. If it is factual and with appropriate language, this helps to highlight why a human or agent should care about this and why it was done in this way." Keep the added standing-instruction text short; it is loaded by every session. Add the Fable line there too.
- **References** (public; the principal: "public please! No secrets there"): the list of desires and the tested briefs, made general (no Werkstatt paths), in `plugins/kaizen/references/`. The list of desires, the principal's, prepared for marketing material: reliability, convenience, profit, safety, simplicity, prestige, success, flexibility, guidance, independence, time saving, fun, stability, availability, compliance, harmony, health, quality, control, more budget, insights and understanding, protecting the environment, efficiency.
- **Glossary:** "benefits argumentation" and "pressure point", in the glossary's format.
- **The worked example** in `design/` (the principal gave permission for this to be public: "they should go into the design of skills and all this can be public (I give permission, our work here and I can decide)"): copy the Werkstatt run's material from `/tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/readme/` into a folder such as `design/research/benefits-werkstatt-readme/` with a short README saying what each file is and in which order it was made. Files: the briefs (`brief-*.md`), `statements-*.md`, `ratings*.md`, `pressure-points.md`, `principal-notes.md`, `variant-1.md`, `variant-2.md`, `variant-key.txt`, `factcheck-*.md`, `prior-art.md`, `writer-key.json`, `round2-key.json`. Run `python3 -I tools/check_private_data.py --files` on each before committing; scratchpad paths in them stay as they are (they show how the run was set up) unless the check objects.
- **Prior art** in the skill's description and a short section of the skill, from `prior-art.md` (its URLs as reported there; the two confirmed by the main session: the `readme-benefit-writer` skill and Google's "Avoid excessive claims"): the Value Proposition Canvas (jobs, pains, gains), features–advantages–benefits, message or claims testing, Google's developer style guide on excessive claims. Take from them what fills a gap (for example "no claim of speed, security or privacy without a stated basis"); say what this skill adds.

## Verification

- Eval cases in `plugins/kaizen/evals/benefits/` (read `plugins/kaizen/evals/README.md` first: the one place that says how to run them, the budget rules, `run.py`). A small sample project as fixture with three traps: a feature that is only specified (the text must not present it as built), a false claim in a given draft (the fact check must catch it), a salesy draft (the tone check must flag it); plus one case for the small path on a pull request description (cheap: no sub-agents spawned for blind steps). One trigger case for the skill. Run each case once through `run.py` with a stretch budget of $10 (`--new-stretch 10`); report the results and the cost.
- Field tests on devvm's and skills' READMEs come after the merge; name them in `design/testing.md` or where the repository lists planned tests.

## Budget

The session's ceiling for this work is $40; stop at $30 and report. Tell the main session if the evals would push past it.

## Hand-back

Final message under 15 lines: the commits (hash and subject), the files per area, the eval results with cost, `./check.sh`'s last line, what you deviated from in this brief and why, and open questions.

## Added after launch: where the information comes from

The principal: "does it also include the sources of information that we used here, as examples and inspiration but not limited to it?" A section on sources per step (inventory; stakeholders, desires and fears; pressure points and tone; fact checks; small path), with the Werkstatt run's as examples, saying a project may have others and the skill asks which exist. The Werkstatt inventory and stakeholder record copied into the worked example.
