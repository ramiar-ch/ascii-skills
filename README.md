# ASCII skills for Devin

Devin-ready port of [full-stack-skills/ascii-skills](https://github.com/full-stack-skills/ascii-skills) (Apache-2.0, by PartMe.AI). 13 skills: banners/logos, box-flow diagrams, tables, mini charts, progress bars/spinners, terminal animations, image-to-ASCII, ANSI colorizing, MOTD banners, text-art templates.

## Install

**Devin (web/app sessions):** copy `.agents/` into the root of any repo connected to Devin and commit it. Devin indexes it automatically.

```bash
cp -r .agents /path/to/your/repo/
cd /path/to/your/repo && git add .agents && git commit -m "Add ASCII skills for Devin"
```

**Devin CLI (all projects, global):** copy the skill folders into `~/.config/devin/skills/`
(Windows: `%APPDATA%\devin\skills\`).

```bash
mkdir -p ~/.config/devin/skills && cp -r .agents/skills/* ~/.config/devin/skills/
```

## Use

Ask naturally ("print this data as an ASCII table") and Devin picks the skill, or call one directly:
`/ascii-table-renderer` or `@skills:ascii-table-renderer`.

## What changed from the original

- Moved from `skills/` to `.agents/skills/` (Devin's recommended path).
- Removed the "use ONLY when the exact skill name is mentioned" rule so Devin can auto-invoke. To restore explicit-only behaviour, regenerate with `python3 convert_to_devin.py <clone> <out> --explicit-only`, which adds Devin's `triggers: ["user"]`.
- Non-standard `dependencies:` frontmatter converted to the spec's `compatibility:` field.
- Stripped the identical generic boilerplate (Gotchas / 使用流程) appended to 12 skills, which was unrelated to ASCII art and just used context.
- Added a note on where bundled `scripts/` and `examples/` live.
- Dropped Codex-only `agents/openai.yaml` files.
- `cli-ascii-logo`: description and body translated from Chinese to English.
- Scripts and examples are unchanged.
