# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit Agent `model`). Alias entries in a panel list still count toward its fan-out.
# Token-frugal mapping that follows {{HOME}}\.agents\institution\dispatch.md: sonnet implements, opus only through the escalation ladder, panels kept to the smallest fan-out.
# defaults: 3
# budget: small (medium)
feature, refactoring: sonnet medium
bug-fix: sonnet medium
perf-issue: sonnet medium
hillclimb: sonnet medium
judgment and prose: sonnet high
arena runners: sonnet medium, haiku medium
arena cross-judge pool: inherit-parent
swarm workers: sonnet medium
interrogate reviewers: sonnet high
