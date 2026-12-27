---
name: "review-before-handoff"
description: "Use before handing any pull request or code change to Baltha: run an independent, fresh-context review pass, fix what holds up, and report it in the handoff."
---

# Review before handoff

Team model: Builder (Claude) -> Reviewer -> Baltha approves. deepsec covers security; this pass covers "does it work, and is it what Baltha asked for?". It applies to every project and every PR, before Baltha is asked to look.

The reviewer is the same model family as the builder, so make it different on purpose.

## 1. Give the reviewer different eyes
- Fresh context: the reviewer sees only the diff, the repo, and Baltha's original request in Baltha's own words. Never pass it the builder's reasoning, summary or "this part is fine".
- Adversarial lens: tell it to assume at least one bug exists and to find it. Ask "how would this break in production?" and "what did the builder skip?".
- Intent check: compare the change to Baltha's words line by line. Flag anything missing, extra, or reinterpreted.
- Project rules: include the repo's CLAUDE.md / ADRs and the untitledfolderr.co principles (data sovereignty, consent, transparency).

## 2. Prefer evidence over reading
- Run the tests that cover the change. If none exist, add a minimal one for the main path.
- For UI, launch the app and take a screenshot of the changed screen.
- A finding backed by a failing test or a screenshot beats an opinion.

## 3. Scale effort to risk
- Small, low-risk change (copy, styling, docs): one quick pass (code-review at low).
- Normal feature: code-review at medium.
- Auth, payments, personal data, deletes, infra/deploy: code-review at high, and suggest a deepsec paid review (remind Baltha of the API key step first if it is still unset).

## 4. Verify, fix, report
- Re-check each finding before acting; drop the ones that do not hold up.
- Fix the real ones in the same branch.
- In the handoff message, add one line: what the review found and what was fixed, or "review found nothing". Keep unfixed doubts as questions for Baltha.

## 5. Learn
- When a bug slips past review and Baltha finds it, add a one-line lesson to project memory (review-lessons), and feed those lessons to future reviews in that project.