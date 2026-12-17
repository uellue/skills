# Prior art for the planned skill (uellue-bot/skills#47)

Researched 2026-12-17 with web search, web fetch and `gh api` (read only). Not reviewed by a person. Anything a search summary said that I did not open myself is marked "(snippet only)".

## For people

- **No existing skill does the whole procedure.** The closest one is `readme-benefit-writer` (mohitagw15856/pm-claude-skills, MIT). It frames each feature as a benefit to one named user and forbids unsupported claims. It has no stakeholder × desire matrix, no rating, no blind writers or raters, and no check against the code.
- **Methods to build on and name:**
  - the Value Proposition Canvas (jobs, pains, gains ↔ products, pain relievers, gain creators), which maps directly onto "desires and fears";
  - features–advantages–benefits (FAB) for the statement form;
  - message testing (claims testing), the field's name for rating statements on relevance and believability.
  - Optional: the message house / messaging matrix for laying out the pressure points.
- **Not found anywhere else:**
  - two blind writers and two blind raters;
  - a "true?" rating beside "compelling" and "relevant";
  - an inventory with a state and a source for each feature;
  - a fact check against the code;
  - the aim of persuading through a matter-of-fact description of mechanisms.
- No method named "Rapid Evaluation" turned up.

## For agents

### 1. Agent skills and prompts

Licences, stars and last push come from `gh api repos/<r> --jq '[.license.spdx_id,.stargazers_count,.pushed_at]'` on 2026-12-17.

| Skill | Source | What it does | Systematic? | Fact check? | Licence |
|---|---|---|---|---|---|
| `readme-benefit-writer` | https://github.com/mohitagw15856/pm-claude-skills/blob/main/plugins/pm-oss-launch/skills/readme-benefit-writer/SKILL.md (read in full) | Rewrites a README so each feature becomes a benefit for "the one kind of person most likely to install it". Bullets follow the pattern "**[Benefit].** [Feature that delivers it.]". It adds a Why section (the current workaround and what it costs) and a change log (Before / After / Why). | One user, features → benefits. No stakeholder × desire grid. | Partly: "No claim of speed, security or privacy appears without a stated basis" and "Inventing numbers" is listed as an anti-pattern. It does not check claims against the code. | MIT |
| `copywriting` (Corey Haines) | https://github.com/coreyhaines31/marketingskills, `skills/copywriting/SKILL.md` (read) | Marketing page copy. It decomposes the page into units, drafts 2–3 candidates per unit and picks one. Each line passes a three-question gate: can the reader picture it, is it falsifiable, could a competitor use it unchanged ("swap test"). It also bans common AI phrasings. | Features → benefits ("Features: What it does. Benefits: What that means for the customer."). Asks about objections and pains. No persona template or matrix. | Against the source material only: "Write only claims the source material supports." | MIT, about 67k stars |
| `value-prop-statements`, `value-proposition`, `user-personas`, `job-stories`, `positioning-ideas` (Paweł Huryn) | https://github.com/phuryn/pm-skills, `pm-marketing-growth/skills/value-prop-statements/SKILL.md` (read) | Writes one value statement per segment ("For Social Media Marketers: …"). Its tone is promotional ("stunning", "effortlessly"). | Segment × benefit, with no rating. | No. | MIT |
| `value-proposition-canvas` | https://github.com/borghei/Claude-Skills (snippet only) | A Strategyzer canvas with a fit checklist. | Jobs, pains and gains. | Not known. | NOASSERTION |
| `value-proposition-canvas` | https://github.com/guia-matthieu/clawfu-skills (snippet only) | Osterwalder's canvas. | Yes, as a canvas. | Not known. | MIT |
| `crafting-effective-readmes` | https://github.com/softaworks/agent-toolkit (snippet only) | Tailors a README to its audience and project type. A listing says it is not meant for marketing copy. | Audience type only. | Not known. | MIT |
| `github-readme` | https://github.com/thatrebeccarae/claude-marketing (snippet only) | A "professional product voice" with "no marketing fluff". | No. | Not known. | MIT |
| `doc-coauthoring` (Anthropic) | https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md (grepped) | Its "Reader Testing" stage gives the document to a fresh sub-agent "with no context" to catch blind spots. This is the nearest precedent for the blind steps, applied to comprehension rather than persuasion. | No. | No. | No SPDX id at the repository level; per-skill licence not checked. |

No Cursor or Copilot rule set that does this turned up. I searched only briefly there.

### 2. Methods

- **Value Proposition Canvas.** Alexander Osterwalder, Strategyzer. It started as the "Customer Value Map v.0.8" (https://www.strategyzer.com/library/the-customer-value-map-v-0-8-now-called-value-proposition-canvas, 10 January 2012). The book is *Value Proposition Design* by Osterwalder, Pigneur, Bernarda and Smith; https://strategyzer.com/value-proposition (snippet only).
  - The customer profile holds jobs, pains and gains. The value map holds products & services, pain relievers and gain creators. "Fit" means the value map meets the profile.
  - Mapping onto the procedure:
    - the inventory is "products & services";
    - "desires" are gains and "fears" are pains;
    - "achieves <desire> through <feature>" is a gain creator or pain reliever;
    - picking the top statements matches Strategyzer's advice to focus on a few relievers and creators (snippet only).
  - This is the closest established vocabulary to the procedure.
- **Jobs to be Done.** Christensen, Hall, Dillon and Duncan, "Know Your Customers' 'Jobs to Be Done'", HBR, September 2016, https://hbr.org/2016/09/know-your-customers-jobs-to-be-done. I could not read the definition of a job behind the paywall. A rival school is Tony Ulwick's Outcome-Driven Innovation (Strategyn). The two schools dispute who originated JTBD (snippet only).
  - Mapping: the "in <scenario>" slot is the job's circumstance.
  - JTBD is a candidate source for the desire list. Its functional, social and emotional dimensions are unverified here.
- **Features–advantages–benefits (FAB).** A sales-training technique with no verifiable originator: no search result named one. Definition: https://www.monash.edu/business/marketing/marketing-dictionary/f/features-and-benefits-selling (snippet only).
  - Mapping: "through <feature> … because <argument>" is feature → advantage → benefit.
  - Name it, but do not attribute it to anyone.
- **Message house.** The origin is unknown. Umbrex dates it "since at least the 1990s" from PR practice (https://umbrex.com/?p=241777, snippet only).
  - Structure: an umbrella message as the roof, 3–4 pillars, and proof points as the foundation.
  - Mapping: the pressure points are the pillars, and the inventory entries with their sources are the proof points.
- **Messaging matrix.** Persona × message, with proof point and objection columns. Templates: https://www.columnfivemedia.com/wp-content/uploads/2022/10/Persona-Messaging-Template.pdf (snippet only). Pragmatic Institute, "Buyer Personas and The Message Matrix" (https://www.pragmaticinstitute.com/resources/articles/product/buyer-personas-and-the-message-matrix/, read) calls it "a pretty simplistic tool" for a message "to a particular person in a specific role". No originator found.
  - Mapping: the stakeholder × desire grid.
- **Personas.** Alan Cooper, *The Inmates Are Running the Asylum* (1999; some sources say 1998), as part of Goal-Directed Design. https://en.wikipedia.org/wiki/Alan_Cooper_(software_designer) (snippet only).
  - Mapping: the stakeholders.
- **"Show, don't tell".** Often attributed to Chekhov. Quote Investigator says the famous line is a later summary of his 1886 letter, not his words: https://quoteinvestigator.com/2013/07/30/moon-glint/ (snippet only). Use it as a principle, without a quote.
  - Mapping: describe the mechanism and let the reader infer the benefit.
- **README openings.**
  - Make a README (Danny Guo), https://www.makeareadme.com/: "Let people know what your project can do specifically."
  - Standard Readme (Richard Litt), https://github.com/RichardLitt/standard-readme/blob/main/spec.md: an optional Background section for "motivation" (snippet, mirror; check upstream).
  - Neither covers benefits for stakeholders.
- **Rating statements.** "Message testing" and "claims testing" are the field's names. The usual design is monadic: each respondent rates one message on appeal, clarity, believability and relevance. MaxDiff counters "everything is very important" ratings. Sources:
  - https://www.surveymonkey.com/learn/marketing/message-testing/ (vendor, snippet only);
  - https://www.quirks.com/articles/testing-what-works-maxdiff-and-dynamic-message-bundling (snippet only);
  - academic: Kim and Cappella (2019), *Journal of Communication Management*, https://doi.org/10.1108/JCOM-12-2018-0132 (snippet only).

  The rater step maps closely: compelling ≈ appeal, relevant ≈ relevance, true ≈ believability. The procedure checks truth against the code, not belief. No "Rapid Evaluation" method was found.

### 3. Tone

- **Google developer documentation style guide, "Avoid excessive claims"**, https://developers.google.com/style/excessive-claims (read):
  - "In documentation, don't make excessive claims."
  - "avoid superlatives like *best*, *simplest*, *fastest*, *never*, and *always*"
  - "be careful about words like *ensure* and *guarantee*"
  - It also asks for a source for performance figures and no security absolutes. This is the best single citation for the tone rule.
- **Microsoft Writing Style Guide**, https://learn.microsoft.com/en-us/style-guide/word-choice/use-simple-words-concise-sentences (read): "Make every word count", and leave out adverbs such as "quickly, easily, effectively". I found no dedicated page on promotional language.
- **Diátaxis "Explanation"**, https://diataxis.fr/explanation/ (read): "Provide background and context"; a "why" question as a prompt; "Explanation can and must consider alternatives." This fits the "what each mechanism is for" tone. Note the tension: Diátaxis explanation is for reflection, not persuasion.

### 4. Not verified

- The originator of FAB.
- The originator of the message house.
- The JTBD definition text (paywall).
- The full content of the snippet-only skills.
- The per-skill licences in anthropics/skills.
