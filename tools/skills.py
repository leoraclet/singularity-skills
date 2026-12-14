#!/usr/bin/env python3
"""Validate, index, and install the skills in this repository. Stdlib only.

  python3 tools/skills.py validate          # check every SKILL.md against the contract
  python3 tools/skills.py index             # regenerate INDEX.md and index.json
  python3 tools/skills.py install DEST [--only a,b] [--category c] [--copy]
                                            # flat-install into e.g. ~/.claude/skills
  python3 tools/skills.py test              # self-check of the parser/validator
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# portable set: claude.ai / Skills API reject other keys (Claude Code-only keys break uploads)
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "compatibility", "metadata"}
MAX_DESC = 1024
FR_MARK = "Mots-clés FR"
MAX_BODY_LINES = 500  # Anthropic guidance: keep SKILL.md under ~500 lines; push detail to references


def parse_frontmatter(text):
    """Parse flat `key: value` YAML frontmatter. Returns (meta, body) or raises ValueError."""
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter opening '---'")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("missing frontmatter closing '---'")
    meta = {}
    for ln, line in enumerate(text[4:end].splitlines(), 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0].isspace() or ":" not in line:
            raise ValueError(f"frontmatter line {ln}: only flat 'key: value' pairs are supported")
        key, val = line.split(":", 1)
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        meta[key.strip()] = val
    return meta, text[end + 4:].lstrip("\n")


def load_skills():
    out = []
    for md in sorted(SKILLS.glob("*/*/SKILL.md")):
        out.append((md, md.parent.parent.name, md.read_text(encoding="utf-8")))
    return out


def check(md, category, text):
    errs = []
    try:
        meta, body = parse_frontmatter(text)
    except ValueError as e:
        return [str(e)], None
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not NAME_RE.match(name) or len(name) > 64:
        errs.append(f"name {name!r} must be lowercase-hyphenated, <=64 chars")
    if "anthropic" in name or "claude" in name or "--" in name:
        errs.append(f"name {name!r} uses a reserved word or '--'")
    if "<" in desc or ">" in desc:
        errs.append("description must not contain XML/angle brackets")
    if name != md.parent.name:
        errs.append(f"name {name!r} must equal folder name {md.parent.name!r}")
    if not desc:
        errs.append("description is required")
    elif len(desc) > MAX_DESC:
        errs.append(f"description is {len(desc)} chars (max {MAX_DESC})")
    elif "use when" not in desc.lower():
        errs.append("description must say when to use the skill ('Use when ...')")
    if ": " in desc or " #" in desc:
        errs.append("description must stay a valid plain YAML scalar (no ': ' or ' #')")
    if FR_MARK not in desc:
        errs.append(f"description must end with French triggers ('{FR_MARK} — term, term, ...')")
    for k in set(meta) - ALLOWED_KEYS:
        errs.append(f"unknown frontmatter key {k!r}")
    for ref in md.parent.rglob("*.md"):
        if ref.name != "SKILL.md" and ref.read_text(encoding="utf-8").count("\n") > 100 \
                and "## Contents" not in ref.read_text(encoding="utf-8"):
            errs.append(f"{ref.name} is >100 lines and needs a '## Contents' section")
    lines = body.count("\n") + 1
    if lines > MAX_BODY_LINES:
        errs.append(f"body is {lines} lines (max {MAX_BODY_LINES}); move detail to references/")
    # every relative link in the skill must resolve
    for target in re.findall(r"\]\(([^)#\s]+)\)", body):
        if not re.match(r"^[a-z]+:", target) and not (md.parent / target).exists():
            errs.append(f"broken link {target!r}")
    return errs, {
        "name": name,
        "category": category,
        "description": desc,
        "path": str(md.parent.relative_to(ROOT)),
        "lines": lines,
        "approx_tokens": len(text) // 4,
        "references": sorted(str(p.relative_to(md.parent)) for p in md.parent.rglob("*")
                             if p.is_file() and p.name != "SKILL.md"),
    }


def validate():
    entries, bad, seen = [], 0, {}
    for md, cat, text in load_skills():
        errs, entry = check(md, cat, text)
        if entry:
            if entry["name"] in seen:
                errs.append(f"duplicate name, also in {seen[entry['name']]}")
            seen[entry["name"]] = entry["path"]
            entries.append(entry)
        for e in errs:
            print(f"FAIL {md.relative_to(ROOT)}: {e}")
        bad += bool(errs)
    print(f"{len(entries)} skills, {bad} with errors")
    return entries, bad


def index():
    entries, bad = validate()
    if bad:
        sys.exit(1)
    cats = json.loads((SKILLS / "categories.json").read_text())
    (ROOT / "index.json").write_text(json.dumps(entries, indent=1) + "\n")
    out = ["# Skill Index", "",
           "Generated by `python3 tools/skills.py index`. Do not edit by hand.", "",
           "Load a skill by reading its `SKILL.md`; open files under `references/` only when the "
           "skill points you to them. `~tok` is the approximate SKILL.md cost.", ""]
    for cat in sorted({e["category"] for e in entries}):
        out += [f"## {cats.get(cat, cat)}", "", "| Skill | Use when | ~tok |", "|---|---|---|"]
        for e in (x for x in entries if x["category"] == cat):
            d = e["description"].replace("|", "\\|")
            out.append(f"| [{e['name']}]({e['path']}/SKILL.md) | {d} | {e['approx_tokens']} |")
        out.append("")
    (ROOT / "INDEX.md").write_text("\n".join(out))
    print(f"wrote INDEX.md and index.json ({len(entries)} skills)")


def install(args):
    if not args:
        sys.exit("usage: install DEST [--only a,b] [--category c] [--copy]")
    dest, only, cat, copy = Path(os.path.expanduser(args[0])), None, None, "--copy" in args
    if "--only" in args:
        only = set(args[args.index("--only") + 1].split(","))
    if "--category" in args:
        cat = args[args.index("--category") + 1]
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for md, c, _ in load_skills():
        src, name = md.parent, md.parent.name
        if (only and name not in only) or (cat and c != cat):
            continue
        tgt = dest / name
        if tgt.is_symlink():
            tgt.unlink()
        elif tgt.exists():
            print(f"skip {name}: {tgt} exists and is not a symlink")  # never clobber user files
            continue
        shutil.copytree(src, tgt) if copy else tgt.symlink_to(src, target_is_directory=True)
        n += 1
    print(f"installed {n} skills into {dest}")


def test():
    meta, body = parse_frontmatter('---\nname: a-b\ndescription: "x: y. Use when z"\n---\nbody\n')
    assert meta == {"name": "a-b", "description": "x: y. Use when z"} and body == "body\n"
    for bad in ["no fm", "---\nname: a\n", "---\n  nested: x\n---\n"]:
        try:
            parse_frontmatter(bad)
            raise AssertionError(bad)
        except ValueError:
            pass
    assert NAME_RE.match("embedded-c") and not NAME_RE.match("Embedded_C")
    md = ROOT / "x" / "a-b" / "SKILL.md"
    ok = "---\nname: a-b\ndescription: Does x. Use when y. Mots-clés FR — x, y\n---\n"
    assert not [e for e in check(md, "c", ok)[0] if "French" in e or "YAML" in e]
    bad = "---\nname: a-b\ndescription: Does x. Use when y\n---\n"
    assert any("French" in e for e in check(md, "c", bad)[0])
    print("ok")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if cmd == "validate":
        sys.exit(1 if validate()[1] else 0)
    elif cmd == "index":
        index()
    elif cmd == "install":
        install(sys.argv[2:])
    elif cmd == "test":
        test()
    else:
        sys.exit(__doc__)
