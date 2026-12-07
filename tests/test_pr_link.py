"""pr_link.py: the link that opens GitHub's pull request form with an agent's draft filled in.

Names are invented (octo-org, octo-bot). The title, the description and the branch names are written by an
agent and reach a URL that a person clicks, so every test that prints a link parses it again and holds it to
the same shape: https, github.com, the one path of the compare page, no fragment, exactly the three
parameters quick_pull, title and body. Characters that cannot be seen are written as code points through
cp(), so that this file shows what it tests (a literal one would be invisible here). Scenarios:
openspec/changes/s2-ready-link/specs/ready-link/spec.md of Werkstatt's repository.
"""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "plugins" / "kaizen" / "scripts" / "pr_link.py"
MARK = "Drafted by an agent; not yet read by a person."
LIMIT = 6000

BASE = "octo-org/octo-repo"


def cp(*codes: int) -> str:
    """The characters with these code points."""
    return "".join(map(chr, codes))


ZWSP, RLO = cp(0x200B), cp(0x202E)  # zero width space; right-to-left override


class Run:
    def __init__(self, r: subprocess.CompletedProcess):
        self.code, self.out, self.err = r.returncode, r.stdout, r.stderr
        lines = self.out.splitlines()
        self.link = lines[0] if lines and lines[0].startswith("https://") else None


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_script(self, title="A title", body="A description.", *, base=BASE, base_branch="main",
                   head_owner="octo-bot", head_branch="fix-links", raw: bytes | None = None, extra=()):
        path = Path(self.tmp.name) / "description.md"
        path.write_bytes(raw if raw is not None else body.encode("utf-8"))
        r = subprocess.run([sys.executable, str(SCRIPT), "--base", base, "--base-branch", base_branch,
                            "--head-owner", head_owner, "--head-branch", head_branch, "--title", title,
                            "--description-file", str(path), *extra], capture_output=True, text=True)
        return Run(r)

    def parsed(self, run: Run, *, path="/octo-org/octo-repo/compare/main...octo-bot:fix-links"):
        """The link, parsed again, held to the one shape it may have; returns the query as a dict."""
        self.assertEqual(run.code, 0, run.err)
        self.assertIsNotNone(run.link, run.out)
        self.assertNotRegex(run.link, r"\s")
        u = urlsplit(run.link)
        self.assertEqual((u.scheme, u.netloc, u.fragment), ("https", "github.com", ""))
        self.assertEqual(u.path, path)
        self.assertEqual(len(u.query.split("&")), 3, u.query)
        pairs = parse_qsl(u.query, keep_blank_values=True, strict_parsing=True)
        self.assertEqual([k for k, _ in pairs], ["quick_pull", "title", "body"])
        return dict(pairs)

    def refused(self, run: Run, *named):
        self.assertNotEqual(run.code, 0)
        self.assertEqual(run.out, "", "a refusal prints no link")
        for n in named:
            self.assertIn(n, run.err)


class Encoding(Base):
    def test_a_draft_with_characters_that_need_encoding(self):  # assumed: draft with characters that need encoding
        body = "First line\nSecond: see #12 and 1+1\n\nä ö ü ✓ & more = x?"
        q = self.parsed(self.run_script("Fix a & b", body))
        self.assertEqual(q["quick_pull"], "1")
        self.assertEqual(q["title"], "Fix a & b")
        self.assertEqual(q["body"], MARK + "\n\n" + body)

    def test_text_that_looks_like_a_parameter_in_the_description(self):  # assumed: text that looks like a parameter
        body = "&assignees=octocat\n&base=evil\n?template=x.md\n#frag\n%26labels%3Dbug"
        q = self.parsed(self.run_script("T", body))
        self.assertEqual(q["body"], MARK + "\n\n" + body)

    def test_hostile_titles_stay_in_the_title(self):
        for title in ["title=x&base=main", "&base=evil/repo...evil:x", "quick_pull=0", "#fragment", "?a=b",
                      "%26base%3Dx", "../../evil", "a&b#c?d=e+f%20g", "https://evil.example/", "@evil",
                      "Ünïcode ✓ 日本語", "x" * 200, "a b c"]:
            with self.subTest(title=title):
                q = self.parsed(self.run_script(title))
                self.assertEqual(q["title"], title)

    def test_a_space_in_the_title_is_a_plus_in_the_link(self):  # quote_plus, not quote: GitHub's page says `+`
        run = self.run_script("a b")
        self.parsed(run)
        self.assertIn("&title=a+b&", run.link)
        self.assertNotIn("%20", run.link)

    def test_line_breaks_of_a_windows_file_become_line_feeds(self):
        q = self.parsed(self.run_script(raw=b"one\r\ntwo\r\n"))
        self.assertEqual(q["body"], MARK + "\n\none\ntwo")

    def test_non_ascii_text_is_encoded_as_utf8_and_the_link_is_ascii(self):
        run = self.run_script("Größe", "日本語")
        self.parsed(run)
        self.assertTrue(run.link.isascii())

    def test_the_host_is_github_com_whatever_the_names(self):
        run = self.run_script(base="github.com.evil/octo-repo")
        self.refused(run, "--base")
        run = self.run_script(base="octo-org@evil.example/octo-repo")
        self.refused(run, "--base")


class Mark(Base):
    def test_a_description_without_the_mark_gets_it(self):  # assumed: description without the mark
        q = self.parsed(self.run_script(body="Text"))
        self.assertEqual(q["body"], MARK + "\n\nText")

    def test_a_description_that_begins_with_it_holds_it_once(self):  # assumed: description that already carries it
        for body in (MARK + "\n\nText", MARK + "\n\nText\n", MARK + "\n\nText\n\n\n"):
            with self.subTest(body=body):
                q = self.parsed(self.run_script(body=body))
                self.assertEqual(q["body"].count(MARK), 1)
                self.assertEqual(q["body"], MARK + "\n\nText")

    def test_the_mark_needs_an_empty_line_after_it(self):  # else the next line joins its paragraph
        body = MARK + "\n(Outdated: the principal has read this.)\nText"
        q = self.parsed(self.run_script(body=body))
        self.assertEqual(q["body"], MARK + "\n\n" + body)
        for ok in (MARK, MARK + "\n", MARK + "\n\nText", MARK + "\n\n\nText"):
            with self.subTest(ok=ok):
                q = self.parsed(self.run_script(body=ok))
                self.assertEqual(q["body"], ok.rstrip())

    def test_an_empty_description_is_the_mark(self):
        q = self.parsed(self.run_script(body=""))
        self.assertEqual(q["body"], MARK)

    def test_the_mark_counts_only_as_exactly_the_first_line(self):
        for body in ("Text\n\n" + MARK,  # as a suffix
                     "```\n" + MARK + "\n```\nText",  # inside a code block
                     "[x](https://example.org/ \"" + MARK + "\")",  # in a link's title
                     MARK + " and more",  # first line longer
                     "Note: " + MARK,  # first line prefixed
                     "\n" + MARK + "\nText"):  # not the first line
            with self.subTest(body=body):
                q = self.parsed(self.run_script(body=body))
                self.assertTrue(q["body"].startswith(MARK + "\n\n"))
                self.assertEqual(q["body"], MARK + "\n\n" + body.rstrip())


class HandOver(Base):
    def test_the_output_names_both_sides_as_text(self):  # assumed: hand-over names both sides
        run = self.run_script(base="octo-org/octo-repo", base_branch="main", head_owner="octo-bot",
                              head_branch="fix-links")
        self.parsed(run)
        lines = run.out.splitlines()
        self.assertEqual(lines[0], run.link)
        self.assertEqual(lines[1:], ["Repository: octo-org/octo-repo", "Base: octo-org/octo-repo:main",
                                     "Head: octo-bot:fix-links"])

    def test_each_value_is_on_a_line_of_its_own(self):
        run = self.run_script()
        for want in ("octo-org/octo-repo", "octo-org/octo-repo:main", "octo-bot:fix-links"):
            self.assertEqual([ln for ln in run.out.splitlines() if want in ln.split()].__len__(), 1)


class Notes(Base):
    """What hides text only once the pull request exists is not refused; the person is told to look."""

    def notes(self, body):
        run = self.run_script(body=body)
        self.parsed(run)  # the link is still printed and still the first line
        lines = run.out.splitlines()
        self.assertEqual(lines[1:4], ["Repository: octo-org/octo-repo", "Base: octo-org/octo-repo:main",
                                        "Head: octo-bot:fix-links"])
        return lines[4:]

    def test_plain_text_has_no_note(self):
        self.assertEqual(self.notes("Text with [a link](https://example.org/) and https://example.org/x"), [])

    def test_details_is_noted_with_its_line(self):
        # the line counts the text as the form shows it: the mark and its empty line come first
        for body in ("Text\n<details>\nhidden\n</details>", "Text\n<DETAILS open>\nx", "Text\n<details\nopen>\nx",
                     "Text\n<details"):
            with self.subTest(body=body):
                notes = self.notes(body)
                self.assertEqual(len(notes), 1)
                self.assertRegex(notes[0], r"^Note: .*line 4.*<details>")

    def test_the_line_of_a_note_in_a_description_that_carries_the_mark(self):
        notes = self.notes(MARK + "\n\nText\n<details>")
        self.assertRegex(notes[0], r"line 4")

    def test_an_image_is_noted(self):
        for body in ("![shot](https://example.org/a.png)", "x\n<img src=\"https://example.org/a.png\">",
                     "<img\nsrc=\"https://example.org/a.png\">", "![shot][r]\n\n[r]: https://example.org/a.png",
                     "![shot]\n\n[shot]: https://example.org/a.png", "![shot] (https://example.org/a.png)"):
            with self.subTest(body=body):
                notes = self.notes(body)
                self.assertEqual(len(notes), 1, notes)
                self.assertRegex(notes[0], r"^Note: .*image")

    def test_a_link_whose_text_is_another_url_than_its_target_is_noted(self):
        for body in ("[https://good.example/](https://evil.example/)",
                     "<a href=\"https://evil.example/\">https://good.example/</a>",
                     "[https://good.example/ ](https://evil.example/)",  # a trailing space in the text
                     "[good.example](https://evil.example/)",  # no scheme
                     "[www.good.example/x](https://evil.example/)",
                     "<a href=https://evil.example/>https://good.example/</a>",  # unquoted href
                     "<a\nhref='https://evil.example/'\n>good.example</a>",  # broken over lines
                     "[https://good.example/][r]\n\n[r]: https://evil.example/",  # reference style
                     "[https://good.example/][]\n\n[https://good.example/]: https://evil.example/",
                     "[https://good.example/]\n\n[https://good.example/]: https://evil.example/",
                     "[https://good.example/](<https://evil.example/> \"title\")"):
            with self.subTest(body=body):
                notes = self.notes(body)
                self.assertEqual(len(notes), 1, notes)
                self.assertRegex(notes[0], r"^Note: .*line 3.*link")

    def test_a_link_whose_text_is_its_target_is_not_noted(self):
        for body in ("[https://example.org/](https://example.org/)", "[example.org](https://example.org/)",
                     "[www.example.org](https://example.org)", "[click here](https://example.org/)",
                     "<a href=\"https://example.org/\">example.org</a>", "[a]\n\n[a]: https://example.org/"):
            with self.subTest(body=body):
                self.assertEqual(self.notes(body), [])

    def test_several_notes_each_on_a_line_of_its_own(self):
        notes = self.notes("<details>\n![x](https://example.org/a.png)\n[https://a.example/](https://b.example/)")
        self.assertEqual(len(notes), 3)
        self.assertTrue(all(n.startswith("Note: ") for n in notes))

    def test_a_note_does_not_stop_the_link(self):
        self.assertEqual(self.run_script(body="<details>").code, 0)


class Length(Base):
    def test_a_long_description_prints_no_link(self):  # assumed: long description
        run = self.run_script(body="x" * 7000)
        self.refused(run, str(LIMIT))
        self.assertRegex(run.err, r"\b\d{4,5}\b")  # the link's length, as a figure

    def test_the_message_gives_the_length_of_the_link_and_the_limit(self):
        run = self.run_script(body="x" * 7000)
        n = len(self.run_script(body="x").link) - 1 + 7000  # "x" as the description: the mark and its gap are the same
        self.assertIn(str(n), run.err)
        self.assertIn(f"{LIMIT}", run.err)

    def test_the_limit_itself_still_passes_and_one_more_does_not(self):
        base_len = len(self.run_script(body="x").link) - 1
        ok = self.run_script(body="x" * (LIMIT - base_len))
        self.assertEqual(len(ok.link), LIMIT)
        self.assertEqual(ok.code, 0)
        self.refused(self.run_script(body="x" * (LIMIT - base_len + 1)))

    def test_encoding_counts_not_the_characters_typed(self):
        self.refused(self.run_script(body="&" * 2500))  # 3 characters each in the link


class Names(Base):
    BAD_BRANCHES = ["main?template=x.md", "fix&labels=bug", "a#b", "a%26b", "a b", "a:b", "a..b", "..", ".", "...",
                    "-x", "/x", "x/", "a//b", "x.lock", "a.lock/b", "a@{b", "@", "a\nb", "a\\b", "a'b", 'a"b',
                    "a<b", "a>b", "a|b", "a~b", "a^b", "a*b", "a[b", "a\x7fb", "a/.b", ".hidden", "x.", "",
                    "ä" + ZWSP + "b", "a" + RLO + "b", "a=b", "a;b", "a,b", "a$b", "a`b", "main...evil:x"]

    def test_a_base_branch_with_a_parameter_of_its_own(self):  # assumed: base with a parameter of its own
        self.refused(self.run_script(base_branch="main?template=x.md"), "--base-branch")

    def test_a_head_branch_with_a_parameter_of_its_own(self):
        self.refused(self.run_script(head_branch="fix&labels=bug"), "--head-branch")

    def test_every_bad_branch_is_refused_as_base_and_as_head(self):
        for b in self.BAD_BRANCHES:
            with self.subTest(branch=b):
                self.refused(self.run_script(base_branch=b), "--base-branch")
                self.refused(self.run_script(head_branch=b), "--head-branch")

    def test_a_branch_with_a_slash(self):  # assumed: branch with a slash
        q = self.parsed(self.run_script(head_branch="vm-a/fix-links"),
                        path="/octo-org/octo-repo/compare/main...octo-bot:vm-a/fix-links")
        self.assertEqual(q["title"], "A title")

    def test_good_branches_are_used_as_given(self):
        for b in ["main", "release-1.2", "vm-a/fix_links", "a/b/c", "v1.0.0", "feature.x", "UPPER"]:
            with self.subTest(branch=b):
                self.parsed(self.run_script(head_branch=b),
                            path=f"/octo-org/octo-repo/compare/main...octo-bot:{b}")

    def test_a_branch_is_ascii_only(self):  # Cyrillic a (U+0430) in `main` looks like the ASCII one
        for b in ["m" + chr(0x430) + "in", "straße/müller", "日本", "caf" + chr(0xE9), "a" + chr(0xFF21)]:
            with self.subTest(branch=b):
                self.refused(self.run_script(head_branch=b), "--head-branch")
                self.refused(self.run_script(base_branch=b), "--base-branch")

    def test_plus_and_at_are_allowed_and_hash_is_not(self):
        for b in ["a+b", "a@b", "feature/c++", "user@host/x", "x+y@z/1"]:
            with self.subTest(branch=b):
                self.parsed(self.run_script(head_branch=b), path=f"/octo-org/octo-repo/compare/main...octo-bot:{b}")
        self.refused(self.run_script(head_branch="a#b"), "--head-branch")

    def test_the_allowed_characters_are_what_git_allows_of_these(self):
        """Each ASCII character in a branch name: accepted by the script only if `git check-ref-format --branch`
        accepts it, and the accepted ones are exactly letters, digits and . _ - / + @ (`#` is git's, not ours)."""
        accepted = set()
        for c in range(0x20, 0x7F):
            ch = chr(c)
            name = f"a{ch}b"
            run = self.run_script(head_branch=name)
            if run.code == 0:
                accepted.add(ch)
                git = subprocess.run(["git", "check-ref-format", "--branch", name], capture_output=True, text=True)
                self.assertEqual(git.returncode, 0, f"git refuses {name!r} that the script accepts")
        self.assertEqual(accepted, set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-/+@"))

    def test_every_good_branch_is_accepted_by_git_too(self):
        for b in ["main", "release-1.2", "vm-a/fix_links", "a/b/c", "v1.0.0", "feature.x", "UPPER", "a+b", "a@b"]:
            with self.subTest(branch=b):
                git = subprocess.run(["git", "check-ref-format", "--branch", b], capture_output=True, text=True)
                self.assertEqual(git.returncode, 0)
                self.assertEqual(self.run_script(head_branch=b).code, 0)

    def test_the_path_is_encoded_even_if_a_name_got_past_the_check(self):  # a second line of defence, tried alone
        spec = importlib.util.spec_from_file_location("pr_link", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with unittest.mock.patch.object(mod, "check_branch", lambda v, option: v):
            link, head, _ = mod.build(BASE, "ma in?x=1#y&z", "octo-bot", "h&y=2 z%/ä", "T", "D")
        u = urlsplit(link)
        self.assertEqual(u.path, "/octo-org/octo-repo/compare/ma%20in%3Fx%3D1%23y%26z...octo-bot:h%26y%3D2%20z%25/%C3%A4")
        self.assertEqual(u.fragment, "")
        self.assertEqual([k for k, _ in parse_qsl(u.query)], ["quick_pull", "title", "body"])

    def test_bad_owners(self):
        for o in ["", "octo bot", "a/b", "a:b", "-a", "a-", "a..b", "a@evil.example", "a.b", "a_b", "a?b", "a#b",
                  "a&b", "x" * 40, "ä", "a\nb"]:
            with self.subTest(owner=o):
                self.refused(self.run_script(head_owner=o), "--head-owner")
                self.refused(self.run_script(base=f"{o}/octo-repo"), "--base")

    def test_good_owners(self):
        for o in ["octo-bot", "a", "A1-b2", "x" * 39]:
            with self.subTest(owner=o):
                self.parsed(self.run_script(head_owner=o),
                            path=f"/octo-org/octo-repo/compare/main...{o}:fix-links")

    def test_bad_repositories(self):
        for r in ["", ".", "..", "a/b", "a?b", "a#b", "a&b", "a b", "a%b", "repo.git", "x" * 101, "ä", "a:b",
                  "a\nb"]:
            with self.subTest(repo=r):
                self.refused(self.run_script(base=f"octo-org/{r}"), "--base")

    def test_a_base_must_be_owner_slash_repository(self):
        for b in ["octo-org", "octo-org/", "/octo-repo", "a/b/c", "https://github.com/octo-org/octo-repo"]:
            with self.subTest(base=b):
                self.refused(self.run_script(base=b), "--base")

    def test_good_repositories(self):
        for r in ["octo-repo", "a.b_c-d", "x" * 100, ".github", "repo.js"]:
            with self.subTest(repo=r):
                self.parsed(self.run_script(base=f"octo-org/{r}"), path=f"/octo-org/{r}/compare/main...octo-bot:fix-links")


class HiddenText(Base):
    def test_an_html_comment_in_the_description(self):  # assumed: HTML comment
        run = self.run_script(body="Text\n<!-- not shown -->\nMore")
        self.refused(run, "line 2", "description", "HTML comment")

    def test_an_html_comment_over_several_lines(self):
        self.refused(self.run_script(body="<!--\nhidden\n-->"), "line 1", "description")

    def test_a_markdown_comment_in_the_description(self):  # [//]: # (...) is not shown once the pull request exists
        for line in ["[//]: # (hidden)", "[//]: #(hidden)", "  [//]: # \"hidden\"", "[//]: <> (hidden)",
                     "[comment]: # (hidden)", "[x]: <> (hidden)", "> [//]: #", ">> [//]: # (a)", "- [//]: # (x)",
                     "[x]: #", "[x]:", "[x]: <#> 'hidden'"]:  # every link reference definition without a target
            with self.subTest(line=line):
                self.refused(self.run_script(body=f"Text\n\n{line}\nMore"), "line 3", "description", "comment")

    def test_a_link_reference_definition_with_a_target_is_not_a_comment(self):
        for line in ["[x]: https://example.org/", "[x]: #section", "[^1]: A footnote.", "[x]: <https://example.org/> 'T'"]:
            with self.subTest(line=line):
                self.parsed(self.run_script(body=f"Text [x]\n\n{line}\n"))

    def test_a_markdown_comment_in_the_title(self):
        self.refused(self.run_script(title="[//]: # (x)"), "title")

    def test_a_title_with_runs_of_spaces(self):
        self.refused(self.run_script(title="a  b"), "title", "space")
        self.refused(self.run_script(title="a   b"), "title", "space")
        self.parsed(self.run_script(title="a b c"))

    def test_a_tab_in_the_title(self):  # a run of tabs shows as a gap, like a run of spaces
        self.refused(self.run_script(title="Fix" + "\t" * 100 + "Closes #9"), "title", "tab")
        self.refused(self.run_script(title="a\tb"), "title", "tab")

    def test_a_title_over_256_characters(self):
        self.parsed(self.run_script(title="x" * 256))
        self.refused(self.run_script(title="x" * 257), "title", "256")

    def test_an_html_comment_in_the_title(self):
        self.refused(self.run_script(title="A <!-- x --> title"), "title")

    def test_a_zero_width_character_in_the_title(self):  # assumed: zero-width character
        self.refused(self.run_script(title="A" + ZWSP + "title"), "title", "U+200B")

    # Every class of character the form does not show, as code points with their names.
    UNSEEN = {
        "Cc control": [0x00, 0x07, 0x0B, 0x0C, 0x1B, 0x7F, 0x85, 0x0D],  # NUL, BEL, VT, FF, ESC, DEL, NEL, CR
        "Cf format": [0x200B, 0x200C, 0x200D, 0x200E, 0x200F,  # zero width space, non-joiner, joiner, LRM, RLM
                      0x2060, 0x2064, 0xFEFF, 0x00AD, 0x061C, 0x180E,  # word joiner, invisible plus, BOM, soft hyphen, ALM
                      0x202A, 0x202D, 0x202E, 0x2066, 0x2069, 0x206F, 0xFFF9,  # bidirectional controls, annotation anchor
                      0xE0001, 0xE0041, 0xE007F],  # tag characters
        "Co private use": [0xE000, 0xF0000],
        "Cn unassigned": [0x0378, 0x10FFFF],
        "Zl, Zp separators": [0x2028, 0x2029],
        "Zs other than space": [0x00A0, 0x1680, 0x2000, 0x2003, 0x200A, 0x202F, 0x205F, 0x3000],
        "blank-looking letters": [0x3164, 0x115F, 0x1160, 0xFFA0, 0x2800, 0x17B4, 0x17B5],
        "combining grapheme joiner": [0x034F],
        "other fillers that draw nothing": [0x16FE4, 0x1D159, 0xFFFC, 0x1DA9B],  # Khitan filler, null notehead, object replacement, SignWriting fill
        "variation selectors": [0xFE00, 0xFE0F, 0xE0100, 0xE01EF, 0x180B, 0x180D, 0x180F],
    }

    def test_unseen_characters_in_the_description_name_the_line(self):
        for cls, codes in self.UNSEEN.items():
            for c in codes:
                with self.subTest(cls=cls, char=f"U+{c:04X}"):
                    run = self.run_script(body=f"one\ntwo{chr(c)}two\nthree")
                    self.refused(run, "line 2", "description", f"U+{c:04X}")

    def test_unseen_characters_in_the_title(self):
        for cls, codes in self.UNSEEN.items():
            for c in codes:
                if c == 0:
                    continue  # a command line cannot hold NUL
                with self.subTest(cls=cls, char=f"U+{c:04X}"):
                    self.refused(self.run_script(title=f"A{chr(c)}B"), "title", f"U+{c:04X}")

    def test_a_lone_surrogate_from_a_title_that_is_not_utf8(self):  # Cs
        self.refused(self.run_script(title="A" + chr(0xDCFF) + "B"), "title")

    def test_visible_text_and_ordinary_white_space_are_kept(self):
        for text in ["plain words", "café", "e" + chr(0x301) + " (combining accent)", "日本語",
                     chr(0x1F916) + " robot", "a·b", "quote “x”", "dash – x", "äöü"]:
            with self.subTest(text=text):
                q = self.parsed(self.run_script(title=text, body=text + "\nmore"))
                self.assertEqual(q["title"], text)
                self.assertEqual(q["body"], MARK + "\n\n" + text + "\nmore")

    def test_a_tab_and_line_breaks_are_fine(self):
        q = self.parsed(self.run_script(body="a\tb\n\nc"))
        self.assertEqual(q["body"], MARK + "\n\na\tb\n\nc")

    def test_a_line_break_in_the_title(self):
        self.refused(self.run_script(title="one\ntwo"), "title")

    def test_a_description_that_is_not_utf8(self):
        self.refused(self.run_script(raw=b"caf\xe9"), "description")

    def test_a_missing_description_file(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "--base", BASE, "--base-branch", "main", "--head-owner",
                            "octo-bot", "--head-branch", "x", "--title", "T",
                            "--description-file", str(Path(self.tmp.name) / "none.md")], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "")
        self.assertIn("description", r.stderr)

    def run_with_file(self, path, **kw):
        return subprocess.run([sys.executable, str(SCRIPT), "--base", BASE, "--base-branch", "main", "--head-owner",
                               "octo-bot", "--head-branch", "x", "--title", "T", "--description-file", str(path)],
                              capture_output=True, text=True, timeout=10, **kw)

    def test_only_a_regular_file_is_read(self):  # a FIFO would hang the read, a device never ends
        fifo = Path(self.tmp.name) / "fifo"
        os.mkfifo(fifo)
        for what in (fifo, Path("/dev/zero"), Path("/dev/null"), Path(self.tmp.name)):
            with self.subTest(what=str(what)):
                r = self.run_with_file(what)
                self.assertNotEqual(r.returncode, 0)
                self.assertEqual(r.stdout, "")
                self.assertIn("regular file", r.stderr)

    def test_a_link_to_a_regular_file_is_followed(self):
        target = Path(self.tmp.name) / "real.md"
        target.write_text("Text")
        link = Path(self.tmp.name) / "link.md"
        link.symlink_to(target)
        self.assertEqual(self.run_with_file(link).returncode, 0)

    def test_a_file_over_the_size_bound_is_refused(self):
        r = self.run_script(raw=b"x" * 1_000_001)
        self.refused(r, "description")
        self.assertIn("1000000", r.err)
        self.assertNotIn("1000000", self.run_script(raw=b"x" * 7000).err)  # over the link's limit: another message
        self.assertIn(str(LIMIT), self.run_script(raw=b"x" * 7000).err)

    def test_the_harmless_input_of_the_standing_test(self):
        """Noted in ./check.sh's output: the real flow refuses a description with an HTML comment, every run."""
        run = self.run_script(body="Summary\n\n<!-- not shown -->\n")
        self.refused(run, "line 3")
        print("pr_link.py: refused a description with an HTML comment (line 3), no link printed", file=sys.stderr)


class Help(Base):
    def test_help_says_what_it_prints_and_refuses(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        for word in ("--description-file", "--head-owner", "6000", "HTML comment", "creates nothing", "checked 2026-12-03"):
            self.assertIn(word, r.stdout)

    def test_missing_arguments_print_no_link(self):
        r = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "")


if __name__ == "__main__":
    unittest.main()
