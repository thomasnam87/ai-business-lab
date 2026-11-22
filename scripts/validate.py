#!/usr/bin/env python3
"""Consistency checks for the repo scaffold (stdlib only).

Checks:
  1. All schemas/*.json and config.json parse.
  2. config pillars sum to 1.0 and every pillar has a label.
  3. Status enums in schemas match data/status-workflow.md.
  4. Pillar tables in strategy/content-pillars.md match config keys.

Usage: python3 scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def load(path):
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{path}: cannot parse ({exc})")
        return None


config = load("config.json")
schemas = {p.name: load(f"schemas/{p.name}") for p in sorted((ROOT / "schemas").glob("*.json"))}

# 2. pillars
if config:
    pillars = config.get("pillars", {})
    total = round(sum(pillars.values()), 6)
    if total != 1.0:
        errors.append(f"config.json: pillars sum to {total}, expected 1.0")
    missing = set(pillars) - set(config.get("pillar_labels", {}))
    if missing:
        errors.append(f"config.json: pillar_labels missing for {sorted(missing)}")

# 3. status enums vs workflow doc
workflow = (ROOT / "data/status-workflow.md").read_text(encoding="utf-8")
doc_statuses = set(re.findall(r"\b[A-Z]+(?:_[A-Z]+)*\b", workflow))
for name in ("content.json", "topic.json"):
    schema = schemas.get(name)
    if not schema:
        continue
    for status in schema["properties"]["status"]["enum"]:
        if status not in doc_statuses:
            errors.append(f"schemas/{name}: status {status} not documented in data/status-workflow.md")

# 4. pillar doc vs config
if config:
    doc = (ROOT / "strategy/content-pillars.md").read_text(encoding="utf-8")
    for key in config["pillars"]:
        if f"`{key}`" not in doc:
            errors.append(f"strategy/content-pillars.md: pillar key {key} not listed")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("OK: config, schemas and docs are consistent")
