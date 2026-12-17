# Field test of the `benefits` skill on this repository's README

**For the principal (not reviewed by a person).** The skill's full argumentation ran on `README.md` of `uellue/skills` on 2026-12-17, in the agent machine `werkstatt-dev`, without the principal, as they asked ("please see how far you can go without me"). Every step the skill gives to the person was taken by a stand-in: a fresh sub-agent that saw what the person would see and nothing of how it was made, marked `[stand-in]` in its file. The new `README.md` is on the branch `readme-benefits`, not pushed.

Look at first:

- **1** Grade the two drafts yourself, blind: `variant-1.md` and `variant-2.md` in this folder, with `tone-check.md`. Do not open `variant-key.txt`, `grades-standin-1.md` or `grades-standin-2.md` before you have graded.
- **2** Confirm or correct the stand-in decisions: the pressure points (`pressure-points-check.md`), the drops (`drops-standin.md`), and the frame and stakeholder list (`frame.md`, decided by the session; the first visitor is assumed).
- **3** Three questions the stand-ins left open for you: whether the debrief belongs in the opening (it is there now, as the last of four paragraphs); whether "tokens are much cheaper than human time" goes in as your own stated view (it is out: nothing in the repository measures it); how modest the first line should be (now: "This is where I keep and share how I work with AI coding agents").
- **4** The new README, then its history in this folder (below).

Estimated cost: about $28.50 at list price for the 21 sub-agents (from their token counts) and about $5 for the session itself (a guess; not measured), about $34 in all against a ceiling of $100. Wall-clock about 70 minutes; the sub-agents ran 60 minutes, partly in parallel.

## Steps

Times are the sub-agents' durations; costs are estimates from each sub-agent's token counts at list price (Opus 5.5: $4 in, $20 out; Fable 5.2: $8 in, $40 out; cache reads $0.20; cache writes taken as 1.25 times input, an assumption), computed from the transcripts by a script in the session's scratch folder.

| step | what | who | minutes | est. cost | output |
|---|---|---|---|---|---|
| 1 Frame | text, readers, what the old text does, ceiling | session (no stand-in) | – | – | `frame.md` |
| 2 Inventory | 203 rows: 173 built, 6 specified, 17 proposal, 7 "record" | sub-agent, Opus | 4.3 | $2.52 | `brief-inventory.md`, `inventory.md` |
| 3 Stakeholders | the record's seven plus the first visitor (assumed) | session | – | – | `frame.md` |
| 4 Statements | 147 (writer A) + 146 (writer B), merged to 293, shuffled (seed 20261217) | A Fable, B Opus | 6.3, 3.8 | $2.91, $1.19 | `brief-writer.md`, `statements-a.md`, `statements-b.md`, `statements-merged.md`, `writer-key.json` |
| 5 Ratings | two blind raters; 9 statements at 9 and 9 | rater 1 Opus, rater 2 Fable | 2.3, 2.7 | $0.91, $1.66 | `brief-rater.md`, `ratings-1.md`, `ratings-2.md`, `ratings-combined.md`, `pressure-points.md` |
| 6 Second round | profit: 24 statements + 8 anchors, two blind raters | writers Fable, Opus; raters Opus, Fable | 0.8, 0.7; 0.6, 0.8 | $0.79, $0.40; $0.37, $0.68 | `brief-profit.md`, `statements-profit-a.md`, `-b.md`, `statements-round2.md`, `round2-key.json`, `brief-rater2.md`, `ratings2-1.md`, `ratings2-2.md`, `ratings2-combined.md` |
| 5/6 Check | the person sees the pressure points | stand-in, Opus | 0.6 | $0.34 | `brief-standin-pressure.md`, `pressure-points-check.md` |
| 7 Drafts | variant 1 (5863 words), variant 2 (6833) | drafters Opus, Fable | 2.4, 3.3 | $0.99, $1.97 | `brief-drafter.md`, `variant-1.md`, `variant-2.md`, `variant-key.txt`, `tone-check.md` |
| 7 Grading | both 3 for variant 1, 4 for variant 2; both chose variant 2 | two stand-ins, Opus and Fable | 0.8, 1.3 | $0.45, $1.05 | `brief-standin-grade.md`, `grades-standin-1.md`, `grades-standin-2.md` |
| 7 Rework | variant 2 with the stand-ins' remarks, 6084 words | Fable | 10.2 | $5.07 | `brief-rework.md`, `README.md` at 081310e |
| 8 Fact checks | 11 and 12 findings, none in a command, path or link | checkers Opus, Fable | 4.3, 5.0 | $2.10, $3.47 | `brief-factcheck.md`, `factcheck-1.md`, `factcheck-2.md`, `factcheck-decisions.md` |
| 8 Drops | 11 candidates; 7 shortened or dropped, 4 kept | stand-in, Opus | 1.2 | $0.50 | `drop-candidates.md`, `brief-standin-drops.md`, `drops-standin.md` |
| 8 Final | fact-check and drop decisions applied | Fable | 1.5 | $1.09 | `brief-final.md`, `README.md` |

What the person would have been asked, and what the stand-in answered:

- **Pressure points** (step 5): the stand-in accepted the nine, asked to group them into three or four lines of the opening (behaviour judged, not text; the person keeps the decisions; text read in a minute), and missed the debrief in the opening; it sent most disputed statements to the body and two out (S055, S139); it accepted profit as an angle, not a claim.
- **Grades** (step 7): two stand-ins on different models, so that a grader's preference for its own model's prose would show. Both gave 3 and 4 and chose variant 2 (the Fable draft); the Opus grader chose the Fable draft, so no self-preference showed here. Their common remarks: shorter (at most +20 %), say each point once, no quoted instructions in the opening, the safety limits and the eval figure back in the opening.
- **Drops** (step 8): see `drops-standin.md`; D8 (the OpenSpec archive rationale) stays, since the stand-in would drop it only if its reason moved to `plugins/kaizen/references/companions.md`, a change outside this run.

## Where the skill was unclear or wrong

The decision taken, then what the skill could say.

- **No total cap on statements.** The skill caps statements at 3 per inventory item; with 203 items, two writers could produce over 1200. Capped at 150 per writer (293 in all). The skill could give a total (the worked example had 358) or tell the inventory to stay at the size the brief template suggests.
- **The briefs do not keep sub-agents out of the research folder.** Keys and the other writer's or rater's file sit in the same folder, next to the worked example with its keys. Every brief here added "read nothing else under `design/research/`", and the keys stayed in the scratch folder until the step they hide was done. The brief templates could say so.
- **A state for records of use.** The inventory found measured results (12 defects in 14 minutes, the eval comparison) and gave them a fourth state, "record"; the skill knows only built, specified, proposal, and "leave out items not built" would have dropped the strongest evidence. Treated as built.
- **Ties at the cut-off.** Nine statements scored 9 and 9; seven tied at 9 and 6. "The top 10 to 12" does not say how to break a tie. The nine lead the opening, the seven went to the body.
- **The second round's anchors drift, and the comparison is left open.** The anchors, 9 and 9 in the first round, scored 6 and 4, 2 and 2, 6 and 9 in the second; the skill says "ranked as in step 5", but absolute scores across rounds are not comparable. Compared against the anchors instead: the best profit statements (lower score 6) stood level with the first round's top. Also, an anchor names its own desire in its sentence ("achieves safety"), so the raters could tell anchors from the round's statements; only the desire column could be hidden.
- **The second round was started before the first round's scores were in** (both writers had used profit once; the principal had named it), to save time; it would have been dropped had profit scored high.
- **Length.** The drafter brief says everything the old text does stays, and nothing about length or what to drop; the drop list comes only at step 8. Both drafts grew (+24 %, +45 %), and the rework still stood at +29 %. The principal's rule "true but irrelevant passages dropped" needs a target in the drafter brief.
- **The README is under test.** `./check.sh` tests the README (the `## Plugins` heading, an 800-character skim limit on the first-steps block, the standing-instructions block). The rework found this by running the check; the drafter and rework briefs could name the project's checks on the text.
- **Who decides the frame without the person.** The skill's step 1 and 3 end with "the person confirmed"; the brief for this run named stand-ins only for the pressure points, the grades and the drops, so the session decided the frame and the stakeholder list and marked them for confirmation.
- **The fact checkers' scope.** "Read nothing under the research folder except the README's links" kept one checker from a link it was meant to check (the worked example); harmless here.
- **What went well.** Two raters on different models agreed on the top nine without exception; two stand-in graders on different models gave the same grades; the two fact checkers found the same three most serious problems (a rule credited to the wrong place, a wrong cost figure, a new claim the block contradicts), none of which the tone check or the graders had seen.

## The final README's history

`git log --oneline -- README.md design/research/benefits-readme/` on the branch: the rework (081310e), then the final text with the fact-check and drop decisions applied (the commit that adds this record). The final text has 5715 words (+21 % on the 4725 of main; the rework stood at 6084, the drafts at 5863 and 6833). Not applied: F15 (the block is a verbatim copy; "Fable" stays unexplained there), D8 (kept; moving its reason to `companions.md` is for the principal to decide). The fact-check findings and what became of each: `factcheck-decisions.md`. Not checked by anyone: external pages (OpenSpec's wording and telemetry switch, GitHub's pages, the `/plugin` menu path), the Toyota etymology, the record behind the 2026-11-03 hallway test (in another project).
