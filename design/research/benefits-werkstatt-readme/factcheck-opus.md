Fact check of e8bd1cb by Opus (blind). Findings, condensed from its report:
1 major: Install sets up stable = v0.0.2 = 76fc533, which lacks werkstatt-upgrade, werkstatt-board, werkstatt-read --board, the Disponent, werkstatt tokens, create --backend/--gpu/--image (main is 34 commits past). README also says first release v0.0.1; v0.0.2 exists. Fix: release first, or mark as "on main, not in v0.0.2".
2 board commands run only in the Disponent's container (project token in ~/.config/werkstatt/project-token, werkstatt-read:16-17, werkstatt-board:27-29); README gives no place; also omits board add/fields, disponent stop.
3 "Each statement above can be checked on a machine made with werkstatt create": three checks run elsewhere (workstation, Disponent); two match no statement; "shares nothing" has no check.
4 "shares nothing with the workstation": network not separated (docs/security.md:66), container shares kernel/GPU. -> "gets nothing of the workstation's" + Limits line on the network.
5 create does not make the token; the principal makes it at a printed link and pastes it (bin/werkstatt:1758-1790).
6 "a change reaches the project only as a PR": only for an upstream of another owner (security.md:110,131).
7 "Questions to the principal are thereby limited to the listed acts": unsourced, contradicted (foreign commits, DOUBTFUL, dependencies, ceilings).
8 acts list shorter than placed text: missing noise to third parties, stranger's PR, editing others' texts.
9 "Four questions ask [y/N]": six in code (bin/werkstatt:1450,818,1814,1653,3253,2751-2755); help says five; old README wrong too.
10 "tokens made at links with form filled in": Claude token via claude setup-token; "All repositories" cannot be pre-filled.
11 "only the principal's lines direct it" -> "may direct it" (safeguard).
12 minor: bot-token path under $XDG_CONFIG_HOME when set (bin/werkstatt:221-225).
13 contact line unconfirmed; principal to confirm issues open on uellue/werkstatt.
Checked correct: create never prints the token (bin/werkstatt:292-311, 2019-2032; tests 2031-2055); gh login and .gitconfig unchanged by init (419-423, 503-522; tests 426-438); links/anchors; LICENSE; nothing true lost.
Drop candidates: werkstatt-loaded line; token-ends detail; refs/remotes/origin/stable --no-tags; --enrol-commit after upgrade; pre-werkstatt-upgrade machines; check.sh details (cache, fixers, 10-minute timeout); label `idea`.
