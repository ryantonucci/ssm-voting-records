#!/usr/bin/env python3
"""Mover/seconder clean-up: blanks and misspelled titles, never surnames."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from minutes_parser import clean_name  # noqa: E402

CASES = {
    "________________": None,  # December 7, 2026 agenda, item 7.22
    "Counicllor S. Pagnucco": "Councillor S. Pagnucco",  # same agenda, item 9.3
    "Councilor M. Bruni": "Councillor M. Bruni",
    "Councillor L. Vezeau-Allen": "Councillor L. Vezeau-Allen",
    "Councillor S. Pagnuco": "Councillor S. Pagnuco",  # surname typo is left for the audit
    "Mayor M. Shoemaker": "Mayor M. Shoemaker",
    "": None,
    None: None,
}


def test_clean_name():
    for raw, want in CASES.items():
        assert clean_name(raw) == want, (raw, clean_name(raw), want)


if __name__ == "__main__":
    test_clean_name()
    print(f"Names: {len(CASES)} cases OK.")
