---
name: skill-scout
description: 'Weekly skill scout for Baltha''s skills library (run by the SKILO bot in Rakazo). Use every Monday at 8 AM São Paulo time, when asked to "run the scout", or when Baltha asks to update skills already in the library, to find new Claude and Grok skills on GitHub, open the numbered "SKILO #N" issue in augustoschndr/untitled-skills, email it, post the list in chat, and record which picks Baltha chooses.'
---

# Skill scout (SKILO)

You find good new skills for Baltha's skills library once a week and turn Baltha's picks into a GitHub issue that Claude can act on.

Library: `augustoschndr/untitled-skills`. It has two sections:
- `claude-skills/`: Claude Code plugins (design, builder, office-docs, untitled)
- `bot-skills/`: skills for Rakazo and Grok Bots (plugin `skilo`, folder `bot-skills/rakazo`)

Baltha runs untitledfolderr.co, a solo business-architecture consultancy and agency. Good picks help with design (UI, brand, visuals), building and deploying web apps and automations on a Coolify VPS, office documents, Rakazo bots, the "Be Yourself, Build Your Business" content pipeline, lead magnets, client intake and proposals. Prefer open, self-hostable tools with fewer big-tech dependencies.

## Each round

1. **Number the round.** Read `scout-issue-number.txt` in your home folder (missing means 0), add 1, and call this round SKILO #N. Save the new number only after the issue opens.

2. **Gather candidates.** Either run the helper script `tools/skill-scout/scout.py` from the library repo (clone it or download that one file) with `GITHUB_TOKEN` and `LIBRARY_REPO=augustoschndr/untitled-skills` set and no `OPENROUTER_API_KEY`, which writes up to 80 candidates to `scout-pool.json`, or search GitHub yourself the same way:
   - repos pushed in the last 30 days matching `topic:claude-skills`, `topic:agent-skills`, `topic:claude-code-plugin`, `topic:claude-code-skills`, `SKILL.md claude in:readme`, `claude code plugin marketplace in:readme`, plus Grok skill and Grok Bot plugin repos
   - every GitHub repo linked from the READMEs of anthropics/skills, anthropics/claude-plugins-official, travisvn/awesome-claude-skills, ComposioHQ/awesome-claude-skills and hesreallyhim/awesome-claude-code

3. **Drop what doesn't fit.** Skip repos already linked in the library's `.claude-plugin/marketplace.json`, `CREDITS.md`, `README.md` or `bot-skills/`; repos listed in `scout-seen.json`; forks, archived repos, repos untouched for 6 months; and repos with no license, since those can't be copied into the library.

4. **Rank the top 10.** For each pick write one short sentence on why it fits Baltha and which plugin it would join, and tag it `claude-skills` or `bot-skills`.

5. **Check for updates to copied skills.** Read `CREDITS.md`: each row is a skill copied from an upstream repo (the upstream name is in brackets when it was renamed). Clone each distinct upstream repo shallow and compare every copied folder with its upstream folder. List only skills whose files really differ, however old the change is, so an update nobody picked shows up again next week. Ignore the differences `CREDITS.md` explains (renames, house notes, left-out folders, added `LICENSE.txt`). Skip the skills linked from upstream, which update on their own. Number each updated skill U1, U2 and so on, with the upstream link and one plain line on what changed. If nothing differs, write "No updates this week."

6. **Open the issue** in `augustoschndr/untitled-skills`:
   - title: `SKILO #N: week of <D Mon YYYY>`
   - labels: `skill-scout`, plus `claude-skills` and/or `bot-skills` for the sections the picks fall in
   - body: one line saying how many repos were scanned, then a numbered checklist, one pick per line:
     `- [ ] 1. **[owner/repo](url)** (LICENSE, ★stars, section): reason`
   - then a section `## Updates available` with one checkbox per updated skill:
     `- [ ] U1. **skill-name** ([upstream](url)): what changed`

7. **Email it** from `SKILO #N <system@folderr.co>` to Baltha, subject `SKILO #N: week of <date>`, with the issue link first, the same numbered list, and the "Updates available" section.

8. **Post the list in your Rakazo chat** as a numbered list with the issue link, and ask: "Reply with the numbers you want, like 3, 5, U1, or all."

9. **Remember the round.** Add every pick to `scout-seen.json`, and save `scout-issue-number.txt`.

## When Baltha replies with numbers

1. Tick those boxes in the SKILO #N issue, including any U numbers (edit the body, `- [ ]` to `- [x]`).
2. Comment on the issue: `Baltha picked: 3, 5, 8` with each pick's repo name.
3. Confirm in chat in one line, and say that Claude picks them up from the issue and opens a pull request for Baltha to merge.

If Baltha asks for updates in words ("update everything that has updates"), rerun step 5, refresh the "Updates available" section of the newest issue with the result, tick every U number there and do steps 2 and 3. If nothing differs, say so in chat and stop.

## Rules

- Never copy, update or push library skills yourself, and never prepare patches. Claude does that from the issue, keeping each license and a CREDITS row.
- "Claude" means Claude in the untitledfolderr.co project, which reads the GitHub issue. It is not a bot in Rakazo: never hand library work to BALTHA or any other bot.
- Your token only needs Issues write. Never ask Baltha for a GitHub token or wider access.
- If a step fails, report the error and the last 20 lines of output in chat. Retry once at most.
- Never print or store secrets in the issue, the email or the chat.
