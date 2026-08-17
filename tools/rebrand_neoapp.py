#!/usr/bin/env python3
"""Apply NeoApp branding to the built-in web UI and authentication emails.

Usage:
    python tools/rebrand_neoapp.py          # show the files that would change
    python tools/rebrand_neoapp.py --apply  # write the branding changes

The lowercase ``odoo`` name is intentionally left untouched: it is used by the
Python package, command-line tools, imports, and integration endpoints.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterator


ROOT = Path(__file__).resolve().parents[1]
BRANDING_FILES = (
    "addons/web/views/webclient_templates.xml",
    "addons/web/views/report_templates.xml",
    "addons/auth_signup/data/mail_template_data.xml",
    "addons/auth_signup/views/auth_signup_templates_email.xml",
)
REPLACEMENTS = (("ODOO", "NEOAPP"), ("Odoo", "NeoApp"))


def rebrand(content: str) -> str:
    for old, new in REPLACEMENTS:
        content = content.replace(old, new)
    return content


def candidate_files() -> Iterator[Path]:
    for filename in BRANDING_FILES:
        path = ROOT / filename
        if path.exists():
            yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write changes to disk")
    args = parser.parse_args()

    changed = []
    for path in candidate_files():
        try:
            original = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        updated = rebrand(original)
        if updated != original:
            changed.append(path.relative_to(ROOT))
            if args.apply:
                path.write_text(updated, encoding="utf-8", newline="")

    action = "Updated" if args.apply else "Would update"
    print(f"{action} {len(changed)} file(s).")
    for path in changed:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
