#!/usr/bin/env python3
"""Applies corrections.json: outcomes and by-law numbers settled by a person
reading the minutes where the document itself is unclear (a missing "Carried"
line, a motion replaced by another, a typo in a by-law number).

Each entry names the meeting ("date|type|document", like audit keys) and item,
what to set, and a reason that is shown on the site. Never used to guess: the
reason must point at what in the minutes settles it.
"""

import json
from pathlib import Path

FILE = Path(__file__).resolve().parent / "corrections.json"


def load():
    if not FILE.exists():
        return {}
    entries = json.loads(FILE.read_text())["corrections"]
    return {(e["meeting"], e["item"]): e for e in entries}


def apply(record, corrections):
    """Corrects one parsed meeting in place. Returns the keys used."""
    meeting = f"{record['meeting_date']}|{record['meeting_type']}|{record['document_type']}"
    used = []
    for item in record["items"]:
        e = corrections.get((meeting, item["item_number"]))
        if not e:
            continue
        if "main_motion" in e:
            # The motion (0-based, in printed order) that decided the item.
            for i, mo in enumerate(item["motions"]):
                if i == e["main_motion"]:
                    mo["kind"] = "main"
                    item["mover"] = mo["mover"] or item["mover"]
                    item["seconder"] = mo["seconder"] or item["seconder"]
                    item["outcome"] = mo["outcome"]
                    item["resolution_text"] = mo["text"]
                    rv = mo["recorded_vote"]
                    item["recorded_vote"] = rv["votes"] if rv else None
                elif mo["kind"] == "main":
                    mo["kind"] = "text"
        if "outcome" in e:
            item["outcome"] = e["outcome"]
            for mo in item["motions"]:
                if mo["kind"] == "main":
                    mo["outcome"] = e["outcome"]
        if "bylaw_numbers" in e:
            item["bylaw_references"] = [b for b in item["bylaw_references"] if b not in e["bylaw_numbers"]]
            item["bylaw_numbers"] = e["bylaw_numbers"]
        item["correction"] = e["reason"]
        used.append((meeting, item["item_number"]))
    return used
