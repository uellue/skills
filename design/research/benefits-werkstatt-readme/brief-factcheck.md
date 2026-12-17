Fact-check Werkstatt's new README. Another reviewer does the same independently. Read only: change no file, commit nothing, and do not check out anything in `/home/dev/werkstatt`, `/home/dev/devvm` or the worktree below; use `git show` and reading tools.

The README: `/home/dev/werkstatt/.worktrees/readme-benefits/README.md` (commit e8bd1cb on branch `readme-benefits`). The README it replaces: `git -C /home/dev/werkstatt/.worktrees/readme-benefits show e8bd1cb~1:README.md`.

Check every statement of fact against the code and documents of that worktree (`bin/`, `enrolment/`, `docs/`, `openspec/`, `GLOSSARY.md`, `design/research/benefits-inventory.md`, `LICENSE`) and, for devvm, `/home/dev/devvm` (read only):
- every command, option, file path, output sketch and link (relative links and anchors resolve);
- every claim of what a mechanism does or prevents: trace it to the code or a spec, not only to another text;
- nothing only specified or proposed reads as built; nothing in the Limits is missing that the old README listed;
- everything the old README told a user (steps, options, configuration, updating) is still there or deliberately dropped.

Known open points, check these too: that `werkstatt create` never prints the machine's token; whether `gh api user --jq .login` before and after `werkstatt init` shows what the README says; where `werkstatt-board` is run; the contact line marked `<!-- check -->`.

Do not judge tone or style; the principal approved it.

Added after launch, from the principal: "Nothing lost" applies only to what is still true; an old statement the code no longer backs is correctly absent. At the end, a separate short list: statements that are true but look irrelevant to the readers and could be dropped, each quoted with one line on why; suggestions, not findings.

Final message: a list of findings, each with the README line (quote it), what is wrong, the source that shows it (file:line), and a corrected wording; then what you checked and found correct, in a few lines; then what you could not check.
