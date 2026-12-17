# Blind grades of the two README drafts, by a stand-in

A stand-in for the principal, who is away, graded `variant-1.md` and `variant-2.md` without knowing who wrote them. Not reviewed by a person: every grade and remark below is marked `[stand-in]` and waits for the principal's own grading. Guide: the principal's words on tone (matter-of-fact, describing the project rather than addressing the reader, pressure points struck "not in your face", show don't tell, mostly gains, and the README covering everything a README normally does), `pressure-points.md`, `pressure-points-check.md`, `tone-check.md` and the current `README.md`.

## Variant 1

**Grade: 3 of 5** [stand-in]. Every pressure point is there and nothing is overclaimed, but the opening reads as a packed list of rules, and below it the text is mostly the current README.

Does well [stand-in]:
- It describes the plugin and what it is for, without addressing the reader: "Its central habit is to judge what an agent built by its behaviour, not by the text it generated."
- It shows the habit of leans with a small example, marked honestly as such: "A sketch of the form, not recorded output: ... Lean: only next to it."
- It stays close to the current text in length (+24 %), and its figures carry their date and source: "On a dev-VM tool this gave 12 verified defects in 14 minutes, for about 46 k sub-agent output tokens (2026-11-03, `design/requirements.md`)."

Does badly [stand-in]:
- The opening crams eight pressure points into three paragraphs of long sentences; that is the "in your face" effect the principal objected to, through density instead of tone: "On a shared test machine, the field test writes down what the tool may touch, how a run stops and what must not happen before any runbook exists, and the agent only reads there until the developer allows commands, one at a time."
- Some lines are awkward or say less than they mean: "What agents write for others is short to read."
- The skill entries stay as the current single-paragraph run-ons, so the gains (protected originals, private evidence, the decision record) remain buried in the body, and attributions are said twice (in the entries and in Credits); the rhetorical question stays too: "Not sure where you are? Start with `/kaizen:playbook`."

## Variant 2

**Grade: 4 of 5** [stand-in]. Smoother to read, one point per paragraph, and the body is reorganised so each mechanism says what it protects or saves. Needs cutting and a few fixes, not a rewrite.

Does well [stand-in]:
- The opening is personal and modest, and the central reason comes as the reader's own thought rather than a claim: "An agent writes more code than the person leading it will read, so the plugin judges a tool by what it does."
- Mechanisms are tied to what they spare the person, which is the profit angle as agreed (what the person no longer does by hand): "so the person reads a list of findings instead of trying the tool by hand"; and "This is what lets a tool be tried on real data, such as last week's measurements, without putting them at risk of an untested tool's writes."
- Show, don't tell, with honest limits: the two-part issue sketch ("A sketch of the form (not a real issue)"), the cost of a first hallway test ("A behaviour test of a small tool takes about 45 k output tokens"), and the eval results including the weak point: "at one acceptance run the field test's runbook format passed 1 of 3".

Does badly [stand-in]:
- Too long: +45 % over the current README, with things said twice (case or rule, double review, the leans habit appear in "The standing instructions" and again in the block): "Besides the three lines quoted at the top, this is what some of them are for:"
- Quoting three standing instructions in the opening puts the agent's imperative voice in front of a first reader, and the copies are outside the check that keeps the block identical to its source: "Three of the nineteen standing instructions, as the agent reads them:"
- Some sentences are clumsy or slightly salesy: "Nine skills need one entry"; "which is the view no reading of generated code gives".

## Choice

**Variant 2 is to be reworked.** [stand-in] Its structure and language are the better base; variant 1's compactness is the thing to borrow.

## Remarks for the rework

- **1** Cut toward the current length: aim for at most about +20 % over the current README. Say each point once; in "The standing instructions" keep only lines the reader does not meet elsewhere. [stand-in]
- **2** Replace the three quoted standing instructions in the opening with one sentence each in the README's own describing voice ("A question gets a verdict and the strongest argument against before anything happens"), and point to the block below; no quoted copies that can go stale. [stand-in]
- **3** Keep the opening to three or four short paragraphs in the groups agreed: behaviour judged, not text; the person keeps the decisions; text people read in a minute; and the debrief that improves the process. Not more pressure points up there. [stand-in]
- **4** Keep the gain sentences ("reads a list of findings instead of trying the tool by hand", "without putting them at risk"): that is the profit story told matter-of-fact. Leave "tokens are much cheaper than human time" out unless the principal states it as their own view. [stand-in]
- **5** Fix the clumsy lines: "Nine skills need one entry", "the view no reading of generated code gives", "What leaves the project is written for a reader with a minute". Plain, describing, no flourish. [stand-in]
- **6** Keep the shows: the two-part sketch, the hallway-test cost, the eval figures with the weak point. Borrow variant 1's leans sketch (two numbered questions with a lean) for the leans line. [stand-in]
- **7** Credits once, in the Credits section; the skill sections need not repeat them. [stand-in]
- **8** Check every link and figure against the repository before grading again, in particular the worked example link (`design/research/benefits-werkstatt-readme/`), "nineteen" standing instructions, and the cost range "$0.16 and $0.49". [stand-in]
- **9** Keep the double review in the body worded as the instruction is, "where possible" included, as agreed in `pressure-points-check.md`. [stand-in]
- **10** No "you" outside steps the reader follows; keep "the person" consistent, and keep the voice modest and personal in the first line only. [stand-in]
