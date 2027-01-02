---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use for big or unclear work, when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases. Not for small changes or clear requests.
---

## In untitledfolderr.co work (read first)

These notes win over the rest of this skill.

- **Only for big or unclear work:** a new product, a new Folder, a flow with money or client data, or a plan Baltha asks to test. For a small change, a fix or a clear request, skip this skill and do the work.
- **Keep rounds short:** at most five questions, the ones that change the most first, in plain words without code terms. Carry the rest into the next round. Baltha often reads on a phone.
- **Look first:** check the repo, project memory and earlier decisions before asking. Look facts up yourself instead of sending a sub-agent.
- **Small choices are yours:** if it is easy to change later, pick the recommended answer and list it at the end as an assumption.
- **After the last round:** sum up what was agreed in a few lines and get one yes. If the next step is a screen, take the agreed brief to `refero-design`.

## The interview

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
