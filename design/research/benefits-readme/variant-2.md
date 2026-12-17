# skills

This is where I keep and share how I work with AI coding agents, as a Claude Code plugin marketplace. It holds one plugin, **kaizen** (Toyota's word for improving the processes themselves): nine skills along the life of a piece of work, and a block of standing instructions for the agent. Both are revised from debriefs of real sessions.

An agent writes more code than the person leading it will read, so the plugin judges a tool by what it does. Its hallway test gives the tool to a fresh agent whose brief allows it the requirements and the user documentation and nothing else: no source, no tests, no history. That agent writes down what it expects before its first run and reports bugs, surprises and gaps; each bug claim is checked against the code before the person sees it, so the person reads a list of findings instead of trying the tool by hand. On a dev-VM tool, one such test found 12 verified defects in 14 minutes, for about 46 k sub-agent output tokens (2026-11-03, `design/requirements.md`).

The decisions stay with the person. Three of the nineteen standing instructions, as the agent reads them:

> - A request phrased as a question ("should we ...?", "could X be a good place?", "we can proceed now?") is a question: answer it first with a verdict and the strongest argument against. Act only if the verdict is yes and the step is cheap to undo; otherwise wait for the person.
> - Report evidence: the command run and its output, the screenshot, the diff of a re-recorded expectation. Report "clean" only from the command the commit or CI runs; give the number of skipped tests, and say where the local environment differs from CI's (user, groups, packages, switches that make a missing prerequisite fail).
> - Before a long stretch without check-ins, or a loop of expensive test runs or many agents, give the estimated cost and agree a ceiling with the person (default $20 at list price); enforce it with a tool where one exists, and stop with a quarter of it left.

What leaves the project is written for a reader with a minute: an issue or pull request opens with a short part for people (what is wrong or decided, what to do, one example) and keeps versions, commits and commands in a second part for agents, marked as reviewed by a person or not.

Nine skills need one entry: `/kaizen:playbook` says where a piece of work stands and which skill fits now, and leaves the decision to the person. The last skill of a stretch, `/kaizen:debrief`, looks at how the person and the agents worked together, and its proposals change the process for the next stretch.

Skills and standing instructions are text that an agent follows, so what they change is measured and not assumed: each case of the plugin's eval suites can run with the plugin and without it ([Developing the plugin](#developing-the-plugin-tests-cost-money)).

## Install

```bash
claude plugin marketplace add uellue/skills
claude plugin install kaizen@uellue --scope user
```

Or inside a session: `/plugin marketplace add uellue/skills`, then `/plugin install kaizen@uellue`.

**Then, once in each project**, in a Claude Code session there:

```text
/kaizen:update
```

In a project that has never used the plugin, this is the first rollout. It finds what the project already has (its instruction file, design documents, issue tracker, test command, review habits), so that nobody has to know where each of them lives in a checkout cloned this week. It proposes the standing instructions as one section of the existing instruction file, with the overlaps named, and fits the plugin's records beside the project's own. Everything goes on a branch, and it asks before each change.

**Keeping up to date.** Turn on auto-update for the `uellue` marketplace under `/plugin` → Marketplaces. After an update, the first kaizen skill you run in a project says once, when the project's records are from an older version, that `/kaizen:update` shows what changed and brings the project up to date. `/kaizen:sync` keeps the project and its upstream in step: it reads the issue tracker, routes the notes dropped during work, and lists what waits to go out. Both start only when you type them: asking in words ("let's sync") does not start them. That is by design, since one changes the project's instructions and the other talks to its upstream.

**Recommended companions.** The plugin works without them, but its author would not want to work without them: Matt Pocock's `domain-modeling` keeps the project's glossary, and OpenSpec keeps its specifications. The playbook says when each helps, and installs neither unasked. Install them as their own pages describe:

- [Matt Pocock's skills](https://github.com/mattpocock/skills#readme) (MIT), for discovery, a glossary (`domain-modeling`) and specifications. Their Claude Code plugin installs all of them at once.
- [OpenSpec](https://github.com/Fission-AI/OpenSpec#readme) (MIT), for specifications. It needs Node.js, and it collects anonymous usage statistics unless you turn them off (its page says how).

## First steps

In a Claude Code session in your project, along the life of a piece of work:

```text
/kaizen:playbook      which step of the work this is, and which skill fits now
/kaizen:requirements  what is needed, and for whom: a short interview, written down as requirements
/kaizen:walkthrough   how it would go for one of its users, step by step: the questions and examples nobody wrote down
/kaizen:hallway-test  a tool that already works, before others use it: a fresh first user tries it
/kaizen:field-test    you try it for real, on real data or a real machine, while the agent follows along
/kaizen:debrief       after a stretch of work: how it went (it lists the sessions and asks before reading)
/kaizen:benefits      a README or pull request description: why readers should care, checked against the code
```

With a vague idea and no view yet of whether to write requirements or start coding, begin with `/kaizen:playbook`. With a tool that already works, `/kaizen:hallway-test` shows the plugin at work soonest: it states the expected minutes, the output tokens and the model, and waits for your yes before it starts. A behaviour test of a small tool takes about 45 k output tokens, a short README test about 15 k ([Words you will see](plugins/kaizen/references/words.md), which also explains the other words the skills use).

## The standing instructions

Nineteen lines for the project's `CLAUDE.md` or `AGENTS.md`; the first rollout proposes them, and the whole block is [below](#what-you-paste-for-the-agent), to read before installing anything. They hold in every session, also where no skill runs. Besides the three lines quoted at the top, this is what some of them are for:

- **Case or rule.** On "fix the crash on empty files", the agent says whether it reads that as the whole request or as one example of a rule about all empty inputs, before it builds the narrower fix.
- **Leans.** The agent states its preferred answer with each open question, so that "yes" accepts it, and a round of several questions is answered in one line. At the hand-over it lists each accepted lean as implemented as agreed, or deviated and why, and shows where the person's remarks went. Checking a hand-over against the conversation is then the agent's work and does not rest on the person's memory.
- **One number per item.** Every question and item keeps one number across messages, written as a bold label that a display cannot renumber, so the person answers by number and does not hold the list of open items in their head.
- **Only what has a source.** A change is built when a requirement, a decision or the person's request asks for it; an improvement the agent sees on the way is named as a next step.
- **Double review.** A change beyond a few hundred lines, or code that changes files or data on its own, gets two reviews by agents that did not write it, with one brief, on different models where possible, neither told of the other.
- **Two parts.** Anything for people and agents at once starts with the part for people. A sketch of the form (not a real issue):

  ```text
  `sync --dry-run` removes the cache folder

  A dry run should change nothing, but it deletes the cache. Please confirm
  that a dry run must not write at all; a fix waits on the branch
  `dry-run-cache`.

  For agents (not reviewed by a person)
  Version, commit, the command that reproduces it and its output, what was
  verified and what was not.
  ```

  The recipient reads the first lines and can pass the rest to their own agent.

## The skills

Seven skills along the life of a project, one for its updates and one to keep it in step with its upstream. They share documents in the project's `design/` directory (`stakeholders.md`, `requirements.md`, `walkthroughs/`, `examples.md`, `changes/`, `hallway/`, `kaizen.md`), which is created only after asking. Each skill ends with one line in the project's ledger (`design/kaizen.md`) on what in it did not fit, so that rough edges show at the next debrief.

### `/kaizen:playbook`

Says which moment a session is in (stakeholders, requirements, walk-throughs, the project's own specification method, build, hallway test, debrief), which skill fits, which shared documents are missing and which skill writes them. It proposes; the person decides.

- **The process is sized to the change.** A small option in a script gets the small path: a five-line need note, one or two personas, one walk-through as a step table, the examples, the decision record, the hallway test; no full requirements form. A tool that already exists gets its hallway test first.
- **What the work reaches is asked before the work.** The playbook asks what the tool writes or changes. For a real thing it could damage (an instrument, irreplaceable data, a live site) it asks who owns it, what could break and whether a stand-in exists, and the step that reaches the real thing stays blocked until its owner has set the limits. Before a tool that writes on data runs, it asks whether the data are the originals and whether another copy exists.
- **The decision record** is one short file per change in `design/changes/`: the need, the interface, each decision with who decided, the must/should/won't list and the blocking questions. A change picked up again after three weeks starts from that file and not from a chat history.

### `/kaizen:requirements`

Interviews the person who needs a solution, in short rounds of the questions that are currently unblocked, each with a lean, and writes a demand and requirements specification along a demand and requirements form written at ER-C (by the author; not an institute requirement). What the record already answers (instruction files, issues, git history) is drafted first, so the person corrects instead of repeating. Every item is marked answered, record, assumed, unknown or deferred, and a hand-over check lists everything still unconfirmed, so that nobody builds on a line nobody confirmed. Its habits: need before solution, numbers as numbers, prior art before "nothing exists". For safety limits and for who owns the system the software acts on, the agent gives no lean; that answer comes from a person.

The skill also reconstructs the requirements of a tool that grew from playing around, from its history and transcripts, and checks an existing document for what it skips. Section 1.4 writes the project's stakeholder record. One requirements document, written in 87 minutes, served as the specification of the next session, which cited it while working and wrote measured results back (2026-11-04, `design/requirements.md`).

### `/kaizen:walkthrough`

Puts on the shoes of a stakeholder from the record and walks through a process step by step, against the running system where there is one, to find the questions, gaps and acceptance examples nobody wrote down. The persona comes from the stakeholder record and the person confirms which one to take; the skill does not walk in an assumed one. Where the documents are silent, the walk records a question instead of an invented answer. Each walk adds examples with IDs to `design/examples.md`, which specifications and tests then cite. A measured walk hands the process to a fresh agent under injected faults. The skill bundles a requirements questionnaire adapted from the same demand and requirements form.

### `/kaizen:hallway-test`

A fresh sub-agent that sees only the requirements and the user documentation (with no requirements yet, the README alone) builds test cases, writes its expectations to a file before running, asks questions and reports bugs, surprises and gaps. The tool is judged in a first user's hands, which is the view no reading of generated code gives. Its modes:

- **behaviour**: inputs built, an expectation written for each, the tool run and compared;
- **by eye**, through a bundled xterm screenshot driver (needs xvfb, xterm, xdotool, imagemagick), which catches output that scrolled off, wrapping and pagers;
- **diagnosis**: faults are injected and the tester gets only the symptom and the user documentation;
- **hint-following**: an impatient user who only skims the README for commands and then follows the program's hints, where every break of that chain is a finding;
- **documents**: a README followed from a clean checkout, or an agent instruction file evaluated with a key written before the run and a grader who does not know which version it grades.

Before it launches, the skill states the expected minutes, the output tokens and the model, and waits for a yes. Data the tool works on are copied into a scratch directory, the originals are made read-only and compared by checksum afterwards; where no other copy exists, one is made first. This is what lets a tool be tried on real data, such as last week's measurements, without putting them at risk of an untested tool's writes. After the run, each bug claim is checked against the code, and the record in `design/hallway/` names for each defect what would have caught it.

### `/kaizen:field-test`

A person tries the tool for real (real data, a real machine, an issue from real use) while the agent follows along, and they talk about it as it happens. The run is then graded against the requirements and its findings filed by layer: the tool's tracker, a drafted issue for the plugin, or notes on the method.

- **Safety limits come before any runbook.** On a shared machine, what the tool may touch, how much load, how a run stops, what must never happen and who agreed are written first. The agent only reads on that machine until the person allows commands, one at a time.
- **Channels are checked before the run.** Each way data travels (a view of the terminal, logs, a forwarded port, a folder) is tested with a harmless probe and the result shown, so that it does not fail during the one real run.
- **The runbook is plain commands.** Variables first, then one command per line with a comment, in code blocks, gone through together before anything runs. It is not a script handed over as "run this".
- **Evidence stays private.** Sessions are exported into the run's private folder, and `record.sh` records what the terminal shows and its timing, not the keystrokes. Nothing leaves that folder without the person's look and yes, which matters on a machine that holds other people's data.

### `/kaizen:benefits`

A benefits argumentation for text people read. For a new or reworked README, documentation or pitch as a whole, and on the person's yes: what the product or change offers (each item with its state and source) is matched against its stakeholders' desires and fears in statements by two blind writers, and rated by two blind raters for how compelling, relevant and true they are. The top ones, the pressure points, are carried by a matter-of-fact text that describes what each mechanism is for, drafted twice, graded blind by the person, then fact-checked twice against the code. Only what is built reads as available. A pull request description, issue text, release notes or an edited section get a single pass in the same tone, checked against the diff. A worked example on another README, with every brief, the ratings and both drafts, is in [`design/research/benefits-werkstatt-readme/`](design/research/benefits-werkstatt-readme).

### `/kaizen:debrief`

Debriefs a session, a stretch of work or several sessions at once on how the collaboration went, not on what it produced: findings with cited moments (no moment, no finding), coaching for the person writing the prompts, proposals with a destination, a usage check with tokens counted once per API message, and the plugin's own skills checked for where they were used and where they would have helped. It lists the sessions with their sizes and the cost of reading them, and waits for a yes.

The report is private (`.claude/debriefs/`). Only what is actionable goes into the repository's ledger (`design/kaizen.md` by default, committed; the skill asks whether the repository is or may become public, and the ledger then holds no details of other projects). What the person said about working with the plugin, liked or not, goes into `design/feedback.md`, cleaned; the verbatim words stay private. Nothing is applied to instructions, memory or hooks before the person approves. Saying "note for the debrief" during work writes the note into the ledger at once.

Scripts: `transcript.py` (locate, render, export sessions wherever the harness or a checkout keeps them) and `usage.py`. The count once per API message has a history: a debrief across seven sessions found that its own instrument had over-counted tokens 2 to 5 times, and every earlier judgement of cost had rested on that count (`design/requirements.md`).

### `/kaizen:update`

After the plugin was updated, brings a project up to date: what changed for projects since the version its records are from (`references/changelog.md`), the standing instructions merged line by line with the project's adaptations kept, new settings such as the issue tracker asked once, everything the project chose on purpose named and kept until the person confirms, on a branch, ending with the version applied. Only the person starts it; the other skills say once per new version when a project is behind.

### `/kaizen:sync`

Brings the project and its upstream in step: fetch and read the issue tracker, mark ledger rows whose issues closed, route the notes dropped into the ledger (an issue, a comment, a ledger row, or the bin), list what waits to go out (unpushed commits, drafts the person asked for) and where the person's answer is needed, each posted only on their yes. The agent helps through `git` and `gh`, shows and explains every command, and runs one itself only where the person authorised it. Only the person starts it.

## What ships beside the skills

### A hook after `git commit`

When the agent commits, the plugin looks at the new commit and tells the agent, never blocking:

- a commit that names ledger rows in a `Ledger:` trailer, where a row cites an issue, but whose message has no `Refs #<n>` (`Refs <owner>/<repo>#<n>` counts too);
- a closing keyword (`Closes #<n>` or `Closes <owner>/<repo>#<n>`, `Fixes`, `Resolves`), which closes the issue on merge: the agent should use it only after the person confirmed;
- a `Ledger:` line that git does not read as a trailer.

It needs `python3` and stays silent without it. It looks only at a commit made by the command that just ran, in the session's working directory, and not when the command as a whole failed. It remembers the last commit it looked at in the repository's git directory (`info/kaizen-commit-checked`). Claude Code's `/hooks` lists it; disabling the plugin turns it off.

### The ready link

When an agent has a branch on its fork and the principal opens the pull request on their own repository, the agent hands over one link instead of asking the principal to find the branch, pick the base and write the text. `pr_link.py` in the plugin's `scripts/` folder builds it (Python 3.10 or newer, standard library only; `--help` says the rest). An agent runs it as `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/pr_link.py`, as the plugin's skills run their scripts; the form below, relative to the root of this repository, is for developing the plugin:

```text
python3 plugins/kaizen/scripts/pr_link.py --base octo-org/octo-repo --base-branch main \
    --head-owner octo-bot --head-branch link-script --title "Add the link script" --description-file description.md
```

It prints the link and, on lines of their own, `Repository:` (`OWNER/REPO`), `Base:` (`OWNER/REPO:BRANCH`) and `Head:` (`OWNER:BRANCH`) as plain text. The agent posts the link as a Markdown link, with those three lines beside it, where the principal reads it (for example on the fork's draft pull request). The principal clicks, reads the form with the title and description filled in, and presses "Create pull request" or not; opening the link creates nothing. The description begins with the mark of an agent's draft as a line of its own (`Drafted by an agent; not yet read by a person.`), so that a text the principal posts says that no person has read it. A description that already begins with exactly that line followed by an empty line is not marked twice.

The link carries text from an agent into a form a person submits, so the script refuses what the form would not show. It prints no link and exits with status 1 when a name would add a parameter to the link or change its host, when the title or description holds an HTML comment or a character the form does not show (only visible characters, space, tab and line feed pass; so an emoji with a variation selector or a joiner is refused; visible look-alikes such as full-width letters pass), or when the link is longer than 6000 characters (it does not shorten the text). A Markdown comment (any link reference definition with `#` or nothing as the address it leads to, such as `[//]: # (x)`), a title with a tab or two spaces in a row and a title over 256 characters are refused too. Lines that hold `<details>`, an image or a link whose text is a URL or domain other than the address it leads to are not refused; the script prints a `Note:` line for each under the link (its line number counts the text as the form shows it, with the mark in front), for the principal to look at in the form. The branch must exist on the fork; the form does not open for a branch that is not pushed.

Checked 2026-12-03 against GitHub's pages "Using query parameters to create a pull request" and "Comparing commits": the head on a fork is written `OWNER:BRANCH`, and `title` and `body` take `+` for a space. Names are checked, not encoded: owner, repository and branch hold only characters that need no encoding in a path (a branch is ASCII: letters, digits and `. _ - / + @`, and follows git's rules for ref names). Requests without a login (2026-12-03) to the compare page of branches on a fork of a stand-in repository, named with `/`, `+` and `@`, answered 200 and named the branch; a branch that does not exist answered 404; the prefilled form needs a login. Not yet tried by a person: the form for a head on a fork, for a branch name with a `/`, and the length a link may have (6000 is a lean from an unauthenticated probe on 2026-12-02).

## Working alongside OpenSpec and Matt Pocock's skills

The plugin works without either. The playbook checks which of them are present, maps their steps onto its lifecycle and says what to know before installing them.

[Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT) are a complete lifecycle of their own; several complement this plugin: `/mattpocock-skills:grill-me` (or `/mattpocock-skills:grill-with-docs` in a repository) when there is no clear idea yet, leading into `/kaizen:requirements`; `/mattpocock-skills:domain-modeling` for a glossary; `/mattpocock-skills:to-questionnaire` for questions to a stakeholder who is not in the room; `/mattpocock-skills:retro` for the agent's environment beside `/kaizen:debrief`; `/mattpocock-skills:handoff` before logging off. These are the names when installed as their Claude Code plugin; skills copied into `.claude/skills/` drop the prefix (`/grill-me`). The playbook keeps the full mapping.

[OpenSpec](https://github.com/Fission-AI/OpenSpec) (MIT) fits the specification step between the kaizen skills before and after it.

The two flows, in short (details and the full mapping: `/kaizen:playbook`):

```text
kaizen alone
  idea ─► /kaizen:requirements, /kaizen:walkthrough, design/examples.md (IDs)
       ─► decision record (design/changes/) ─► build
       ─► /kaizen:hallway-test ─► pull request ─► merge ─► /kaizen:debrief

with OpenSpec and/or Matt Pocock's skills (both recommended, never installed unasked)
  idea ─► /mattpocock-skills:grill-me or /mattpocock-skills:grill-with-docs
          (discovery, when there is no idea yet)
       ─► /kaizen:requirements, /kaizen:walkthrough, design/examples.md (IDs)
       ─► specification, one of:
            OpenSpec /opsx:propose (the decision record goes into its design.md,
              each must-example becomes an OpenSpec scenario citing its ID)
            /mattpocock-skills:to-spec, then /mattpocock-skills:to-tickets
       ─► build (with OpenSpec: /opsx:apply)
       ─► /kaizen:hallway-test ─► pull request and its review
       ─► with OpenSpec: /opsx:archive on the branch, as the last commit before the merge
       ─► merge ─► /kaizen:debrief, beside /mattpocock-skills:retro
```

Where to archive is this plugin's recommendation; OpenSpec says only "archive when done". Archiving on the branch after the review lets the code and the updated specs reach the main branch in one merge, and changes asked for in the review still go into the open change, not into the archive.

The plugin's own stakeholders, requirements, testing plan and kaizen ledger are in `design/`.

## Working with agents: lessons learned

From debriefs of real sessions (a crawler, a dev-VM tool, a Nextcloud upgrade, autumn 2026). The skills above codify most of the process; this keeps what does not map to a skill yet. Two parts: what you do, and what you paste for the agent. Neither needs the plugin installed.

### What you do

Starting an agent session is onboarding a new employee that knows only the repository. So: write decisions, backlog and conventions into the repository, not into chat; and lead it like this.

1. **Say the outcome, not the solution**, with the boundary, model and effort in one message. Keep your own solution idea back; it tests whether the requirement was clear.
2. **Slash commands on their own line** (`/model`, `/effort`), then read the model line back. Typed inside a message they do nothing.
3. **Decide in numbered replies with a priority**; ask for options with counter-arguments, not for decisions.
4. **Label examples** ("this is one case of ..."), and generalise your own corrections.
   Phrase a request as a question when you want pushback; the agent's standing instructions say to answer with a verdict and the argument against before acting.
5. **Ask the behaviour question early**: "what changes for the user?", "does the test check the outcome the user cares about?"
6. **Judge behaviour, not text**: try it, hallway-test it, screenshot it, run it against the real back-end. Measure when the agent has an opinion about itself.
7. **Decide or delegate what you would leave hanging**; constraints (reviewer, MR shape, remote, account) before the work, not after.
8. **Say when you are away**, and what to do meanwhile.
9. **Challenge one lean per review**; give documents others build on thirty seconds: the unconfirmed items and two quotes.
10. **Don't polish in advance; fix unwanted outcomes when you have a concrete example**, with its test. Security and safety are the exception: think them through before.
11. **Try before you shelve** (an option): before an idea goes to the backlog, ask whether a sub-agent could build a throwaway prototype now, outside the release and within a ceiling, for you to try. A backlog entry changes nothing until someone picks it up.
12. **Prefer a check to a sentence**: a hook, a lint rule or a template field holds; a rule in a file is the fallback.
13. **Debrief after each release**: while the final acceptance tests run, note thoughts for the debrief; push and merge; then debrief, best in a new session (the session that did the work tends to confirm itself; it may run the debrief if it says so). Its proposals go into the next release, so there is never "one more thing before the push".
14. **Be clear and deliberate with words.** Muddy words in the prompt make muddy concepts, winding paths and muddy outcomes. When a term turns out to carry two meanings, settle it once in a glossary (`/mattpocock-skills:domain-modeling` does it with you, and fits well into a debrief); the agent then reads your words in the glossary's sense and says so when it is unsure.

### What you paste for the agent

Standing instructions, for `AGENTS.md` or `CLAUDE.md`. Merge, don't append: read each line against the project's existing instructions and requirements, keep the stricter rule, and point general rules at the project's own commands and documents. Keep the first line: it names the version the block is from, so that after an update the skills can tell the project is behind and `/kaizen:update` can show what changed.

```text
Kaizen standing instructions, version 0.6.1-dev.4: /kaizen:update brings them up to date with a newer plugin.
- Number every item and question you put to the person in one sequence across your messages, each as a bullet with its number in bold (`- **7** …`), never as a markdown numbered list (`7. …`), which a display renumbers. An open item restated keeps its number; no item without a number, no jumps; restart at 1 only when nothing is open and nothing is still to come back from work in the background.
- Keep changes tight: no speculative generality, no abstraction without a second concrete user, nothing for cases nobody has hit; fix an unwanted outcome with its concrete example and a test (security and safety are the exception: think them through before building). Build only what has a source: a requirement, scenario, decision, or the person's request (record a request where the project keeps its requirements); earlier notes and brainstorming are options, not requirements. Without one, suggest it as a next step.
- Follow established formats, patterns and tools: look for a library before writing a mechanism it implements, and for the field's vocabulary (a community glossary or ontology) before defining a term, asking which one the project uses; ask before adding a dependency, with its current release looked up, not recalled, and flag it in the hand-over.
- Pull request and release descriptions, like any text for people, say why readers should care and why it was done so, matter-of-fact, checked against the code; the person orders them (`/kaizen:benefits`, in full on their yes). Fable writes them, READMEs and documentation; release descriptions short, on point.
- A commit or pull request serving an issue says `Refs <issue>`; `Closes <issue>` only after the person confirmed it can be closed. `<issue>` is `#<n>` where the project has one tracker, and `<owner>/<repo>#<n>` where a working tracker (on the agent's fork) stands beside the public one (upstream), so that the two cannot be confused.
- After a `Closes` line lands on upstream's default branch (the fork's does not count; GitHub's own auto-close does), close the issues it names that are still open and that your account may close, each with a short comment (no two-part form) naming the commit that landed, after a squash the merge commit upstream; before that, close only on the person's request, when the item is firmly in a branch slated for upstream.
- When a request names a specific case, say whether you read it as the whole ask or as an example of a rule, or ask.
- When a word in a request is ambiguous or differs from the project's glossary, push back softly: say which reading you take, in the glossary's terms ("I read X as …"), and offer a glossary entry where none fits.
- A request phrased as a question ("should we ...?", "could X be a good place?", "we can proceed now?") is a question: answer it first with a verdict and the strongest argument against. Act only if the verdict is yes and the step is cheap to undo; otherwise wait for the person.
- Report evidence: the command run and its output, the screenshot, the diff of a re-recorded expectation. Report "clean" only from the command the commit or CI runs; give the number of skipped tests, and say where the local environment differs from CI's (user, groups, packages, switches that make a missing prerequisite fail).
- Before a long stretch without check-ins, or a loop of expensive test runs or many agents, give the estimated cost and agree a ceiling with the person (default $20 at list price); enforce it with a tool where one exists, and stop with a quarter of it left. While iterating, run the tests most likely affected first, one run per case; the rest, and repeated runs for statistics, belong to the final acceptance tests.
- A change beyond a few hundred lines, or code that changes files or data on its own (a rewrite script, a migration, a hook), gets two reviews by agents that did not write it before hand-over: one brief, different models where possible, neither told of the other; record what each found, and keep both until the records show that one adds nothing under conditions known before the review starts (the kind of change, its size).
- At every hand-over that follows accepted leans, list each one: implemented as agreed, or deviated and why; and show where the person's remarks went (what they said, what it became), without judgment.
- Use absolute paths and self-contained shell commands; edit files with the Edit tool, not with inline replacement scripts.
- Never delete through a shell variable that could be empty or unset, in commands you run and in code you write (`"${var:?}"`, above all where the variable starts a path); quote variables, and prefer not creating what you would have to delete. Existing code is checked line by line and otherwise left as it is.
- A vulnerability found while testing is reported first and stops the plan; the fix path is the proposed next step.
- Before text that people will read counts as done (messages, help, docs, docstrings, comments, commit, pull request and issue text), and in any review, reread it as its reader, who has not seen the conversation: correct, and saying what happened or what to do next; no terms coined in the session, internal names or "as discussed"; short, without filler or hedging; one term for each thing, as in the rest of the codebase; spelling, grammar and tone for the audience.
- Anything for people and agents at once (issues, merge requests, upstream comments, hand-over notes, reports) starts with a short part for people (what is wrong or decided, what to do, one example or the list of actions), then the part for agents (context, specifics, commands, what was verified), marked as reviewed by a person or not. Committed documentation counts as reviewed and is not restructured unasked.
- Offer a debrief (`/kaizen:debrief`) in one line, once, when a pull request is merged, after a release, at the end of a day or a stretch of work, and at a kaizen skill's first use in the project; once per stretch, during a run of several minutes, invite notes for it. Not at other times: an offer at every turn is noise.
```

When a project also uses Matt Pocock's skills, for `AGENTS.md` or `CLAUDE.md`:

```text
- When routing work with /mattpocock-skills:ask-matt, also place the kaizen moments in its flow: the stakeholder record and /kaizen:requirements after the grilling, /kaizen:walkthrough and design/examples.md before /mattpocock-skills:to-spec, /kaizen:hallway-test before the pull request, /kaizen:debrief on its schedule. See /kaizen:playbook.
```

Unblocking a round of questions:

```text
Go with your leans on all of these; most important is <the priority>. Details we can fix later. List what you decided.
```

Before stepping away:

```text
I am away for about <time>. Take your lean where you have one, keep going, and list every decision you took and every question you could not answer when I am back.
```

Before ending a session:

```text
Before we stop: what is running, and does it survive the session? Where do the results land, and is anything only in the scratchpad or /tmp? What is committed, what is not? What does the next session need to know that it cannot read from the repository?
```

When a sub-agent brief is written:

```text
For every assertion or check in the brief, name the scenario or acceptance example it serves. Assert the outcome the user cares about, not the mechanism you expect. Report what the test proves and what it does not.
```

When a document is handed over:

```text
List every item that is still marked pending, assumed, taken from the record or unknown, and every quote or figure you took from a sub-agent and did not check against the source.
```

## Contributing

Switch on the repository's git hooks once in your checkout: `git config core.hooksPath .githooks`. Each commit then runs `./check.sh --fast`, the pre-commit check (a few seconds: no private data in the tracked files, the tests of the scripts and hooks, the lint of the skill texts, references and manifests), and is refused when it fails; the `commit-msg` hook only warns, for example about a missing `Ledger:` trailer. A push is refused when what it publishes holds private data (access tokens, private keys, private IPv4 addresses, lines of your local `.git/info/denylist`), and a push to `main` also when it changes `plugins/kaizen/` without a new version in its `plugin.json` (other branches get a warning). Run the whole `./check.sh` after a larger change and before you hand a branch over; it ends with `check.sh: all parts passed`. GitHub runs it on every pull request, not on a push.

Each skill carries a text id and checks it against the text on disk when it starts, so a session that still runs an older text of an edited skill says so.

## Developing the plugin: tests cost money

A skill is text, and whether a change to it changes what an agent does shows only in a run. The eval suites in `plugins/kaizen/evals/` are run by `claude plugin eval`; each case is a prompt, a fixture and graders, and it can run with the plugin and without it, which shows what the skill's text adds to what Claude does anyway. In the first comparison for the walk-through (2026-11-07, three runs per arm), every run with the plugin scored 1.00. Without it, the two cases in which the skill should act scored 0.33: one walked at once without asking for the persona, the other wrote no walk-through file and no examples. The third case, an unrelated request the skill should leave alone, scored 1.00 in both arms. Two graders passed in both arms, so their rules are what Claude does anyway. The maintainer reads such scores instead of rerunning a skill by hand. Not every case holds as well: at one acceptance run the field test's runbook format passed 1 of 3, and the evals README records it as the known weak point.

Testing a plugin means running agents: every eval case, self-test and hallway test is a full Claude session, and its judges are more. That is expensive, and it draws on the plan's usage. In one long stretch on 2026-11-10, 325 eval runs cost about $97 at list price and hit the session limit, which held up other work. This seems to be a general issue of plugin development, not one of this plugin: behaviour can only be tested by running it, and an agent left to iterate on its own will rerun tests generously. What helps here: agree a budget before a long stretch (the standing instructions above), run the evals through `plugins/kaizen/evals/run.py`, which refuses a run that could pass three quarters of the budget, and keep the full, repeated runs for the final acceptance test.

```text
python3 plugins/kaizen/evals/run.py --new-stretch 20   # after agreeing the budget and the estimate; 20 is the default
python3 plugins/kaizen/evals/run.py --status
```

The evals README (`plugins/kaizen/evals/README.md`) is the one place that says how to run each suite, and gives the measured cost per run: between $0.16 and $0.49 for most suites on 2026-11-10, about $1 for the field test's runbook case.

## Credits

The plugin borrows, with thanks:

- the two-hat interview and the "simulated stakeholders are lower confidence" rule of the walk-through, from Feature Forge (jeffallan) and melodic-software's requirements-elicitation skills;
- the CLI usability checklist of the hallway test, adapted from the MIT-licensed cli-ux-tester skill by Alister Lewis-Bowen;
- the wording review (`references/wording-review.md`, also a line of the standing instructions), by Alex Clausen (sk1p);
- the structure of the debrief, adapted from the MIT-licensed `debrief` skill by Wavez and the `retrospective` plugin by florianbuetow;
- for the benefits argumentation: the Value Proposition Canvas (Osterwalder), features–advantages–benefits, message testing and Google's guidance on excessive claims; the desires are a list the plugin's author prepared for marketing material;
- the demand and requirements form behind the requirements interview and the walk-through's questionnaire, written at ER-C by the plugin's author.

[Matt Pocock's skills](https://github.com/mattpocock/skills) and [OpenSpec](https://github.com/Fission-AI/OpenSpec) (both MIT) are companions, not parts of the plugin.

## Licence

MIT, see `LICENSE`.
