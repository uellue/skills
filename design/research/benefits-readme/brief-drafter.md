Write the README for the kaizen plugin's marketplace (`uellue/skills`); another writer does the same, and the person grades both without knowing who wrote which. Read only; check nothing out, change no file except the one named in the message that started you, post nothing.

Worktree: `/home/dev/skills/.worktrees/readme-benefits`. Read: the current `README.md`; `design/stakeholders.md` and `design/research/benefits-readme/frame.md`; `design/research/benefits-readme/inventory.md`; `GLOSSARY.md` (use its terms, not those it lists under _Avoid_); `design/research/benefits-readme/pressure-points.md` and the person's (stand-in) remarks on them in `design/research/benefits-readme/pressure-points-check.md`. Open the skills, references and scripts the inventory cites when you need a fact or an example. Read nothing else under `design/research/`.

Everything the current text does as a text, the new one does too (`frame.md` lists it): installing, the first `/kaizen:update`, keeping up to date, the companions with their licences and caveats, first steps, the skills, the hook after `git commit`, working alongside OpenSpec and Matt Pocock's skills, the ready link, the lessons for the person and the texts to paste for the agent, contributing, the cost of testing a plugin, licence, and the credits to the skills and people it borrows from. Facts, commands and links come from the current text and the files it points to, not from memory. Only built items read as available. The block of standing instructions (the fenced block that starts "Kaizen standing instructions, version") is copied character for character from `plugins/kaizen/references/standing-instructions.md`, with its first line; a check compares them.

The first screen carries the main pressure points; strike them so that they resonate, sometimes plainly, sometimes by the choice of word or of which property to show. Not every pressure point on the first screen; the rest in the body, where they fit.

The tone:
- Describe what the product does and what each mechanism is for, in the third person: "The machine gets none of the host's credentials, so that a session that is tricked cannot act as its owner." Each benefit is the purpose or effect of a mechanism, shown with its example.
- "You" only in steps the reader follows (installing, first steps).
- Plain claims, each with its basis: speed, security or privacy only with the mechanism or measurement behind it; "ensure", "guarantee", "never", "always" and superlatives only where the code makes them true (Google's developer documentation style guide, "Avoid excessive claims"). Rhetorical questions and calls to action are cut too.
- Mostly gains: what the reader gains. Fear only for a big, obvious risk, paired with how the product avoids it.
- Show, don't tell: real commands and examples taken from the current text, the docs or the code; output only from a source, or as a sketch marked as such.
- Only what is built reads as available; what is specified is named as coming, and a proposal stays out.
- A pressure point is struck by what comes first, by the choice of word, by the example, and sometimes plainly; never all of them on one line.

The person on tone, in their words: "the language should be more matter-of-fact, and not directed at the reader but more describing [the project] ... strike all the 'pressure points', but not 'in your face' but in a way that it feels like the reader's own thought"; "show don't tell where possible: include content in the README that allows/shows users to actually do and see that for themselves (examples etc), not only talk about it".

The repository is public: no details of other projects (name them as the current README does, e.g. "a dev-VM tool").

Write the file named in the message. Final message: word count, headings, which pressure points the first three paragraphs carry.
