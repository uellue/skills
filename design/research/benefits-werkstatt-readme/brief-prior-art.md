Research prior art for a planned Claude Code skill. Read only; change no repository. Write your findings to `/tmp/claude-20335/-opt-werkstatt-claude-home/bcc1711c-7d22-4638-8884-a5866c7b05ed/scratchpad/readme/prior-art.md`.

The planned skill (uellue-bot/skills#47), its key feature in the principal's words: "systematically match a product against stakeholder desires and fears, derive arguments from that, and then assemble a text that strikes these 'pressure points' while still reading naturally and factual (and actually remaining factual)". The procedure used so far:
- an inventory of what the product offers, each with its state and source;
- statements "<stakeholder> achieves <desire> through <feature> in <scenario> because <argument>", written by two blind writers from a fixed list of desires;
- ratings by two blind raters for how compelling and relevant each is, and whether it is true;
- the top statements become the pressure points;
- two drafts graded blind;
- a matter-of-fact tone that describes what the product does and what each mechanism is for, not "you" and not salesy;
- two blind fact checks against the code.

Find, with web search and fetch, what exists. Prefer primary sources: the skill's or tool's own repository or page, the method's original author.
- **Agent skills and prompts:** Claude Code skills or plugins (Anthropic's skills repository, community marketplaces, awesome-lists), Cursor or Copilot rules, and prompt libraries that do benefit-driven or persona-driven writing of READMEs, pull request descriptions, pitches or landing pages. Say for each whether it is systematic (stakeholders × desires or features), whether it checks facts, and its licence.
- **Established methods the skill should name or reuse instead of inventing:**
  - features-advantages-benefits (FAB);
  - Jobs to be Done;
  - the value proposition canvas (customer jobs, pains, gains);
  - message house or messaging matrix;
  - persona-based messaging;
  - "show don't tell";
  - technical writing guides on README openings;
  - Rapid Evaluation or other rating of message statements, if a known name exists.

  For each: who defined it, the source, and how it maps onto the procedure above.
- **Tone:** guidance for matter-of-fact, non-promotional technical writing that still conveys benefits, for example Google's or Microsoft's style guides on promotional language, and the Diátaxis "explanation" type.

Rules: never invent a reference, URL, author or quote; give the URL for every claim; mark what you could not verify. Do not post anywhere.

Final message, under 15 lines: whether a skill doing this already exists (name, URL, how close), the two or three methods the skill should build on, and what the procedure above has that you found nowhere else. Also the minutes used if you know them.
