---
name: cli-ascii-logo
license: Apache-2.0
description: Generate a CLI ASCII-art logo/banner with box-drawing frames, █ block glyphs and ANSI 24-bit gradient colors, plus a runnable generator script and CLI integration code (Spec Kit-style startup banners).
---
# CLI ASCII Logo

## When to use this skill
Devin may invoke this automatically when the task matches the description above. It can also be invoked with `/cli-ascii-logo` or `@skills:cli-ascii-logo`.

## Bundled files
Paths such as `scripts/` and `examples/` are relative to the folder containing this SKILL.md (in a repo: `.agents/skills/cli-ascii-logo/`). Run scripts from there, e.g. `python3 .agents/skills/cli-ascii-logo/scripts/<script>`.

## Goals

- Generate an ASCII-art logo that prints directly in the terminal (with frame and gradient color)
- Produce copy-pastable output (plain text and ANSI-colored), plus a way to show it when the CLI starts
- Provide a runnable generator script: `scripts/generate_logo.py`

## Workflow

1. Clarify inputs
   - Name: e.g. `auto-cli`
   - Subtitle: e.g. `Command Line Interface`
   - Terminal width: default 80 (adjust for the project / CI output)
   - Style: bold block (`█`) / thin line (`#`/`*`) / no color
   - Frame: `╔═╗║ ║╚═╝` or plain text
   - Palette: cyan → purple (Spec Kit style), cyan → blue, orange → pink, etc.

2. Generate the result
   - Run the script directly (most reliable): see "Quick start" below
   - Or generate it in the target language (Node/Python/Go); the core steps are:
     - First build the monospace character art (a multi-line string)
     - Then add the frame
     - Then apply a per-character gradient (emit ANSI TrueColor sequences)

3. Integrate into the CLI
   - Print once at startup from the entry point (`main` / `bin` / `__main__`)
   - Support disabling color:
     - Respect `NO_COLOR=1`
     - Provide a `--no-color` flag
     - Off by default in CI (can be enabled if needed)

## Quick start (script)

Looks best in TrueColor terminals (macOS Terminal / iTerm2 / VS Code terminal).

```bash
python3 scripts/generate_logo.py --text auto-cli --subtitle "Command Line Interface"
```

Common options:

```bash
python3 scripts/generate_logo.py \
  --text auto-cli \
  --subtitle "Command Line Interface" \
  --width 46 \
  --palette spec-kit \
  --frame box
```

## Deliverables

- Plain text (no color): for README / logs / environments without ANSI support
- ANSI-colored text: for the CLI startup screen (offer a `--no-color` toggle)
- Recommended to also provide:
  - `banner.txt` (no color)
  - `banner.ansi.txt` (colored)
  - `renderBanner()` (prints the right variant for the environment in your CLI)

## Reference

- Palette and compatibility notes: [palettes.md](references/palettes.md)
