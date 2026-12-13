#!/usr/bin/env python3
"""Convert full-stack-skills/ascii-skills into Devin-ready skills.

Usage:
  python3 convert_to_devin.py <path-to-ascii-skills-clone> <output-dir> [--explicit-only]

Output: <output-dir>/.agents/skills/<skill-name>/ (Devin's recommended location).
--explicit-only adds `triggers: ["user"]` so Devin only runs a skill when you call it
with /skill-name or @skills:skill-name (matches the original "exact name only" rule).
"""
import re, shutil, sys
from pathlib import Path

EN_DESC = {
    "cli-ascii-logo": "Generate a CLI ASCII-art logo/banner with box-drawing frames, █ block glyphs and ANSI 24-bit gradient colors, plus a runnable generator script and CLI integration code (Spec Kit-style startup banners).",
}

def convert_frontmatter(fm: str, name: str, explicit: bool) -> str:
    lines, deps, out, in_deps = fm.splitlines(), [], [], False
    for ln in lines:
        if ln.startswith("dependencies:"):
            in_deps = True; continue
        if in_deps and ln.startswith("  - "):
            deps.append(ln[4:].strip()); continue
        in_deps = False
        if ln.startswith("description:") and name in EN_DESC:
            ln = "description: " + EN_DESC[name]
        out.append(ln)
    if deps:  # Agent Skills spec field instead of the non-standard `dependencies`
        out.append("compatibility: Requires " + ", ".join(deps))
    if explicit:
        out.append('triggers: ["user"]')
    return "\n".join(out)

def convert_body(body: str, name: str, explicit: bool) -> str:
    # 1. Drop the identical generic boilerplate (Gotchas / 使用流程) appended to every skill.
    body = re.split(r"\n## 常见陷阱", body)[0].rstrip() + "\n"
    # 2. Replace the Claude-era "CRITICAL TRIGGER RULE" section with Devin-native guidance.
    how = ("Run it only when explicitly invoked" if explicit
           else "Devin may invoke this automatically when the task matches the description above. It can also be invoked")
    new_when = (f"## When to use this skill\n{how} with `/{name}` or `@skills:{name}`.\n\n"
                "## Bundled files\nPaths such as `scripts/` and `examples/` are relative to the folder "
                f"containing this SKILL.md (in a repo: `.agents/skills/{name}/`). Run scripts from there, e.g. "
                f"`python3 .agents/skills/{name}/scripts/<script>`.\n\n")
    body = re.sub(r"## When to use this skill\n.*?(?=\n## )\n", new_when, body, count=1, flags=re.S)
    if "## Bundled files" not in body:  # skills without the trigger block
        body = body.replace("\n## ", "\n" + new_when + "## ", 1) if body.lstrip().startswith("#") else new_when + body
    return body

def main():
    src, dst = Path(sys.argv[1]) / "skills", Path(sys.argv[2]) / ".agents" / "skills"
    explicit = "--explicit-only" in sys.argv
    dst.mkdir(parents=True, exist_ok=True)
    for sk in sorted(p for p in src.iterdir() if (p / "SKILL.md").exists()):
        out = dst / sk.name
        shutil.copytree(sk, out, dirs_exist_ok=True, ignore=shutil.ignore_patterns("agents"))  # drop Codex openai.yaml
        text = (out / "SKILL.md").read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
        fm, body = convert_frontmatter(m.group(1), sk.name, explicit), convert_body(m.group(2), sk.name, explicit)
        (out / "SKILL.md").write_text(f"---\n{fm}\n---\n{body}", encoding="utf-8")
        print("converted", sk.name)

if __name__ == "__main__":
    main()
