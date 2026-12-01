# Bot Skills

Skills for Rakazo bots and Grok Bots. They use the same `SKILL.md` format as Claude Skills.

## Plugins here

- `rakazo`: Baltha's own bot skills. Today: `skill-scout`, the weekly SKILO round that opens the "SKILO #N" issue here.

## Shared from Claude Skills

Bots can import these Claude Skills plugins directly, because they work from text alone (no local scripts or Claude Code tools):

- `claude-skills/office-docs`: only `doc-coauthoring` and `internal-comms` work without scripts. The docx/pdf/pptx/xlsx skills need Python on the machine.
- `claude-skills/design`: `unslop`, `frontend-design`, `ckm-brand`, `ckm-banner-design` as writing and review guides.
- `claude-skills/builder`: `technical-writer`.

When a shared skill needs a bot-specific version, copy it into `bot-skills/rakazo/skills/` and change it there.

## Importing into Rakazo

Use "From GitHub" with a folder URL, for example `https://github.com/augustoschndr/untitled-skills/tree/main/bot-skills/rakazo`.

- Rakazo imports skills as instructions only. A skill inside a plugin folder may hold only text files (`.md`, `.txt`, `.json`, `.yaml`, `.csv`); a skill with scripts is skipped. Keep helper scripts outside the plugin, in `tools/`.
- Rakazo versions from before 30 Nov 2026 fail to preview any folder of this repo when its latest commit is very large (over about 500 KB of changes). Keep commits to `main` small, or update Rakazo.
