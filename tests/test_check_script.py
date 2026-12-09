"""check.sh on a copy whose other parts are stand-ins: its arguments, --fast, the private-data part, the
runner's end marker, and git's hook variables (ledger 332; adapted from Werkstatt's tests of its check.sh)."""
import os
import shutil
import subprocess
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# A stand-in runner: it records its arguments, writes the end marker and ends
PASSES = ("import os, sys\nopen(os.path.join(os.path.dirname(__file__), 'args'), 'w').write(' '.join(sys.argv[1:]))\n"
          "os.write(int(sys.argv[sys.argv.index('--done-fd') + 1]), b'passed\\n')\n")


class CheckScript(unittest.TestCase):

    def check_with_runner(self, runner, *args, env=None, private_data=""):
        """Runs a copy of check.sh whose private-data part is private_data (a script; empty passes), whose tests
        part is runner (a script) and whose reports print nothing; returns the process and the runner's
        arguments."""
        with tempfile.TemporaryDirectory() as root:
            shutil.copy(os.path.join(REPO, "check.sh"), root)
            for folder, name, source in (("tools", "check_private_data.py", private_data), ("tools", "run_tests.py", runner),
                                         ("tests", "coverage.py", ""), ("tests", "avoid_words.py", "")):
                os.makedirs(os.path.join(root, folder), exist_ok=True)
                with open(os.path.join(root, folder, name), "w") as f:
                    f.write(source)
            subprocess.run(["git", "init", "-q", root], check=True)
            p = subprocess.run([os.path.join(root, "check.sh"), *args], capture_output=True, text=True,
                               timeout=60, check=False, env=env)
            args_file = os.path.join(root, "tools", "args")
            ran = open(args_file).read() if os.path.exists(args_file) else None
            return p, ran

    def test_the_whole_check_runs_every_test_module(self):
        p, ran = self.check_with_runner(PASSES)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("check.sh: all parts passed", p.stdout)
        self.assertNotIn("--leave-out", ran)

    def test_fast_leaves_out_the_runners_own_tests(self):
        p, ran = self.check_with_runner(PASSES, "--fast")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("--leave-out test_run_tests", ran)
        self.assertIn("check.sh: the fast parts passed", p.stdout)

    def test_wrong_or_too_many_arguments(self):
        for args in (("-v",), ("--fast", "--fast")):
            p, ran = self.check_with_runner(PASSES, *args)
            self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
            self.assertIn("Usage: ./check.sh [--fast]", p.stderr)
            self.assertIsNone(ran)

    def test_the_tests_end_without_the_marker(self):
        p, _ = self.check_with_runner("import os\nos._exit(0)\n")
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("check.sh: FAILED in the tests", p.stderr)
        self.assertNotIn("passed", p.stdout)

    def test_private_data_fails_the_check(self):
        p, ran = self.check_with_runner(PASSES, private_data="raise SystemExit(1)\n")
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertIn("check.sh: FAILED in the private-data check", p.stderr)
        self.assertIsNone(ran)

    def test_the_tests_do_not_get_the_git_dir_of_a_hook(self):
        # git hands a hook in a linked worktree GIT_DIR; tests that inherit it change that repository instead of
        # their scratch ones. check.sh run from a hook must clear it.
        runner = "import os, sys\nif 'GIT_DIR' in os.environ:\n    sys.exit('GIT_DIR inherited')\n" + PASSES
        with tempfile.TemporaryDirectory() as other:
            subprocess.run(["git", "init", "-q", other], check=True)
            p, _ = self.check_with_runner(runner, env={**os.environ, "GIT_DIR": os.path.join(other, ".git")})
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main()
