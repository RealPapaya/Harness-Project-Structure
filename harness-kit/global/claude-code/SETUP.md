# Claude Code extras — an optional layer on top of the institution
<!-- 中文摘要：Claude Code 專屬的加值層：常駐規則檔、擋危險指令的 hook、兩個外掛、省 token 與磁碟的設定。
     制度正本不依賴這一層；不裝也能運作。 -->

State on 2026-12-11. Claude Code is the only active harness, and these pieces exist
only there. The institution works without them. Install each part you want; every
part is independent.

## 1. What loads into every session

Each new session pays for these before the first message, so keep them small.

| Piece | Where | Size on the reference machine |
|---|---|---|
| Thin index | `~/.claude/CLAUDE.md` (template: `..\indexes\CLAUDE.md`) | about 2 KB |
| `core-rules.md` | imported by the index: `@~/.agents/institution/core-rules.md` | about 7 KB |
| Rules files | `~/.claude/rules/*.md` | under 2 KB each |

- The import replaces a "READ FIRST" step: the file arrives with the index and costs no
  tool call. The index keeps one fallback sentence that tells the agent to Read
  `core-rules.md` when its heading is not in context.
- `INDEX.md` and every other institution file are read on demand.
- A rules file without `paths:` frontmatter loads at session start; one with `paths:`
  loads only when a matching file is touched.
- Personal output rules (reply language, reading aids) belong in a rules file. Write
  the short rule list there and leave the long skill text out of the session.

## 2. Rules file shipped here

`rules\pstack-models.md` maps each pstack role (section 4) to a model and an effort.
Copy it to `~/.claude/rules/` and replace `{{HOME}}`. It follows `dispatch.md`: sonnet
implements, opus runs only through the escalation ladder, review panels use the
smallest fan-out, and no cross-vendor judge runs. Re-run `/pstack:setup-pstack` to
change it.

## 3. Hook: block a command that already destroyed files

A rule kept only in text is skipped under momentum. `hooks\repo_guard.py` is a
`PreToolUse` hook that refuses the command itself.

1. Copy it to `~/.claude/hooks/` and set `REPO_MARK` to a lower-case part of the
   repo's folder name. The guard acts only when the working directory or the command
   contains that text, so worktrees of the repo are covered.
2. Keep, change or replace the two example checks: `git stash` (the `-u` form deletes
   ignored files in untracked folders) and a test run that bypasses pytest.
3. Add this to `~/.claude/settings.json`:

```json
"hooks": {
  "PreToolUse": [
    {
      "matcher": "Bash|PowerShell",
      "hooks": [
        { "type": "command", "command": "py -3.11 -I \"{{HOME}}/.claude/hooks/repo_guard.py\"", "timeout": 10 }
      ]
    }
  ]
}
```

The script strips quoted strings and heredoc bodies before matching, so a commit
message that names the command passes. It exits 0 on any error: a broken guard never
stalls an unattended session. ACCEPTANCE: in the guarded repo, a harmless form of a
blocked command (for example `py -m unittest --help`) is refused with the guard's
message, and `git stash list` runs.

## 4. Plugins

```
claude plugin marketplace add cursor/plugins
claude plugin install pstack@cursor-plugins
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```

- Updates: run `/plugin`, open Marketplaces, and enable auto-update for `cursor-plugins`
  and `heydamir`. Claude Code leaves it off for third-party marketplaces. By hand:
  `claude plugin update pstack@cursor-plugins`.
- pstack is invoked as `/pstack:<name>`; the entry point is `/pstack:poteto-mode`.
  Its skills use Cursor names, and the plugin's `docs/harness/claude-code.md` maps them.
- Idle cost is small: in pstack 0.15.51 only one of 60 skills is model-invocable, so
  one description loads per session. unslop adds one description.
- pstack's own defaults send delegates to opus at xhigh and run three-model panels.
  Install the rules file from section 2 before the first run when tokens are scarce.
- The PR playbooks, `watch-pr` and `/statechart` need `gh`, `bun` and `java`.
- A project's own instruction file wins over a pstack step.

## 5. Settings that save tokens and disk

In `~/.claude/settings.json`:

- `modelSettings.<model-id>.autoCompactWindow`: `400000` for the session model. At
  `1000000` a long session resends up to a million tokens of context on every turn.
- `cleanupPeriodDays`: `30`. It removes old transcripts and never the memory files in
  `~/.claude/projects/<slug>/memory/`.

In each project:

- Keep `MEMORY.md` an index of one line per memory. When it grows, move old lines
  verbatim into an archive file in the same folder and leave one pointer line.
- Next to any pointer to a very large document, say that it is grepped and never read
  whole.
