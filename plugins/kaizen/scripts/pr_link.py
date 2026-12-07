#!/usr/bin/env python3
"""The ready link: one link that opens GitHub's "Open a pull request" form with an agent's draft filled in.

    pr_link.py --base OWNER/REPO --base-branch BRANCH --head-owner OWNER --head-branch BRANCH \\
               --title TITLE --description-file FILE

For a person who opens the pull request on their repository (the base) from a branch of the agent's fork (the
head). The agent posts the link; the person clicks it, reads the form and creates the pull request. Opening
the link creates nothing. The script does not post, open or create anything itself.

Prints four lines: the link, then `Repository:` (`OWNER/REPO`), `Base:` (`OWNER/REPO:BRANCH`) and `Head:` (`OWNER:BRANCH`) as plain text, so that
the person can check both sides apart from the link. The link has the form
`https://github.com/OWNER/REPO/compare/BASE...HEAD_OWNER:HEAD_BRANCH?quick_pull=1&title=...&body=...` and no
other parameter (GitHub's page also lists labels, assignees, milestone, projects and template; none is used).
Title and description are percent-encoded as a form field (`+` for a space). Owner, repository and branch are
not encoded but validated: they hold only characters that need no encoding in a path (a branch: ASCII letters,
digits and `. _ - / + @`, kept as they are).

The description begins with the mark of an agent's draft, as a line of its own (MARK in the script:
`Drafted by an agent; not yet read by a person.`, then an empty line). It counts as present only when it is
exactly the first line of the file and the second line is empty (else the next line would join its paragraph),
so a copy at the end, in a code block or in a link's title does not count; then the mark and an empty line
are put in front. Line breaks of the file become line feeds. The file is read as UTF-8, up to 1,000,000 bytes, and
must be a regular file (a link to one is followed; a pipe or a device is refused, since reading it could hang).

Stops with status 1, prints no link and says why, when:
  - the repository, an owner or a branch holds a character that such a name cannot hold on GitHub or in git,
    or that would add a parameter or change the host (letters, digits, `.`, `_`, `-` are allowed in all of
    them, and `/`, `+`, `@` in a branch; ASCII only, since a letter of another script can look like an ASCII
    one; a branch also follows git's rules for ref names, tried with `git check-ref-format --branch`);
  - the title or the description holds an HTML comment, or a character the form does not show, with its
    line named. Only visible characters, space, tab and line feed (in the description) pass: control, format,
    private-use, unassigned and surrogate characters, line and paragraph separators, spaces other than
    U+0020, blank-looking letters and fillers (U+3164, U+115F, U+1160, U+FFA0, U+2800, U+034F, U+17B4,
    U+17B5, U+16FE4, U+1D159, U+FFFC, U+1DA9B) and variation selectors (U+FE00 to U+FE0F, U+180B to U+180F,
    U+E0100 to U+E01EF) are refused. So an emoji with a variation selector or a joiner is refused too; write
    it without. Characters that are visible but look like others (full-width letters, Cyrillic a) are not
    "not shown" and pass in a title and a description; the form shows them as they are.
    Also refused: a Markdown comment, which is any link reference definition with `#` or nothing as its
    target (`[//]: # (x)`, `[x]: <>`, also after `>` or a list marker); a title with a tab or two spaces in a
    row; a title over 256 characters;
  - the link is longer than 6000 characters (LIMIT in the script; the length and the limit are named); the
    text is not shortened.

Sources, checked 2026-12-03 (read, not recalled):
  - GitHub's page "Using query parameters to create a pull request" (docs.github.com/en/pull-requests/
    collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/
    using-query-parameters-to-create-a-pull-request): `quick_pull=1` opens the form for the compared branches,
    `title` and `body` fill it, "Use `+` for spaces"; invalid parameters or missing permission return 404,
    "URLs that exceed the server limit return a 414 URI Too Long error". It says nothing on forks, on the
    limit's value or on branch names.
  - GitHub's page "Comparing commits" (docs.github.com/en/pull-requests/committing-changes-to-your-project/
    viewing-and-comparing-commits/comparing-commits): "Use owner-qualified branch names to compare branches
    across forks", example `octo-org:main`. So the head is `OWNER:BRANCH`.
  - Requests without a login, 2026-12-03, to the compare page of a sandbox fork's branch `s2/a+b@c`: 200 and
    the branch named, with `+` and `@` as they are and percent-encoded; 404 for a branch that does not exist.
    The same for a head on a fork and a branch with `/`. Only the page was seen: the prefilled form needs a login.

Not refused, but noted: after the link and its three lines the script prints a line `Note: description, line
N: ...` for each line that holds `<details>` (hides text until opened), an image, or a link whose text is a
URL or domain other than its target (inline, reference style or HTML, a tag may be broken over lines), so that
the person looks at them in the form. N counts the text as the form shows it, with the mark and its empty line
in front; the refusals above name the lines of the file.

Not checked, to be tried by a person by clicking a link made by this script: that the form opens for a head
on a fork written `OWNER:BRANCH`, that it opens for a branch name with a `/`, and how long a link may be.
An unauthenticated probe on 2026-12-02 got 200 at 6,087 characters and errors from 7,087 on; LIMIT is 6000
until the trial gives a figure.
"""

import argparse
import os
import re
import stat
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote, quote_plus

if sys.version_info < (3, 10):
    sys.exit(f"{Path(sys.argv[0]).name} needs Python 3.10 or newer; this is {sys.version.split()[0]}")

LIMIT = 6000  # characters of the whole link
MARK = "Drafted by an agent; not yet read by a person."  # the mark of an agent's draft, the description's first line
MAX_TITLE = 256  # characters; the longest title this script lets through (a safeguard, not a figure from GitHub's pages)
MAX_FILE = 1_000_000  # bytes read from the description file; a longer text is over the limit anyway

OWNER = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?")
REPO = re.compile(r"[A-Za-z0-9._-]{1,100}")
BRANCH_CHARS = re.compile(r"[A-Za-z0-9._/+@-]+")  # ASCII only: a letter of another script can look like an ASCII one
PATH_SAFE = "/+@"  # kept as they are in the link's path; nothing else of a branch name needs encoding


class Refused(Exception):
    pass


def check_owner(value: str, option: str) -> str:
    if not OWNER.fullmatch(value):
        raise Refused(f"{option}: {value!r} is not a GitHub user or organisation name (letters, digits and `-`, at most 39)")
    return value


def check_repo(value: str, option: str) -> str:
    if not REPO.fullmatch(value) or value in (".", "..") or value.endswith(".git"):
        raise Refused(f"{option}: {value!r} is not a GitHub repository name (letters, digits, `.`, `_`, `-`, at most 100)")
    return value


def check_branch(value: str, option: str) -> str:
    bad = (not BRANCH_CHARS.fullmatch(value) or value == "@" or ".." in value or "//" in value or value.startswith(("-", "/"))
           or value.endswith(("/", ".")) or any(p.startswith(".") or p.endswith(".lock") for p in value.split("/")))
    if bad:
        raise Refused(f"{option}: {value!r} is not a branch name this link can carry (ASCII letters, digits, `.`, `_`, `-`, `/`, `+`, `@`; "
                      "no `..`, `//`, no `.` or `-` at the start, no `.lock` ending, as git's rules for ref names)")
    return value


# Letters and marks that draw nothing: Hangul fillers, braille blank, combining grapheme joiner, Khmer inherent vowels
BLANK = {0x3164, 0x115F, 0x1160, 0xFFA0, 0x2800, 0x034F, 0x17B4, 0x17B5,
         0x16FE4, 0x1D159, 0xFFFC, 0x1DA9B}  # also: Khitan filler, null notehead, object replacement, SignWriting fill


def not_shown(ch: str) -> bool:
    """A character the form does not show, by rule: allowed are visible characters, space, tab and line feed.

    Refused: categories Cc (but tab; the caller splits at line feeds), Cf, Cs, Co, Cn, Zl, Zp, every Zs but U+0020,
    the blank-looking letters of BLANK and the variation selectors (they can carry hidden bytes), so an emoji with
    a variation selector or a joiner is refused too.
    """
    o, cat = ord(ch), unicodedata.category(ch)
    if ch in "\t ":
        return False
    return (cat[0] == "C" or cat in ("Zl", "Zp", "Zs") or o in BLANK
            or 0xFE00 <= o <= 0xFE0F or 0xE0100 <= o <= 0xE01EF or 0x180B <= o <= 0x180F)


# A link reference definition without a target (`[//]: #`, `[x]: <>`, `[x]:`) is a comment: Markdown does not show it.
# Block quote and list markers may stand before it.
MD_COMMENT = re.compile(r"[ \t]{0,3}(?:(?:>|[-*+])[ \t]*)*\[[^\]]+\]:[ \t]*(?:<>|<#>|#(?=[\s\"'(]|$)|$)")
DEFINITION = re.compile(r"^[ \t]{0,3}\[([^\]\n]+)\]:[ \t]*<?([^\s>]*)", re.M)  # [label]: target
MD_LINK = re.compile(r"(?<!!)\[([^\]\n]+)\](?:\(\s*<?([^)\s>]*)|\[([^\]\n]*)\])?")  # inline, reference or shortcut
HTML_LINK = re.compile(r"<a\b[^>]*?\bhref\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>\"']+))[^>]*>(.*?)</a\s*>", re.I | re.S)
URL_LIKE = re.compile(r"(?:https?://|www\.)\S+|[\w-]+(?:\.[\w-]+)+(?:/\S*)?", re.I)  # a URL or a domain, as link text


def site(url: str) -> str:
    return re.sub(r"^(?:https?://)?(?:www\.)?", "", url.strip(), flags=re.I).rstrip("/").lower()


def notes(body: str) -> list[str]:
    """What shows differently from how it reads, or hides text until opened: not refused, noted for the person.

    `body` is the description as the form will show it, with the mark in front; a note's line counts that text.
    Patterns see the whole text, so a tag broken over lines and the reference style are found too.
    """
    found: dict[tuple[int, int], str] = {}

    def add(pos: int, rank: int, what: str) -> None:
        found[(body.count("\n", 0, pos) + 1, rank)] = what

    for m in re.finditer(r"<details(?=[\s>/]|$)", body, re.I):
        add(m.start(), 0, "holds <details>, which hides text until opened; open it in the form")
    for m in re.finditer(r"!\[[^\]\n]*\]|<img(?=[\s>/]|$)", body, re.I):
        add(m.start(), 1, "holds an image, which the form may not show; look at it")
    defs = {m.group(1).strip().lower(): m.group(2) for m in DEFINITION.finditer(body)}
    for m in MD_LINK.finditer(body):
        text, inline, label = m.group(1), m.group(2), m.group(3)
        if inline is not None:
            target = inline
        elif label is not None:
            target = defs.get((label or text).strip().lower())
        elif body[m.end():m.end() + 1] != ":":  # not the definition itself
            target = defs.get(text.strip().lower())
        else:
            target = None
        if target and URL_LIKE.fullmatch(text.strip()) and site(text) != site(target):
            add(m.start(), 2, "holds a link whose text is a URL other than its target; check the target")
    for m in HTML_LINK.finditer(body):
        target = m.group(1) or m.group(2) or m.group(3) or ""
        text = re.sub(r"<[^>]*>", "", m.group(4)).strip()
        if URL_LIKE.fullmatch(text) and site(text) != site(target):
            add(m.start(), 2, "holds a link whose text is a URL other than its target; check the target")
    return [f"Note: description, line {line}: {what}" for (line, _), what in sorted(found.items())]


def unseen(text: str, what: str) -> None:
    """Refuse an HTML comment or a character the form does not show; name the line of a description."""
    for n, line in enumerate(text.split("\n"), 1):
        where = f"{what}, line {n}" if what == "description" else what
        if "<!--" in line:
            raise Refused(f"{where}: holds an HTML comment (`<!--`), which the form may not show; remove it")
        if MD_COMMENT.match(line):
            raise Refused(f"{where}: holds a Markdown comment (a link reference definition without a target), which the form may not show; remove it")
        for ch in line:
            if not_shown(ch):
                name = unicodedata.name(ch, "no name")
                raise Refused(f"{where}: holds U+{ord(ch):04X} ({name}), a character the form does not show; remove it")


def read_description(path: str) -> str:
    try:
        if not stat.S_ISREG(os.stat(path).st_mode):  # follows a link; a FIFO would hang the read, a device never ends
            raise Refused(f"description file {path!r}: not a regular file")
        with open(path, "rb") as f:
            raw = f.read(MAX_FILE + 1)
    except OSError as e:
        raise Refused(f"description file {path!r}: cannot be read ({e.strerror})") from None
    if len(raw) > MAX_FILE:
        raise Refused(f"description file {path!r}: longer than {MAX_FILE} bytes, far over the link's limit of {LIMIT}")
    try:
        return raw.decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError:
        raise Refused(f"description file {path!r}: not UTF-8 text") from None


def build(base: str, base_branch: str, head_owner: str, head_branch: str, title: str, description: str) -> tuple[str, str, list[str]]:
    """The link, the head as `OWNER:BRANCH` and the notes for the person; raises Refused."""
    owner, sep, repo = base.partition("/")
    if not sep:
        raise Refused(f"--base: {base!r} is not OWNER/REPO")
    owner, repo = check_owner(owner, "--base"), check_repo(repo, "--base")
    base_branch = check_branch(base_branch, "--base-branch")
    head_owner = check_owner(head_owner, "--head-owner")
    head_branch = check_branch(head_branch, "--head-branch")
    if "\n" in title:
        raise Refused("title: holds a line break; a title is one line")
    if len(title) > MAX_TITLE:
        raise Refused(f"title: {len(title)} characters, over the limit of {MAX_TITLE}; shorten it")
    if "\t" in title:
        raise Refused("title: holds a tab, which the form shows as a gap; use a space")
    if "  " in title:
        raise Refused("title: holds two or more spaces in a row, which the form shows as one; use one")
    unseen(title, "title")
    unseen(description, "description")
    body = description.rstrip()
    if body != MARK and not body.startswith(MARK + "\n\n"):  # an empty line after it, or the next line joins its paragraph
        body = f"{MARK}\n\n{body}" if body else MARK
    head = f"{head_owner}:{head_branch}"
    link = (f"https://github.com/{owner}/{repo}/compare/{quote(base_branch, safe=PATH_SAFE)}...{head_owner}:{quote(head_branch, safe=PATH_SAFE)}"
            f"?quick_pull=1&title={quote_plus(title, safe='')}&body={quote_plus(body, safe='')}")
    if len(link) > LIMIT:
        raise Refused(f"the link is {len(link)} characters, over the limit of {LIMIT}; shorten the description "
                      "(the script does not) or hand it over another way")
    return link, head, notes(body)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="pr_link.py", description=__doc__.split("\n\n", 1)[0], epilog=__doc__.split("\n\n", 1)[1],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--base", required=True, metavar="OWNER/REPO", help="the repository the pull request goes to")
    p.add_argument("--base-branch", required=True, metavar="BRANCH", help="the branch it merges into")
    p.add_argument("--head-owner", required=True, metavar="OWNER", help="the owner of the fork that holds the branch")
    p.add_argument("--head-branch", required=True, metavar="BRANCH", help="the fork's branch with the changes; it must exist there for the form to open")
    p.add_argument("--title", required=True, help="the pull request's title, one line")
    p.add_argument("--description-file", required=True, metavar="FILE", help="UTF-8 text of the description (the mark is added)")
    a = p.parse_args(argv)
    try:
        link, head, noted = build(a.base, a.base_branch, a.head_owner, a.head_branch, a.title, read_description(a.description_file))
    except Refused as e:
        print(f"pr_link.py: no link: {e}", file=sys.stderr)
        return 1
    print("\n".join([link, f"Repository: {a.base}", f"Base: {a.base}:{a.base_branch}", f"Head: {head}", *noted]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
