# Fact-check findings and what became of them

Two blind checkers (`factcheck-1.md`, 11 findings; `factcheck-2.md`, 12 findings) on `README.md` at 081310e. The session checked each finding against the cited source before deciding (the skill, step 8). Line numbers as at 081310e. "Apply" means the final rework (`brief-final.md`) carries the corrected wording.

| # | finding (checker) | checked against | decision |
|---|---|---|---|
| F1 | Leans presented as a standing instruction, "Numbers and leans" (120 to 125) (1, 2) | `standing-instructions.md:6` numbers only, `:19` leans only at hand-over; leans with each question in `requirements/SKILL.md:27`, `hallway-test/SKILL.md:28` | Apply: numbering is the instruction; leans with each question come from the skills' interview rounds |
| F2 | Cost of the hallway test "about 45 k ... about 15 k" (51) contradicts line 5 and the skill (1, 2) | `hallway-test/SKILL.md:40`: 14 minutes (46 k) for a small CLI, 2 to 3 minutes (10 k to 15 k) for a short README; cost given in minutes first | Apply, minutes first |
| F3 | "Neither needs the plugin installed, so the block also serves agents that do not load plugins" (201), new in this text (1, 2) | the block names `/kaizen:update`, `/kaizen:benefits`, `/kaizen:debrief` | Apply: drop the claim |
| F4 | The ready link reads as something the plugin's skills do (156, 163) (1) | no skill or reference names `pr_link.py`; only the script and `GLOSSARY.md` | Apply: the script is there for an agent to run; no skill runs it. The old text had the same wording; the section is shortened anyway (drops, D1) |
| F5 | The playbook's block is conditional on an unknown answer (1, 2) | `playbook/SKILL.md:25` "An unknown answer blocks the step ..." | Apply |
| F6 | "its writes reach only the copy" overstates (85) (1) | `hallway-test/SKILL.md` item 3: copies in scratch, originals read-only, checksum compared | Apply: the originals stay unchanged, and the checksum shows it |
| F7 | Every skill ends with a ledger line; `benefits` only after a full argumentation or when something did not fit (1, 2) | `benefits/SKILL.md:79` | Apply |
| F8 | Debrief proposals read as taking effect by themselves (11) (1) | `debrief/SKILL.md:91`: nothing is written until the person approves a proposal | Apply: "its proposals, once the person approves them, change ..." |
| F9 | The debrief does not always ask before reading (1) | `debrief/SKILL.md:36`: before reading several sessions it states them and the cost and waits; for one session it states the cost and goes on | Apply in the first-steps line (47) |
| F10 | The field test's first steps (the frame, the setting walked through) dropped though still true (1, 2) | `field-test/SKILL.md`; old README | Apply: put back, one clause |
| F11 | Credits miss `grilling` (Matt Pocock, the interview rounds) and `readme-benefit-writer` (1, 2) | `requirements/SKILL.md:27`; `benefits/SKILL.md`, Prior art | Apply |
| F12 | "checked against the code before the person sees it": the skill says before accepting it (2) | `hallway-test/SKILL.md` | Apply: "before it is accepted" |
| F13 | "with no requirements yet, it sees the README alone" narrower than the skill (2) | `hallway-test/SKILL.md:31`: requirements, user documentation, the command's help, sample data | Apply: the user documentation and the command's help |
| F14 | List of shared documents omits `field-tests/`, `feedback.md`, `research/` (2) | the skills' outputs | Apply if it stays short; else "among others" |
| F15 | "Fable" unexplained in the block; benefits section omits who writes and the rework (2) | block is a verbatim copy, cannot change here | Answered: the block stays verbatim; the benefits section may say "Fable (a Claude model)" once |
| F16 | Opening's 1.00 figure: true as dated; the acceptance of 2026-11-10 had two walk-through cases at 2 of 3 with the plugin (2) | `evals/README.md:208` | Apply in the body: one clause that later acceptance runs were 2 of 3 on two cases; the opening keeps the dated first comparison |
| F17 | `record.sh` needs util-linux `script` (2) | `scripts/record.sh` | Apply as a clause where the field test's recording is named, if it is named |

Not checked by either checker: external pages (OpenSpec's wording and telemetry switch, GitHub's pages, the `/plugin` menu path), the Toyota etymology, the record behind the 2026-11-03 hallway test (in another project).
