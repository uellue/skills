# Tone check of the two drafts

The session's check of `variant-1.md` and `variant-2.md` against the tone's lines (the skill, "The tone"), shown with the drafts. Counts from `grep -ciE` on each file (lines, not words); each hit read in place.

| line of the tone | variant 1 | variant 2 |
|---|---|---|
| Length (current README: 4725 words) | 5863 words (+24 %) | 6833 words (+45 %) |
| Third person, describing what each mechanism is for | Yes in the opening; the first paragraph packs three pressure points (hallway test, its figure, evidence in reports) into five long sentences | Yes; one pressure point per paragraph, each paragraph short |
| "You" only in steps the reader follows | 34 lines: install, first steps, "What you do" and the paste texts (all steps or the person's own checklist); one rhetorical question kept from the current text, line 40 "Not sure where you are?" | 27 lines, same places; the rhetorical question is gone ("With a vague idea ... begin with `/kaizen:playbook`") |
| "ensure", "guarantee", "always" | none | none |
| "never" | 7 lines: inside quoted rules, the hook ("never blocking", from the hook's behaviour), the flow diagram, the standing instructions | 7 lines, the same kinds |
| Superlatives | "best in a new session" (lesson 13, current text) | the same |
| Rhetorical questions, calls to action | line 40 (see above) | none outside the paste texts |
| "we", "our" | 6 lines (current text: "we would not want to work without them", paste texts) | 4 lines; the opening keeps one "I" |
| Show, don't tell | a sketch of a question round with leans, marked as a sketch; figures with date and file | three standing instructions quoted word for word in the opening; a two-part issue sketch marked "not a real issue"; figures with date and file |
| Only what is built reads as available | no specified or proposed item found reading the opening and the skill entries | the same; the "benefits" entry points to the worked example and does not claim this README was checked |
| Pressure point struck, not all on one line | dense: the opening carries eight pressure points in three paragraphs | spread over six short paragraphs; S011 (safety limits on a shared machine) moved from the opening to the field-test section |

Other findings:

- Variant 2 quotes three standing instructions in the opening; the check that keeps the block identical to its source does not cover these copies, so they can go stale.
- Both add a "Credits" section that collects the attributions the skill entries carry; variant 1 keeps them in the entries too (said twice).
- Neither drops a passage of the current text; both grew. Passages that may be true but irrelevant are left to the fact checkers' list (step 8).

## The reworked text (README.md after the rework)

- Length 6084 words (+29 %; target was +20 %); the rework lists four cuts for the person to decide (its final message, in `field-test.md`).
- Opening: one identifying paragraph and four short ones in the agreed groups; no quoted instructions; the safety limits and the eval figure are back.
- "You": 28 lines, all in install, first steps, the lessons and the paste texts. Questions: only inside the marked sketch and the paste texts. "never": 6 lines, all inside quoted rules, the hook ("never blocking") or the flow diagram. No "ensure", "guarantee", "always".
- One claim without a cited basis in the opening: "An agent writes more code than the person leading it will read". It is the manager's stated want in `design/stakeholders.md` ("to judge behaviour instead of reading generated text"), not a measurement; it reads as a description of the situation, not as a figure. Left for the fact checkers.
