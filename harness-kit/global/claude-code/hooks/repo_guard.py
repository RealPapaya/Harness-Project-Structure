"""PreToolUse guard: block commands that already destroyed files in one repo.

Set REPO_MARK to a lower-case part of the repo folder name. The two checks are examples:
replace them with the commands that cost you data.

Reads the hook JSON on stdin. Exit 2 blocks the tool call and shows stderr to the agent.
Fails open: any error lets the command run, so a broken guard never stalls a session.
"""
import json
import re
import sys

REPO_MARK = "your-repo-folder-name"

GIT_STASH = re.compile(
    r"\bgit(?:\.exe)?(?:\s+(?:-[cC]\s+\S+|--[\w-]+(?:=\S+)?))*\s+stash\b(?!\s+(?:list|show)\b)"
)
PY = r"\b(?:py|python[\d.]*)(?:\.exe)?\b"
UNITTEST = re.compile(PY + r"[^;&|\n]*\s-m\s+unittest\b")
TEST_FILE = re.compile(PY + r"(?:\s+-\S+)*\s+\S*tests?[\\/]test_\w+\.py\b")

MSG_STASH = (
    "Blocked by repo_guard: `git stash` is forbidden in this repo: `stash -u` deletes ignored "
    "files in untracked folders. Need a clean tree? Use `git worktree add`. "
    "`git stash list` and `git stash show` are allowed."
)
MSG_TESTS = (
    "Blocked by repo_guard: run tests only through pytest (`python -m pytest <file>`). "
    "A unittest or direct test-file run skips tests/conftest.py, which isolates user data."
)


def strip_text(cmd):
    """Drop heredoc bodies and quoted strings: a commit message may name the command."""
    cmd = re.sub(r"<<-?\s*['\"]?(\w+)['\"]?.*?^\s*\1\s*$", " ", cmd, flags=re.S | re.M)
    cmd = re.sub(r"@'.*?^'@", " ", cmd, flags=re.S | re.M)
    cmd = re.sub(r'@".*?^"@', " ", cmd, flags=re.S | re.M)
    cmd = re.sub(r"'[^']*'", "''", cmd)
    cmd = re.sub(r'"(?:\\.|[^"\\])*"', '""', cmd)
    return cmd


def verdict(cwd, command):
    if REPO_MARK not in (cwd + " " + command).lower():
        return None
    bare = strip_text(command)
    if GIT_STASH.search(bare):
        return MSG_STASH
    if UNITTEST.search(bare) or TEST_FILE.search(bare):
        return MSG_TESTS
    return None


def main():
    try:
        data = json.load(sys.stdin)
        command = (data.get("tool_input") or {}).get("command") or ""
        msg = verdict(str(data.get("cwd") or ""), str(command))
    except Exception:
        return 0
    if msg:
        sys.stderr.write(msg + "\n")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
