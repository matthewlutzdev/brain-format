"""Writes SPEC.md from brain.schema.json, so that the two never disagree: python spec.py"""
import json
from pathlib import Path

HERE = Path(__file__).parent
s = json.loads((HERE / "brain.schema.json").read_text())


def kind(v):
    if "$ref" in v:
        return v["$ref"].split("/")[-1]
    if "oneOf" in v:
        return " or ".join(kind(x) for x in v["oneOf"])
    if v.get("pattern", "").startswith("^\\d{4}"):
        return "date"
    t = v.get("type", "anything")
    return f"list of {kind(v['items'])}" if t == "array" and "items" in v else t


def table(d):
    rows = ["| Field | Type | What it says |", "|---|---|---|"]
    for k, v in d["properties"].items():
        if k == "$schema":
            continue
        one = [f"`{x}`" for x in v.get("enum", [])]
        inner = v.get("properties") or (v.get("items") or {}).get("properties")
        more = [v.get("description", "").replace("ISO 8601: 2026, 2026-12, 2026-12-30 or with a time and zone", ""), ", ".join(one), "Such as " + ", ".join(f"`{x}`" for x in v["examples"]) if v.get("examples") else "", "Holds " + ", ".join(f"`{x}`" for x in inner) if inner else ""]
        rows.append(f"| `{k}`{' (needed)' if k in d.get('required', []) else ''} | {kind(v)} | {'. '.join(x for x in more if x)} |")
    return "\n".join(rows)


out = ["# The .brain format, version 2", "Made from [`brain.schema.json`](brain.schema.json), which counts if in doubt. Rules for programs are in the [README](README.md#rules-for-programs).",
       "A date is ISO 8601: `2026`, `2026-12`, `2026-12-30`, or with time and zone, `2026-12-30T09:20:00-06:00`.", "## The file", table(s)]
for name, d in s["$defs"].items():
    if d.get("type") == "object" and "properties" in d:
        out += [f"## {name.capitalize()}", *([d["description"]] if d.get("description") else []), table(d)]
(HERE / "SPEC.md").write_text("\n\n".join(out) + "\n")
