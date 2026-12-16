"""Mechanical checks of the skill texts, references and design record.

Each rule stands for a defect that happened: a brief contradicting its skill (REPORT.md), paths that
pointed nowhere, dated anecdotes inside skill bodies, ledger tables broken by a stray pipe, and skill
descriptions that keep growing although they load into every session.
"""

import json
import re
import subprocess
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PLUGIN = REPO / "plugins" / "kaizen"
SKILLS = sorted(PLUGIN.glob("skills/*/SKILL.md"))

# Budgets: descriptions load into every session; bodies load on every run. Raise only with a reason in the commit.
DESCRIPTION_MAX_CHARS = 800
BODY_MAX_WORDS = 2500
REFERENCE_MAX_WORDS = 1000  # a reference a skill names loads on demand; the questionnaire (962) is the largest
# The changelog grows with every release and only /kaizen:update reads it (principal 2026-11-19); split it per minor
# version when it outgrows this.
# The standing instructions are pasted into every project and grow with what the principal asks of agents. The
# number is a tripwire, raised when the text needs the room, not a target to trim to. Principal, 2026-12-03:
# "Word limit: keep organic size, "as big as it needs to be", no hard trimming" "...but of course also not overly
# verbose, irrelevant, ...". Raised from 1100 to 1125 for the double review's condition for dropping one review
# (ledger 334; principal 2026-12-16: "260 yes").
REFERENCE_BUDGETS = {"changelog.md": 1500, "standing-instructions.md": 1125}

# Strings that once meant something and now contradict the skills.
STALE = {
    "REPORT.md": "testers hand their report back as their final message",
    "docs/kaizen.md": "the ledger is design/kaizen.md",
    "docs/debriefs": "reports are private in .claude/debriefs/",
    "design/playtest.md": "the hallway record lives in design/hallway/",
}

FRONTMATTER = re.compile(r"\A---\nname: (\S+)\ndescription: (.+?)\n(?:[a-z-]+: .*\n)*---\n", re.S)


def body(path: Path) -> str:
    t = path.read_text()
    m = FRONTMATTER.match(t)
    return t[m.end():] if m else t


class TestSkills(unittest.TestCase):
    def test_plain_words_rule_identical_in_every_skill(self):
        # One sentence in five skills (how the agent talks to the person); it must not drift between them.
        lines = {p.parent.name: next((l for l in p.read_text().splitlines() if l.startswith("Use plain words with the person:")), None)
                 for p in SKILLS}
        self.assertTrue(all(lines.values()), f"skills without the rule: {[k for k, v in lines.items() if not v]}")
        self.assertEqual(len(set(lines.values())), 1, "the plain-words rule differs between skills")

    def test_friction_line_names_its_section(self):
        # Ledger 302 (c): seven skills said "one line into the project's ledger" and a line landed under the notes.
        for p in SKILLS:
            for line in p.read_text().splitlines():
                if "one line into the project's ledger" in line:
                    with self.subTest(p.parent.name):
                        self.assertIn("`## Skill friction`", line)

    def test_there_are_skills(self):
        self.assertGreaterEqual(len(SKILLS), 5)

    def test_frontmatter(self):
        for p in SKILLS:
            with self.subTest(p.parent.name):
                m = FRONTMATTER.match(p.read_text())
                self.assertIsNotNone(m, "frontmatter must start with name and description")
                self.assertEqual(m.group(1), p.parent.name)
                self.assertLessEqual(len(m.group(2)), DESCRIPTION_MAX_CHARS, "description over budget")

    def test_body_budget(self):
        for p in SKILLS:
            with self.subTest(p.parent.name):
                self.assertLessEqual(len(body(p).split()), BODY_MAX_WORDS, "body over budget")

    def test_reference_budget(self):
        for p in sorted(PLUGIN.glob("references/*.md")):
            with self.subTest(p.name):
                budget = REFERENCE_BUDGETS.get(p.name, REFERENCE_MAX_WORDS)
                self.assertLessEqual(len(p.read_text().split()), budget,
                                     "reference over budget: raise the budget if the text needs the room, "
                                     "or trim what is not needed")

    def test_text_ids_current(self):  # E16
        import importlib.util

        spec = importlib.util.spec_from_file_location("version", PLUGIN / "scripts" / "version.py")
        version = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(version)
        for p in SKILLS:
            with self.subTest(p.parent.name):
                found = version.STAMP.findall(p.read_text())
                self.assertEqual(len(found), 1, "exactly one line starting with 'Text id `...`'")
                self.assertRegex(body(p), r"\A\s*# [^\n]+\n\s*Text id `", "the text id line comes right after the title")
                self.assertEqual(found[0], version.text_id(p), "stale text id: run python3 plugins/kaizen/scripts/version.py --stamp")
                self.assertIn(f"scripts/version.py {p.parent.name} {found[0]}`", p.read_text(), "the start-up command carries the same id, runnable as it stands")

    def test_dates_only_as_checked_facts(self):
        # A date in a skill body is a dated fact ("checked 2026-11-05"), never an anecdote.
        for p in SKILLS:
            for m in re.finditer(r"\b20\d\d-\d\d-\d\d\b", body(p)):
                before = body(p)[max(0, m.start() - 40): m.start()]
                with self.subTest(p.parent.name, date=m.group()):
                    self.assertIn("checked", before, "a date in a skill body must say what was checked")


class TestReferences(unittest.TestCase):
    def test_standing_instructions_match_the_readme(self):
        # One text in two places: the README's paste block and the plugin's reference (the playbook offers it).
        def block(text):  # the first ```text fence in the text given
            start = text.index("```text\n") + len("```text\n")
            return text[start : text.index("```", start)]
        readme = (REPO / "README.md").read_text()
        ref = (PLUGIN / "references" / "standing-instructions.md").read_text()
        readme_block = block(readme[readme.index("### What you paste for the agent"):])
        self.assertEqual(block(ref), readme_block, "references/standing-instructions.md and the README block differ")

    def test_the_tester_brief_carries_what_the_skill_requires(self):  # ledger 316 b: a tester added it by hand
        skill = (PLUGIN / "skills" / "hallway-test" / "SKILL.md").read_text()
        brief = (PLUGIN / "references" / "tester-brief.md").read_text()
        self.assertIn("tests its own invention", skill)
        self.assertIn("you test your own invention", brief)

    def test_every_word_users_see_is_a_glossary_term(self):
        # words.md explains terms to users in plain words; GLOSSARY.md defines them for the maintainer. The glossary
        # said "that list must agree with this file" with nothing behind it; four terms had drifted (2026-11-19).
        import sys
        sys.path.insert(0, str(REPO / "tests"))
        from avoid_words import glossary
        terms, _ = glossary((REPO / "GLOSSARY.md").read_text())
        words = (PLUGIN / "references" / "words.md").read_text()
        for entry in re.findall(r"^- \*\*([^*]+)\*\*", words, re.M):
            for term in entry.split(", "):
                self.assertIn(term.lower(), terms, f"words.md explains '{term}', which GLOSSARY.md does not define")

    def test_readme_first_steps_name_every_skill(self):  # E50, issue 13: requirements and walkthrough were missing
        readme = (REPO / "README.md").read_text()
        install = readme[readme.index("## Install"):readme.index("## First steps")]
        first = readme[readme.index("## First steps"):readme.index("## Plugins")]
        for skill in SKILLS:
            name = skill.parent.name
            where = install if name in ("update", "sync") else first
            self.assertIn(f"/kaizen:{name}", where, f"/kaizen:{name} missing from the README's "
                          + ("install section" if where is install else "first steps"))
        for companion in ("https://github.com/mattpocock/skills", "https://github.com/Fission-AI/OpenSpec"):
            self.assertIn(companion, install, f"the link to {companion} missing from the README's install section")

    def files(self):
        return [*SKILLS, *sorted((PLUGIN / "references").glob("*"))]

    def test_plugin_paths_exist(self):  # E12
        for p in self.files():
            for m in re.finditer(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9_./-]+[A-Za-z0-9_])", p.read_text()):
                with self.subTest(p.name, path=m.group(1)):
                    self.assertTrue((PLUGIN / m.group(1)).exists(), f"{m.group(1)} does not exist")

    def test_bare_reference_names_exist(self):
        names = {f.name for f in (PLUGIN / "references").iterdir()} | {f.name for f in (PLUGIN / "scripts").iterdir()}
        for p in self.files():
            for m in re.finditer(r"\b(?:references|scripts)/([A-Za-z0-9_-]+\.(?:md|py|yaml))", p.read_text()):
                with self.subTest(p.name, name=m.group(1)):
                    self.assertIn(m.group(1), names)

    def test_no_stale_strings(self):
        for p in self.files():
            text = p.read_text()
            for s, why in STALE.items():
                with self.subTest(p.name, stale=s):
                    self.assertNotIn(s, text, why)


def table_rows(text: str):
    """(line number, cell count) per Markdown table row, with code spans and escaped pipes removed."""
    in_code = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code or not line.startswith("|"):
            yield n, None
            continue
        clean = re.sub(r"`[^`]*`", "", line).replace("\\|", "")
        yield n, clean.strip().strip("|").count("|") + 1


class TestTables(unittest.TestCase):
    def test_rows_match_their_header(self):
        files = [*REPO.glob("*.md"), *REPO.glob("design/**/*.md"), *PLUGIN.rglob("*.md"), *REPO.glob("benchmarks/*/*.md")]
        for p in files:
            width = None
            for n, cells in table_rows(p.read_text()):
                if cells is None:
                    width = None
                elif width is None:
                    width = cells
                else:
                    with self.subTest(p.relative_to(REPO).as_posix(), line=n):
                        self.assertEqual(cells, width, "row has a different number of cells than its header")


class TestCoverageReport(unittest.TestCase):  # E13
    def test_lists_examples_no_test_cites(self):
        import sys
        import tempfile

        sys.path.insert(0, str(REPO / "tests"))
        from coverage import uncovered

        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "design").mkdir()
            # IDs built at run time, so that this file does not count as citing them
            a, b, c, d100 = (f"E{n}" for n in (1, 2, 10, 100))
            (root / "design" / "examples.md").write_text(f"- **{a}** (must; x): a\n- **{b}** (should; y): b\n- **{c}** (must; z): c\n")
            (root / "tests").mkdir()
            (root / "tests" / "test_x.py").write_text(f"def test_a():  # {a}\n    pass  # {d100} is another example\n")
            self.assertEqual(uncovered(root), (3, [f"{b} (should)", f"{c} (must)"]))


class TestManifests(unittest.TestCase):
    def test_versions_and_names(self):
        plugin = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
        market = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text())
        self.assertRegex(plugin["version"], r"^\d+\.\d+\.\d+(-[0-9A-Za-z.]+)?$")  # a pre-release for a branch (ledger 280)
        # the standing-instruction block names the version it is from, so a project's copy can be compared (281)
        block = (PLUGIN / "references" / "standing-instructions.md").read_text()
        self.assertIn(f"\nKaizen standing instructions, version {plugin['version']}: ", block)
        self.assertIn(plugin["name"], [p["name"] for p in market["plugins"]])


FEEDBACK_ENTRY = re.compile(r"^- \d{4}-\d{2}-\d{2} \| (positive|negative) \| [A-Za-z][A-Za-z -]* \| .+ \| effect: \S.*$")
# What makes a public entry identifiable: a session id (full UUID, or a short hex id next to "session"),
# a rendered-transcript line marker, a particular private report or transcript (the folders may be named).
IDENTIFYING = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-|session [0-9a-f]{7,}|\bL\d{2,}\b"
                         r"|\.claude/(debriefs|transcripts)/(?!feedback-raw\.md)[^\s`/]+")


class TestFeedback(unittest.TestCase):  # ledger 238
    def test_entries_have_the_searchable_form(self):
        text = (REPO / "design" / "feedback.md").read_text()
        entries = text.split("## Entries", 1)[1].strip().splitlines()
        self.assertTrue(entries)
        for line in entries:
            with self.subTest(line[:60]):
                self.assertRegex(line, FEEDBACK_ENTRY)

    def test_public_entries_carry_no_identifiable_source(self):
        for n, line in enumerate((REPO / "design" / "feedback.md").read_text().splitlines(), 1):
            with self.subTest(n):
                self.assertNotRegex(line, IDENTIFYING)

    def test_identifying_pattern_catches_what_it_should(self):
        for bad in ("session 0123abcd said", "0123abcd-4567-89ab-cdef-0123456789ab", "at L2502", ".claude/debriefs/2026-11-07.md"):
            self.assertRegex(bad, IDENTIFYING, bad)
        for good in ("commit `5a3ac92`", "row 238", "`.claude/debriefs/feedback-raw.md`", "reports in `.claude/debriefs/`"):
            self.assertNotRegex(good, IDENTIFYING, good)

    def test_the_raw_file_stays_private(self):
        r = subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", ".claude/debriefs/feedback-raw.md"])
        self.assertEqual(r.returncode, 0, "the raw feedback would be tracked by git")

    def test_the_rules_are_where_agents_read_them(self):
        # The hand-over rule (cause and effect) in the standing instructions, the debrief's reply and collection.
        rule = "show where the person's remarks went (what they said, what it became), without judgment"
        self.assertIn(rule, (PLUGIN / "references" / "standing-instructions.md").read_text())
        debrief = (PLUGIN / "skills" / "debrief" / "SKILL.md").read_text()
        self.assertIn("the coaching in full", debrief)
        self.assertIn("`design/feedback.md`", debrief)
        self.assertIn("`.claude/debriefs/feedback-raw.md` (private)", debrief)
        # The fixes of the after-merge self-test (239 to 244).
        self.assertIn("Reply in two messages", debrief)
        self.assertIn("the committed ones go on a working branch", debrief)
        self.assertIn("When a cause lies in a skill, the finding goes to the skill, not into the coaching", debrief)
        self.assertIn("references/feedback.md", debrief)
        hallway = (PLUGIN / "skills" / "hallway-test" / "SKILL.md").read_text()
        self.assertIn("when a merge or release follows, offer it once, after that", hallway)
        self.assertIn("A re-run (after fixes, as a last check) reuses the saved brief", hallway)
        self.assertIn("(`-2` for a second that day)", hallway)
        self.assertIn("`design/feedback.md`", (REPO / "README.md").read_text())
        # The fixes of the after-merge rerun (245 to 251).
        self.assertIn("for `.git/info/exclude`, which protects every branch at once", debrief)
        coaching = next(p for p in debrief.split("\n- ") if p.startswith("**Coaching for the person.**"))
        self.assertIn("Every item cites a moment", coaching)
        self.assertIn("When a cause lies in a skill, the finding goes to the skill, not into the coaching", coaching)
        self.assertIn("ask once whether the repository is public or may become so", debrief)
        self.assertIn("Public: <yes / no / may become>", (PLUGIN / "references" / "ledger.md").read_text())
        self.assertIn('A decision ("yes to all") is not a feedback entry', debrief)
        self.assertIn("its first line `Brief: <file>. Usage: <minutes, output tokens, model>.`", hallway)
        self.assertIn("Give the cost in minutes (against their limit, if they gave one), output tokens only in brackets", hallway)
        self.assertNotIn("budget the person named", hallway)
        self.assertIn("Read this skill's friction lines in the ledger first", hallway)
        self.assertNotIn("in a fresh session**", (REPO / "README.md").read_text())
        fixture = REPO / "benchmarks" / "plugin-newcomer" / "scenarios" / "after-merge" / "design" / "hallway"
        first = (fixture / "2026-11-07.md").read_text().splitlines()
        self.assertTrue(first[2].startswith("Brief: `2026-11-07-brief.md`. Usage:"), first[2])
        self.assertTrue((fixture / "2026-11-07-brief.md").exists())
        # The fixes of the second after-merge rerun (252 to 258).
        self.assertIn("which needs its own merge request unless the person carries them into the next one", debrief)
        ledger = (PLUGIN / "references" / "ledger.md").read_text()
        self.assertIn("asking once whether the repository is or may become public", ledger)
        # 260: guidance stays in the template's prose, not in the block a project's ledger copies.
        prose, block = ledger.split("```markdown", 1)
        self.assertIn("an offer the person neither took nor dropped", prose)
        self.assertNotIn("neither took nor dropped", block)
        self.assertNotIn("neither took nor dropped", (fixture.parent / "kaizen.md").read_text())
        # 261 to 264.
        self.assertIn("all After steps apply", hallway)
        self.assertIn("the proposals that are not small, and the branch with its merge request", debrief)
        self.assertIn("The cost in minutes first, a guess called one, tokens in brackets", debrief)
        self.assertNotIn("token estimate", debrief)
        self.assertIn("Ask too whether the messages' length suited them, and offer longer or shorter: always in the first debrief", debrief)
        self.assertIn('Message size: <comfortable / shorter / longer> ("<their words>"), asked <date>.', block)
        # 265: a re-run starts in one message.
        self.assertIn('one message holds the reading, what changed, the leans and the cost relative to the last run, ending "Start?"', hallway)
        for skill in ("hallway-test", "playbook"):
            self.assertIn("references/ledger.md`, which says what to ask first", (PLUGIN / "skills" / skill / "SKILL.md").read_text(), skill)
        self.assertNotIn("kept out of anything published", (REPO / "README.md").read_text())
        self.assertIn("where they already said it, quote them and ask only what to add", debrief)


if __name__ == "__main__":
    unittest.main()
