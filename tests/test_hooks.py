"""The pre-push hook against a throwaway repository: what it must refuse and what it must let through."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parents[1] / ".githooks" / "pre-push"
PRE_COMMIT = Path(__file__).resolve().parents[1] / ".githooks" / "pre-commit"
ZERO = "0" * 40


class TestPreCommit(unittest.TestCase):
    """The pre-commit hook runs ./check.sh without git's hook variables (ledger 279)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.seen = Path(self.tmp.name) / "seen.txt"
        self.repo.mkdir()
        self.git("init", "-q")
        hooks = self.repo / ".githooks"
        hooks.mkdir()
        (hooks / "pre-commit").write_text(PRE_COMMIT.read_text())
        (hooks / "pre-commit").chmod(0o755)
        # A stand-in for check.sh that records the git variables it was given.
        (self.repo / "check.sh").write_text(f"#!/bin/sh\nenv | grep '^GIT_' > '{self.seen}'\nexit 0\n")
        (self.repo / "check.sh").chmod(0o755)
        self.git("config", "core.hooksPath", ".githooks")
        (self.repo / "f").write_text("a\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "first")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update({"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"})
        return subprocess.run(["git", *args], cwd=self.repo, env=env, capture_output=True, text=True, check=True).stdout.strip()

    def test_commit_all_gives_the_check_no_git_variables(self):
        (self.repo / "f").write_text("b\n")
        self.git("commit", "-q", "-a", "-m", "second")
        self.assertEqual(self.seen.read_text(), "")


class TestPrePush(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")
        self.deny("SECRETX")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        return subprocess.run(["git", *args], cwd=self.repo, env=env, capture_output=True, text=True, check=True).stdout.strip()

    def deny(self, text):
        (self.repo / ".git" / "info").mkdir(exist_ok=True)
        (self.repo / ".git" / "info" / "denylist").write_text("# comment\n" + text + "\n")

    def commit(self, content, message="change"):
        (self.repo / "f").write_text(content)
        self.git("add", "f")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def push(self, remote_sha=ZERO):
        head = self.git("rev-parse", "HEAD")
        r = subprocess.run(["sh", str(HOOK), "origin"], cwd=self.repo, input=f"refs/heads/x {head} refs/heads/x {remote_sha}\n", capture_output=True, text=True)
        self.stderr = r.stderr
        return r.returncode

    def published(self):
        sha = self.git("rev-parse", "HEAD")
        self.git("update-ref", "refs/remotes/origin/x", sha)
        return sha

    def test_added_line_refused(self):
        self.commit("hello SECRETX\n")
        self.assertEqual(self.push(), 1)
        self.assertIn("denylist line 2", self.stderr)
        self.assertNotIn("SECRETX", self.stderr)

    def test_a_token_is_refused_without_a_denylist(self):
        # Ledger 332: the general patterns of tools/check_private_data.py; put together at run time.
        (self.repo / ".git" / "info" / "denylist").unlink()
        token = "gh" + "p_" + "Z9" * 18
        self.commit(f"key = {token}\n")
        self.assertEqual(self.push(), 1)
        self.assertIn("GitHub token", self.stderr)
        self.assertNotIn(token, self.stderr)

    def test_a_push_with_nothing_new_passes(self):
        # git runs the hook with no lines on standard input when every ref is up to date
        self.commit("hello\n")
        r = subprocess.run(["sh", str(HOOK), "origin"], cwd=self.repo, input="", capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_new_branch_is_checked_from_where_the_remotes_branches_end(self):
        self.commit("hello SECRETX\n")
        self.published()
        self.commit("hello SECRETX\nharmless\n")
        self.assertEqual(self.push(), 0)

    def test_commit_message_body_refused(self):
        self.commit("hello\n", "harmless subject\n\nbody names SECRETX")
        self.assertEqual(self.push(), 1)

    def test_file_name_refused(self):
        (self.repo / "notes-SECRETX.md").write_text("harmless\n")
        self.git("add", "notes-SECRETX.md")
        self.git("commit", "-q", "-m", "harmless")
        self.assertEqual(self.push(), 1)

    def test_removing_a_badly_named_file_passes(self):
        (self.repo / "notes-SECRETX.md").write_text("harmless\n")
        self.git("add", "notes-SECRETX.md")
        self.git("commit", "-q", "-m", "old")
        base = self.published()
        self.git("rm", "-q", "notes-SECRETX.md")
        self.git("commit", "-q", "-m", "remove")
        self.assertEqual(self.push(base), 0)

    def test_invalid_pattern_refuses_instead_of_passing(self):
        self.deny("(unclosed")
        self.commit("hello\n")
        self.assertEqual(self.push(), 1)

    def test_removing_or_editing_near_a_public_line_passes(self):
        self.commit("keep\nold SECRETX line\nnext\n")
        base = self.published()
        self.commit("keep\ngeneralised\nnext\n")
        self.assertEqual(self.push(base), 0)
        self.commit("keep\ngeneralised\nnext changed\n")
        self.assertEqual(self.push(base), 0)

    def test_no_denylist_passes(self):
        (self.repo / ".git" / "info" / "denylist").unlink()
        self.commit("hello SECRETX\n")
        self.assertEqual(self.push(), 0)


class TestPrePushVersion(unittest.TestCase):
    """Ledger 222: a change under plugins/kaizen/ needs a new version before it reaches main."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.git("init", "-q")
        self.write("plugins/kaizen/.claude-plugin/plugin.json", '{\n  "name": "kaizen",\n  "version": "1.0.0"\n}\n')
        self.write("plugins/kaizen/skills/s/SKILL.md", "one\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "start")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    git = TestPrePush.git

    def write(self, path, text):
        (self.repo / path).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / path).write_text(text)

    def change(self, path, text):
        self.write(path, text)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", f"change {path}")

    def push(self, remote_ref, remote_sha=ZERO):
        head = self.git("rev-parse", "HEAD")
        return subprocess.run(["sh", str(HOOK), "origin"], cwd=self.repo,
                              input=f"refs/heads/x {head} {remote_ref} {remote_sha}\n", capture_output=True, text=True)

    def test_plugin_change_without_bump_refused_on_main_warned_elsewhere(self):
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        main = self.push("refs/heads/main")
        self.assertEqual(main.returncode, 1)
        self.assertIn("Push refused", main.stderr)
        branch = self.push("refs/heads/topic")
        self.assertEqual(branch.returncode, 0)
        self.assertIn("bump it", branch.stderr)

    def test_bumped_version_passes(self):
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.change("plugins/kaizen/.claude-plugin/plugin.json", '{\n  "name": "kaizen",\n  "version": "1.0.1"\n}\n')
        r = self.push("refs/heads/main")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_change_outside_the_plugin_needs_no_bump(self):
        self.change("design/notes.md", "notes\n")
        r = self.push("refs/heads/main")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_new_branch_from_upstreams_main_is_compared_with_it(self):
        # Hallway test, uellue-bot/skills#35: the fork's main lags behind upstream's, whose plugin changed without a
        # bump yet; a branch made from upstream's main that changes only the design was warned about the plugin.
        self.git("remote", "add", "upstream", "https://example.invalid/upstream.git")
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.git("update-ref", "refs/remotes/upstream/main", "HEAD")
        self.change("design/notes.md", "notes\n")
        r = self.push("refs/heads/topic")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_branch_pushed_again_is_compared_with_what_the_remote_has(self):
        # A branch made from another branch that changed the plugin: what the remote already has is not this push's.
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        pushed = self.git("rev-parse", "HEAD")
        self.change("design/notes.md", "notes\n")
        r = self.push("refs/heads/topic", pushed)
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        self.change("plugins/kaizen/skills/s/SKILL.md", "three\n")
        self.assertIn("bump it", self.push("refs/heads/topic", pushed).stderr)

    def test_a_new_version_followed_by_more_plugin_changes_passes(self):
        # Review of hook-hints, 1: the version counts against main, not against the branch's last push.
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.change("plugins/kaizen/.claude-plugin/plugin.json", '{\n  "name": "kaizen",\n  "version": "1.0.1"\n}\n')
        pushed = self.git("rev-parse", "HEAD")
        self.change("plugins/kaizen/skills/s/SKILL.md", "three\n")
        r = self.push("refs/heads/topic", pushed)
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_a_new_branch_from_a_pushed_branch_is_not_warned_about_its_commits(self):
        # Review of hook-hints, 2: branch A changed the plugin and is on the remote; B, made from A, changes the design.
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.git("update-ref", "refs/remotes/origin/a", "HEAD")
        self.change("design/notes.md", "notes\n")
        r = self.push("refs/heads/b")
        self.assertEqual((r.returncode, r.stderr), (0, ""))

    def test_an_upstream_never_fetched_falls_back_to_the_remotes_main(self):
        # Review of hook-hints, 3: the check was skipped silently.
        self.git("remote", "add", "upstream", "https://example.invalid/upstream.git")
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.assertIn("bump it", self.push("refs/heads/topic").stderr)

    def test_a_tag_push_warns_and_a_deletion_passes(self):
        self.change("plugins/kaizen/skills/s/SKILL.md", "two\n")
        self.git("tag", "-a", "-m", "tag", "t")
        tag = self.git("rev-parse", "t")
        r = subprocess.run(["sh", str(HOOK), "origin"], cwd=self.repo, input=f"refs/tags/t {tag} refs/tags/t {ZERO}\n",
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn("bump it", r.stderr)
        r = subprocess.run(["sh", str(HOOK), "origin"], cwd=self.repo, input=f"(delete) {ZERO} refs/heads/topic {tag}\n",
                           capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stderr), (0, ""))


if __name__ == "__main__":
    unittest.main()
