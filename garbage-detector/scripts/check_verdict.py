#!/usr/bin/env python3
"""Check a garbage verdict against references/verdict.schema.json and its honesty rules.

Usage: python3 scripts/check_verdict.py verdict.json [more.json ...]
Exits 0 when every verdict passes, 1 when any fails, 2 on unreadable input.
"""
import json
import re
import sys
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[1] / "references" / "verdict.schema.json"
TYPES = {"object": dict, "array": list, "string": str}


def load_schema():
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def schema_errors(value, schema, path="$"):
    errors = []
    expected = schema.get("type")
    if expected and not isinstance(value, TYPES[expected]):
        return [f"{path}: expected {expected}"]
    if "enum" in schema and value not in schema["enum"]:
        return [f"{path}: {value!r} is not one of {schema['enum']}"]
    if isinstance(value, str) and len(value.strip()) < schema.get("minLength", 0):
        errors.append(f"{path}: must not be empty")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing {key}")
        for key, item in value.items():
            if key in props:
                errors += schema_errors(item, props[key], f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected field {key}")
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            errors += schema_errors(item, schema["items"], f"{path}[{i}]")
    return errors


STATED_VERDICT = re.compile(r"(\bnot\s+|n't\s+)?\b(garbage|flawed|sound)\b")


def stated_verdict(message):
    """The first verdict word in the message's first sentence, unless it is negated."""
    match = STATED_VERDICT.search(first_sentence(message).lower())
    return match.group(2) if match and not match.group(1) else None


def first_sentence(text):
    return re.split(r"(?<=[.!?])\s|\n", text.strip(), maxsplit=1)[0]


def rule_errors(v):
    errors = []
    verdict = v["verdict"]
    flaws, fixes = v["fatal_flaws"], v["fixable_issues"]
    if verdict == "garbage" and not flaws:
        errors.append("garbage verdict needs at least one fatal flaw with evidence")
    if verdict != "garbage" and flaws:
        errors.append(f"{verdict} verdict cannot list fatal flaws; call it garbage or move them to fixable_issues")
    if verdict == "flawed" and not fixes:
        errors.append("flawed verdict needs at least one fixable issue")
    if verdict in ("garbage", "flawed") and not v["way_forward"].strip():
        errors.append(f"{verdict} verdict needs a way forward")
    if stated_verdict(v["message"]) != verdict:
        errors.append(f"message must lead with '{verdict}' as its first verdict word")
    return errors


def check(verdict, schema=None):
    errors = schema_errors(verdict, schema or load_schema())
    return errors or rule_errors(verdict)


def main(argv):
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    schema = load_schema()
    failed = False
    for name in argv:
        try:
            data = json.loads(Path(name).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print(f"{name}: cannot read: {exc}", file=sys.stderr)
            return 2
        errors = check(data, schema)
        if errors:
            failed = True
            print(f"{name}: FAIL")
            for err in errors:
                print(f"  - {err}")
        else:
            print(f"{name}: ok ({data['verdict']})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
