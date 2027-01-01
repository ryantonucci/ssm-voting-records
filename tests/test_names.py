#!/usr/bin/env python3
"""Name clean-up (blanks and misspelled titles, never surnames) and running
page headers, which must not end a vote table that spans two pages."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from minutes_parser import RUNNING_HEADER_RE, clean_name  # noqa: E402

CASES = {
    "________________": None,  # December 7, 2026 agenda, item 7.22
    "Counicllor S. Pagnucco": "Councillor S. Pagnucco",  # same agenda, item 9.3
    "S. Pagnucco": "Councillor S. Pagnucco",  # November 16, 2026 vote table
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


def test_running_headers():
    for text in ("Minutes of November 16, 2026 Inaugural Meeting of Council",
                 "Minutes of December 6 and 7, 2021 Budget Meeting",
                 "July 27 2020 Special Council Minutes",
                 "December 14, 2020 Council Meeting",
                 "September 22, 2025 Council Minutes"):
        assert RUNNING_HEADER_RE.match(text), text
    # Body text about earlier minutes is not a page header.
    for text in ("Minutes of the Regular Council Meeting of November 9, 2026 be approved.",
                 "Councillor L. Costa X"):
        assert not RUNNING_HEADER_RE.match(text), text


if __name__ == "__main__":
    test_clean_name()
    test_running_headers()
    print(f"Names: {len(CASES)} cases OK.")
