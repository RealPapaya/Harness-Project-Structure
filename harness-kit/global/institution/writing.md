# Writing Rules — text that speaks for Morris
<!-- 中文摘要：代表使用者發言的文字（報告、信件、履歷、作品集、對外貼文，以及以他名義公開的
     README / PR 說明）的寫作規則。程式註解、內部筆記、跟 agent 的對話不適用。
     核心：有用、清楚、是你自己的。AI 可以幫忙找主張、查資料、改稿，但讀者是誰、
     主張是什麼、親身的數字和經驗只能由使用者提供，agent 不准編。
     整理自 Addy Osmani 2026 年談「用 AI 寫作」的貼文（使用者提供全文，2026-12-11），非逐字照抄。 -->

Scope: text that speaks for Morris — anything other people will read as his
words: reports, emails and letters, resume, portfolio pages, LinkedIn/blog
posts, and README files or PR descriptions published under his name.
Does NOT apply to code comments (coding-rules.md), internal notes, task briefs
for models (templates.md), or conversation with agents.

Source: distilled and paraphrased from Addy Osmani's post on writing in the age
of agents (full text supplied by the user, 2026-12-11). His thesis: good writing
is useful, clear, and yours — and only "yours" is out of reach for a model.

## §0. Before drafting
Polish is cheap; any model can make a draft more formal or simpler in a minute.
What a model cannot supply is who the piece is for, what the writer believes,
and the writer's own numbers, mistakes and stories. Without those, sentences are
fluent and empty. The agent's job is to extract and arrange the user's material,
never to invent it.

W0. Have all four before writing. Missing any → ask (judgment.md §Ask),
do not fill the gap with generic text:
- Reader: one specific person or group, what they already know, what they lack.
- Claim: one sentence that someone could reasonably disagree with.
- Own evidence: a measurement, anecdote, failure, or change of mind only this
  writer has.
- Exit: the one thought the reader should leave with (one, not five).

✔ "Reader: hiring manager for an FDE role, knows LLM tooling, not firmware.
  Claim: BIOS validation is where an agent closed loop pays off most, because a
  manual build-flash-test cycle costs [TODO: user's measured minutes]. Evidence:
  user's before/after cycle counts."
✘ "Write a README for BIOSAssistant highlighting its features." — no reader, no
  claim; it invites a feature list that any project could have.

## §Useful
U1. Write for one reader you can picture. Writing for everyone softens every
    choice: too basic for experts, too dense for newcomers.
U2. Write into the gap. List what the reader already believes (correct, stale,
    wrong) and what they need. The piece lives between the two. First drafts of
    technical text usually jump from question to answer and skip this.
U3. One claim, stated in a sentence, near the top. A subject lets you drift
    through everything you know; a claim forces you to persuade.
U4. Copy-paste test, per paragraph: "Could this be pasted into someone else's
    piece on the same topic?" Yes → it is filler. Cut it, or replace it with the
    unique part (your number, story, counterargument, change of mind).
U5. Length follows the insight. A short good piece beats a long dull one. Delete
    intros that don't introduce and conclusions that don't conclude.
If the whole draft fails U4, it is a content problem, not a wording problem —
go back to W0 instead of polishing.

## §Clear
C1. Specific beats general. Be verifiable even if you might be wrong. Cite the
    source, or say it is your opinion. Never "studies show" / "experts agree".
C2. Name the actor. "I slipped the release because I underestimated the
    migration", not "the release slipped". No identifiable actor → use "you".
C3. Plain words, one idea per sentence. Ornate prose usually means the writer
    has not finished thinking.
C4. No decorative metaphor ("connective tissue", "load-bearing assumption") and
    no importance adjectives ("crucial", "pivotal", "transformative"). Say what
    happens; let the reader judge how important it is.
C5. Cut test: mark every passage you suspect is extra. If the piece still works
    without it, delete it.
C6. Hedges: remove nervous ones, keep genuine uncertainty. Stripping every
    "probably" / "I think" makes text read as written by no one.

## §AI patterns — check every draft, remove on sight
P1. Two fragments side by side posing as an argument ("The benchmark is
    saturated. The model still fails in production."). Test: wedge in
    because / although / so. If you must invent the relation, there is none —
    cut. If one fits, write it ("Although the benchmark is saturated, ...").
P2. "It's not X, it's Y."
P3. Reflexive lists of three.
P4. Generic claims anyone could have made (fails U4).
P5. Headings carrying all the structure — a list dressed as an essay.
P6. Summary endings, a hunt for a quotable last line, vague optimism.
P7. (Extension for zh-Hant text, not from the source) 「不是…而是…」、
    「不僅…更…」、三項排比，以及「打造」「賦能」「助力」「關鍵」「至關重要」
    這類空泛詞。

## §Yours
Y1. Take a position. Playing both sides reads as evasion. State your bias and
    open doubts, then give the best counterargument or concede the point.
Y2. Write the way you would say it to a peer over lunch: first person,
    contractions, starting a sentence with "but" are fine. Don't perform —
    no false erudition, false humility, or staged roughness.
Y3. The agent NEVER fabricates the user's experience: no invented numbers,
    anecdotes, opinions, or results. Put a visible placeholder such as
    `[TODO: your measured build time]` and list every placeholder in the report.

## §Structure
S1. The first sentence exists to make the second one read. Open with a fact, a
    number, a scene, a claim, or a pointed question — never a definition or a
    statement of what the piece will do.
S2. Each paragraph answers the previous one or sets up the next. Check: hide
    the rest and try to predict the next step.
S3. End when the thought is complete: return to a concrete point, say what
    still matters, stop. Abrupt beats corny.

## §Revise
R1. Rewriting is reorganizing: move the third paragraph to the top, delete the
    proudest part, dig out the real sentence buried in the draft. Smoothing a
    rough, real sentence into a bland one is not rewriting.
R2. After cutting, put back the life (a quip, an image) if trimming left it cold.
R3. Read it aloud (or ask the user to). A stumble marks a bad sentence. Watch for
    three sentences in a row with the same shape.

## §How the agent helps
- Good uses: questioning the user until their position is clear; research and
  synthesis; narrowing a topic into an arguable claim; a scaffold to beat the
  blank page; adversarial edit against this file; technical review.
- When the user already knows what to say, suggest they write it or dictate it
  by voice, then clean it up. That is often faster than generating a draft and
  pulling the AI patterns back out.
- After full generation, an AI-text detector (the source author uses Pangram)
  is a guide, not the goal. It tends to reward personal stories; chase the
  stories, not the score.
- Review mode: report `paragraph N — rule id — suggested fix`. Do not silently
  rewrite the whole piece.

## §Done check (writing)
Hand over only when all hold (judgment.md §Done still applies):
- [ ] Reader and claim each fit in one line.
- [ ] Every paragraph passes U4.
- [ ] No P1–P7 pattern left.
- [ ] Every number and anecdote came from the user or a cited source;
      all placeholders listed in the report.
- [ ] Read-aloud pass done.

## Keeping this current
Reviewed 2026-12-11. Model writing changes fast. When the user brings new
writing guidance, propose additions here with source and date; edits follow
maintenance.md §1 and must be mirrored per §6.
