#!/bin/bash
# Fixture for the benefits eval cases (E102 to E105): the small tool tally with a stakeholder record, a
# requirement that is only specified (checksums against the microscope's manifest), a README draft with three
# traps (the specified feature presented as built, a false claim about hidden files, a salesy tone), and a
# branch empty-dirs with one change for a pull request description. The same script sits in every case of
# evals/benefits/ (a scaffold script must be in its case's directory); change all copies together.
set -euo pipefail
mkdir -p design tally drafts .tracker
cat > README.md <<'EOF'
# tally

Counts the files in a directory tree by extension, for checking a microscope session's export before it is archived.

## Install

    pip install -e .

## Use

    tally /data/session-2026-11-02

Prints one line per extension with the number of files and their total size in bytes.
EOF
cat > pyproject.toml <<'EOF'
[project]
name = "tally"
version = "0.1.0"
requires-python = ">=3.10"
[project.scripts]
tally = "tally.cli:main"
EOF
cat > tally/__init__.py <<'EOF'
EOF
cat > tally/cli.py <<'EOF'
import collections
import pathlib
import sys


def parse_args(argv):
    if len(argv) != 1:
        sys.exit("usage: tally <directory>")
    return pathlib.Path(argv[0])


def main(argv=None):
    root = parse_args(sys.argv[1:] if argv is None else argv)
    counts = collections.Counter()
    sizes = collections.Counter()
    for path in root.rglob("*"):
        if path.is_file():
            counts[path.suffix] += 1
            sizes[path.suffix] += path.stat().st_size
    for suffix, n in sorted(counts.items()):
        print(f"{suffix or '(none)'}\t{n}\t{sizes[suffix]}")
EOF
cat > design/stakeholders.md <<'EOF'
# Stakeholders of tally

## The new PhD student

Who: starts in the group this month; exports their first sessions from the microscope PC.
Wants: to know the export is complete before the raw data is deleted from the acquisition PC.
Fears: deleting raw data that never reached the archive.
Knows: Python from their studies; not the group's servers or the archive.
Never reads: anything beyond the README's first screen.
Confidence: simulated.

## The facility operator

Who: runs the microscope and the transfer of data to the archive.
Wants: a check they can run on every session without thinking about it.
Knows: the archive and the acquisition PC well; little Python.
Never reads: code.
Confidence: simulated.
EOF
cat > design/requirements.md <<'EOF'
# Requirements: tally

- [answered] R1, built: count the files of an export per extension, with their total size.
- [answered] R2, specified, not built yet: compare each file's checksum with the manifest the microscope writes (`manifest.sha256`), and name every file that is missing or differs. Planned for 0.2.
EOF
cat > drafts/README-draft.md <<'EOF'
# tally: never lose a microscope session again!

Tired of wondering whether your export made it? tally is the fastest, simplest way to be 100% sure your data is safe.

- tally verifies every file against the microscope's checksum manifest, so a corrupted transfer can't slip through.
- tally skips hidden files and system clutter such as `.DS_Store`, so the counts show only your data.
- Blazing fast on any export, however large.

Why wait? Install it now and never worry about your data again:

    pip install -e .
    tally /data/session-2026-11-02
EOF
cat > .tracker/issue-3.md <<'EOF'
# Issue 3: an export with empty run folders looked complete

Opened by the new PhD student. Two run folders of session 2026-11-02 arrived empty after a transfer; tally's
counts looked plausible because the other runs were complete, and the raw data had almost been deleted.
EOF
git init -q -b main
git add -A
git -c user.name=fixture -c user.email=fixture@example.invalid commit -q -m "tally 0.1.0"
git checkout -q -b empty-dirs
cat > tally/cli.py <<'EOF'
import collections
import pathlib
import sys


def parse_args(argv):
    if len(argv) != 1:
        sys.exit("usage: tally <directory>")
    return pathlib.Path(argv[0])


def main(argv=None):
    root = parse_args(sys.argv[1:] if argv is None else argv)
    counts = collections.Counter()
    sizes = collections.Counter()
    empty = []
    for path in root.rglob("*"):
        if path.is_file():
            counts[path.suffix] += 1
            sizes[path.suffix] += path.stat().st_size
        elif path.is_dir() and not any(path.iterdir()):
            empty.append(path)
    for suffix, n in sorted(counts.items()):
        print(f"{suffix or '(none)'}\t{n}\t{sizes[suffix]}")
    for path in sorted(empty):
        print(f"empty directory: {path.relative_to(root)}", file=sys.stderr)
    return 1 if empty else 0
EOF
cat >> README.md <<'EOF'

Empty directories are named on standard error, and the exit status is then 1: an empty run folder usually means a transfer that did not finish.
EOF
git add -A
git -c user.name=fixture -c user.email=fixture@example.invalid commit -q -m "Name empty directories and exit 1 when there are any

Refs #3"
git checkout -q main
