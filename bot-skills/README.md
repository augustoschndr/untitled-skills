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
