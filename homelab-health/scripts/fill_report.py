#!/usr/bin/env python3
"""Fill the homelab health page template with one run's data.

Usage: fill_report.py data.json out.html [template.html]

Reads the run's data (the JSON shape described in SKILL.md), checks the
fields the page needs, and writes a copy of the template with that JSON
in its data block. Standard library only.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_TEMPLATE = HERE.parent / "references" / "report-template.html"
REQUIRED = ["read_at", "level", "verdict", "figure", "attention", "apps", "services", "sources"]
LEVELS = {"healthy", "attention", "down"}
OPEN = '<script type="application/json" id="data">'
CLOSE = "</script>"


def main(argv):
    if len(argv) not in (3, 4):
        sys.exit(__doc__.strip().splitlines()[2])
    data = json.loads(pathlib.Path(argv[1]).read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if k not in data]
    if missing:
        sys.exit("missing fields: " + ", ".join(missing))
    if data["level"] not in LEVELS:
        sys.exit("level must be one of: " + ", ".join(sorted(LEVELS)))
    template = pathlib.Path(argv[3]) if len(argv) == 4 else DEFAULT_TEMPLATE
    page = template.read_text(encoding="utf-8")
    start = page.index(OPEN) + len(OPEN)
    end = page.index(CLOSE, start)
    # Escape "<" so no value in the data can close the script tag early.
    blob = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    pathlib.Path(argv[2]).write_text(page[:start] + "\n" + blob + "\n" + page[end:], encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv)
