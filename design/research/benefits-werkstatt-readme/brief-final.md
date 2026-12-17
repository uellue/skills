Turn a README draft into Werkstatt's README. The principal graded two drafts blind and chose this one. Keep the points it strikes and its examples; the principal finds them very good. Change its tone, as the principal says:

> "Right now it reads like an obvious marketing text, and also feels pushy. The points it strikes are very good, also the examples. However, the language should be more matter-of-fact, and not directed at the reader but more describing Werkstatt, like "werkstatt does this and this to achieve <benefit>" as a crude example, or "The host's credentials are protected by mechanism <feature> to prevent <bad thing>. You see, we still strike all the "pressure points", but not "in your face" but in a way that it feels like the reader's own thought to realize that they should be using devvm and werkstatt."

So: describe what Werkstatt does and what each mechanism is for, in the third person; state each benefit as the purpose or effect of a mechanism, with the example that shows it. No "you" addressed to the reader except in instructions (installation, first steps), no promises, superlatives, rhetorical questions or calls to action. Every pressure point stays, but the reader draws the conclusion.

Draft: `/tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/readme/variant-2.md`.
The other draft, only as a checklist: `.../scratchpad/readme/variant-1.md` (same directory). Take from it a fact, section or example the chosen draft lacks and the current README covers; not its wording.

The rules are those of the original brief, `.../scratchpad/readme/brief-readme.md` (same directory): read it first, and the files it names in the worktree `/home/dev/werkstatt/.worktrees/readme-benefits`. Pressure points: `.../scratchpad/readme/pressure-points.md`.

Do:
- Check every command, option, path and link against the current `README.md` and the files it points to; fix what differs.
- Check that nothing only specified or proposed reads as available.
- Keep the `werkstatt-read` example as a clearly marked sketch; it is replaced by real output later.
- Mark the contact line `<!-- check -->` if no source gives it.
- Reread it as each of the four readers in `design/stakeholders.md`, above all the first visitor on GitHub who decides within a minute: the first screen must carry the main benefits.

Write the result to `/home/dev/werkstatt/.worktrees/readme-benefits/README.md` (replacing the current one). Change no other file, commit nothing, do not check out anything in `/home/dev/werkstatt` or `/home/dev/devvm`.

Final message, under 10 lines: word count, headings, what you took from the other draft, what you corrected against the sources, and anything you could not check.
