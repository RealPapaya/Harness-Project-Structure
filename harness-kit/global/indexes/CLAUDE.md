# Global instructions — thin index only
<!-- 中文摘要：這是薄索引，規則正本在 {{HOME}}\.agents\institution\。
     不要在此檔累積規則；要加規則就寫進正本，這裡最多加一行路由。 -->

The always-on rules are imported on the next line, so they are already in context:
@~/.agents/institution/core-rules.md

If the heading "# Core Rules — always load this file" is NOT in your context, the
import failed: Read `{{HOME}}\.agents\institution\core-rules.md` first.
`{{HOME}}\.agents\institution\INDEX.md` is the full map of on-demand files;
read it only when core-rules §4 does not name the file you need.

Follow the triggers (dispatch before delegating, coding-rules before writing
code, judgment before claiming done, maintenance before editing
instruction/memory files).

## Claude-Code-specific (this harness only)
- Subagents: the model for every Agent call follows core-rules §2 (never omit `model:`).
- Workflow hard stop: before any Workflow run, show the agent plan table
  (task / model / effort / reason) and wait for user approval. Do not run if
  any `agent()` omits model or effort. Do not use `opus` for search,
  bulk-read, batch edits, or read-back verification unless the user explicitly
  approves that specific agent.
- Memory: this harness auto-keeps per-project memory in
  `~/.claude/projects/<slug>/memory/`. Machine-global lessons must ALSO go to
  `{{HOME}}\.agents\institution\lessons.md`, with only a pointer left in the
  project MEMORY.md (see maintenance.md).
- `~/.claude/rules/*.md` load into every session: keep each file short. Personal
  output rules (reply language, reading aids) go there, not in this index.

## Rules for this file
- Routing only; hard cap 150 lines. If you are about to add a rule here, put it
  in the institution and reference it instead (maintenance.md §4).
