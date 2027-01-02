# untitled-skills

Baltha's curated Claude Code skills library, set up as a plugin marketplace. One repo to curate, installable on the Mac, the VPS and in Claude cloud sessions.

## Sections

The library has two sections. They share one format (a `skills/<name>/SKILL.md` folder per skill), so a skill can live in one section and still be installed from the other.

| Section | Folder | Who runs it |
|---|---|---|
| **Claude Skills** | `claude-skills/` | Claude Code on the Mac, the VPS and in cloud sessions (installed through the marketplace below) |
| **Bot Skills** | `bot-skills/` | Rakazo bots and Grok Bots (imported "From GitHub") |

### Claude Skills

| Plugin | What it's for | Skills |
|---|---|---|
| `design` | Interfaces, brand and visuals | unslop, frontend-design, ui-ux-pro-max, ckm-design, ckm-brand, ckm-design-system, ckm-banner-design, ckm-slides, ckm-ui-styling, shadcn, migrate-radix-to-base, information-architecture, navigation-patterns, appllama-app-design, canvas-design, algorithmic-art, theme-factory, web-artifacts-builder, web-design-guidelines, responsive-strategy |
| `builder` | Building with Claude | skill-creator, mcp-builder, webapp-testing, claude-api, technical-writer, deepsec, ce-compound, grilling, grill-with-docs, domain-modeling, prototype, diagnosing-bugs |
| `office-docs` | Office files and writing | docx, pdf, pptx, xlsx, doc-coauthoring, internal-comms |
| `scroll-world` | Scroll-scrubbed landing pages (installed from upstream) | scroll-world |
| `threejs` | 3D on the web | threejs-fundamentals, -geometry, -materials, -lighting, -textures, -shaders, -animation, -loaders, -postprocessing, -interaction, -asset-pipeline, -react-three-fiber, -performance |
| `mengto` | Meng To's UI craft and video editing | no-ai-design-slop, audit-ai-design-slop, design-first-ui-prompting, refract-liquid-glass, moss-glass-controls, shade-glass-button-press, segmented-field-menu, tiktok-post, short-release, room-short-9x16, long-video-to-short, techniques-short, making-of-film, project-to-tutorial-film and 5 more |
| `taste-skill` | Company websites at a high taste bar (installed from upstream) | taste-skill, taste-copywriting |
| `impeccable` | Polish, audit and critique commands plus the anti-slop patterns (installed from upstream; its hooks run a small checker after file edits) | impeccable |
| `gsap-skills` | GSAP animation, official (installed from upstream) | gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-utils, gsap-react, gsap-frameworks, gsap-performance |
| `emil` | Emil Kowalski's motion and UI craft (installed from upstream) | animate, choreograph, gestures, review-animations, improve-animations, apple-design, break-ui, prototype and 14 more |
| `imagegen-skills` | Website comps and brand kits as images, then image-to-code (installed from upstream) | imagegen-frontend-web, image-to-code, brandkit |
| `ponytail` | Lazy senior dev mode: smallest complete change, YAGNI, tests for risky logic (installed from upstream) | ponytail, ponytail-review, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-task-to-pr, ponytail-help |
| `content` | Copy, organic social and content strategy | copywriting, copy-editing, social, content-strategy, marketing-psychology, launch, brag-slim, cinetic-studio |
| `short-form` | Short-form video: hooks, scripts, Reels and Shorts (installed from upstream) | viral-hooks, viral-short-form, viral-short-form-ideas, viral-instagram-reels, viral-youtube-shorts, viral-captions-and-ctas |
| `svelte` | Official Svelte 5 and SvelteKit skills (installed from upstream) | svelte-code-writer, svelte-core-bestpractices |
| `gamification` | Streaks, points and reward loops for habit apps | gamification-loops |
| `untitled` | Your own Claude skills | review-before-handoff, app-demo |

### Bot Skills

| Plugin | What it's for | Skills |
|---|---|---|
| `rakazo` | Your own bot skills | skill-scout (the weekly SKILO round) |

Shared skills: the Claude Skills plugins also carry the Grok Bot manifest, so a bot can import any of them. `bot-skills/README.md` lists which ones make sense for bots.

Where every skill came from, and its license, is in [CREDITS.md](CREDITS.md).

"Installed from upstream" plugins are not copied here: the marketplace points at the author's repo, so they update when the author updates them.

### Resources, not skills

- [MengTo/Skills](https://github.com/MengTo/Skills) (MIT): 280 skills. Only the `ui` and `video-editing` folders are copied into `mengto`; the rest (3D, games, illustration, media, Mac, procedural film, web design, workflow, Codex) stays upstream to keep the skill list sharp.
- [ThreeUI](https://threeui.com) ([MengTo/threeui](https://github.com/MengTo/threeui), MIT): a browsable library of 3D/WebGL UI components. It's an app, not a skill, so it is linked here to copy components from.

### Claude cloud threads

Claude cloud threads install every plugin in this marketplace (except office-docs, which Claude has built in) through the cloud environment's setup script, and refresh them on each new message, at most every 10 minutes. That script lives in the Claude environment settings, not in this repo. Nothing to install by hand.

## Install

### On your Mac (or any machine with Claude Code)

Inside Claude Code:

```
/plugin marketplace add augustoschndr/untitled-skills
/plugin install design@untitled-skills
/plugin install builder@untitled-skills
/plugin install office-docs@untitled-skills
/plugin install threejs@untitled-skills
/plugin install mengto@untitled-skills
/plugin install taste-skill@untitled-skills
/plugin install impeccable@untitled-skills
/plugin install gsap-skills@untitled-skills
/plugin install emil@untitled-skills
/plugin install imagegen-skills@untitled-skills
/plugin install ponytail@untitled-skills
/plugin install content@untitled-skills
/plugin install short-form@untitled-skills
/plugin install svelte@untitled-skills
/plugin install gamification@untitled-skills
/plugin install untitled@untitled-skills
```

`marketplace update` refreshes plugins you already have but does not install new ones: when a new plugin lands here, run its `/plugin install` once on each machine.

Or from a terminal:

```
claude plugin marketplace add augustoschndr/untitled-skills
claude plugin install design@untitled-skills
```

Skills are then available in every session. Call one directly with `/design:unslop`, or just describe the task and Claude picks the right skill.

To pull new versions later: `/plugin marketplace update untitled-skills`.

### On the VPS

Same commands, run as the user that runs Claude Code there (for example inside the Coolify container or over SSH):

```
claude plugin marketplace add augustoschndr/untitled-skills
claude plugin install design@untitled-skills builder@untitled-skills
```

### In a project repo (cloud sessions and anyone who clones it)

Add this to the repo's `.claude/settings.json`. Claude Code then offers the library to everyone who opens the repo, including cloud sessions:

```json
{
  "extraKnownMarketplaces": {
    "untitled-skills": {
      "source": { "source": "github", "repo": "augustoschndr/untitled-skills" }
    }
  },
  "enabledPlugins": {
    "design@untitled-skills": true,
    "builder@untitled-skills": true
  }
}
```

### In Rakazo and Grok Bots

Grok Skills use the same `SKILL.md` folder format. Every plugin, in both sections, carries a `.cursor-plugin/plugin.json` (the manifest Grok Bot's plugin store reads) pointing at its `skills/` folder. In Rakazo, import "From GitHub" with the plugin folder's URL, for example `https://github.com/augustoschndr/untitled-skills/tree/main/bot-skills/rakazo`, or a shared one such as `.../tree/main/claude-skills/office-docs`.

### On claude.ai

claude.ai doesn't install plugins. Upload a single skill instead: zip one skill folder (for example `claude-skills/design/skills/unslop`) and add it in Settings, Capabilities, Skills.

## Linked tools (install from their own marketplaces)

These ship code and update often, so they stay in their upstream repos instead of being copied here:

```
/plugin marketplace add thedotmack/claude-mem             # persistent memory across sessions
/plugin marketplace add headroomlabs-ai/headroom           # cut LLM input tokens
/plugin marketplace add kingbootoshi/cartographer          # map and document a codebase
```

Then `/plugin install <name>@<marketplace>` from the list each one shows. deepsec's own CLI and GitHub gate live in `vercel-labs/deepsec`. The `deepsec` skill here only teaches Claude how to run it.

## Adding a skill

The weekly skill scout (a Rakazo bot) opens an issue here for each good find, labelled `claude-skills` or `bot-skills`. Adding one works the same either way:

1. Pick the section: `claude-skills/` for Claude Code, `bot-skills/` for Rakazo and Grok Bots. Put it in `<section>/<plugin>/skills/<skill-name>/SKILL.md`. The folder name must match the `name:` in the SKILL.md frontmatter (lowercase letters, numbers and hyphens).
2. If it came from someone else, keep their `LICENSE` in the folder as `LICENSE.txt` and add a row to `CREDITS.md`.
3. Bump `version` in that plugin's `.claude-plugin/plugin.json`, so installs pick up the change.

Fork upstream repos only when you want to read or change them. A fork on its own doesn't make Claude load anything. Copy the skills you want to keep into this library.
