#!/bin/sh
# The repository's one check; it stops at the first failing part.
#   ./check.sh          everything (about 15 seconds on 16 processors): after a larger change that could have
#                       side effects, once before handing a branch over, and in CI on pull requests
#   ./check.sh --fast   everything but the tests of the test runner itself, whose deadline tests wait for the
#                       deadline (a few seconds); the pre-commit hook runs it on every commit
#                       (git config core.hooksPath .githooks switches the hooks on)
# The parts:
#   1. no private data in the files git tracks (tools/check_private_data.py)
#   2. the tests in tests/, in parallel (tools/run_tests.py): script tests on synthetic transcripts, the
#      hooks' tests and the lint of the skill texts, references and manifests
# Afterwards it lists the acceptance examples that no test covers and the glossary words to avoid in
# added lines (information, not failures). One test module: python3 -m unittest tests.test_lint
# tools/check_private_data.py and tools/run_tests.py are copies of Werkstatt's (ledger 332).
cd "$(dirname "$0")" || exit 1
# Run from a git hook, git's own variables (GIT_DIR, GIT_INDEX_FILE and others) would reach the tests, whose
# git commands in scratch folders would then change this repository.
# shellcheck disable=SC2046  # one variable name per word
unset $(git rev-parse --local-env-vars)

if [ "$#" -gt 1 ]; then
    echo "check.sh: one argument at most. Usage: ./check.sh [--fast]" >&2
    exit 2
fi
leave_out=
case "${1-}" in
    "") ;;
    --fast) leave_out="--leave-out test_run_tests" ;;
    *) echo "check.sh: unknown argument '$1'. Usage: ./check.sh [--fast]; one test module: python3 -m unittest tests.test_lint" >&2; exit 2 ;;
esac

echo "check.sh: private data"
python3 -I tools/check_private_data.py || {
    echo "check.sh: FAILED in the private-data check. Remove what it names; never weaken the check to make it pass." >&2
    exit 1
}

echo "check.sh: tests"
# After a run that passed, run_tests.py writes "passed" to descriptor 3 as its last act; $( ) captures
# only that, its other output goes to standard error. A test module that ends the process while it is
# imported can end it with status 0, but without the word.
# shellcheck disable=SC2086  # leave_out is empty or a list of words
if ! result=$(python3 -I tools/run_tests.py $leave_out --done-fd 3 3>&1 >&2) || [ "$result" != passed ]; then
    echo "check.sh: FAILED in the tests. Read the first failure above. If none is shown, the tests ended without tools/run_tests.py saying that they passed: look for a test module that exits while it is imported." >&2
    exit 1
fi

python3 tests/coverage.py
python3 tests/avoid_words.py
if [ -n "$leave_out" ]; then
    echo "check.sh: the fast parts passed; test_run_tests was left out; the whole ./check.sh runs it, before a branch is handed over"
else
    echo "check.sh: all parts passed"
fi
