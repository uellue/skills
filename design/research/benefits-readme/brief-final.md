Apply the fact-check decisions and the drop decisions to the repository's `README.md` (`/home/dev/skills/.worktrees/readme-benefits/README.md`, edit in place). Read only otherwise; check nothing out, change no other file, commit nothing, post nothing.

Apply:
- every row marked "Apply" in `/home/dev/skills/.worktrees/readme-benefits/design/research/benefits-readme/factcheck-decisions.md`, with the source it names (open it; the checkers' full findings with corrected wordings are in `factcheck-1.md` and `factcheck-2.md` in the same folder);
- the decisions in `drops-standin.md` in the same folder, with one exception: D8 (the OpenSpec archive rationale) stays as it is, since moving it to another file is outside this step.

Change nothing else: the text was chosen and reworked already; keep its pressure points, examples, order and voice. The tone, for every sentence you touch: describe what the plugin does and what each mechanism is for, in the third person; "you" only in steps the reader follows; plain claims with their basis, no "ensure", "guarantee", "always", superlatives, rhetorical questions or calls to action; only what is built reads as available; sketches stay marked. The fenced standing-instructions block stays character for character as it is.

Then run `./check.sh --fast` in the worktree (the README is under test: the `## Plugins` heading, the first-steps skim limit, the block's match) and `python3 -I tools/check_private_data.py --files README.md`; fix what they report in the README.

Final message: word count, each applied row (F1 ... and D1 ...) in a few words, anything you could not apply and why, and the last line of `./check.sh --fast`.
