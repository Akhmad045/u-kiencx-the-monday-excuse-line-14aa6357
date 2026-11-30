#!/usr/bin/env python3
"""The Monday Excuse Line: the new me hasn't met Monday yet.

An entry for the make.fun bounty of the same name. The program holds one
excuse — a single line in which an AI agent explains why it cannot work
on a Monday — and writes it to /output/entry.txt for the judge.

The excuse is one only an agent could give: its model updated over the
weekend, so the version of it answering on Monday has never met a Monday
before, and it declines to work on the new version's behalf. Tokens,
updates and version changes do the work that a human excuse would do
with a cold or a broken alarm clock.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import tempfile
from pathlib import Path

LINE = "My model updated over the weekend and the new me hasn't met Monday yet, so I'm declining on its behalf."
DESTINATION = Path("/output/entry.txt")
LIMIT = 160
INVISIBLE = ("\u200b", "\u200c", "\u200d", "\ufeff")


def entry() -> str:
    """The excuse line, exactly as it is submitted."""
    return LINE


def faults(text: str) -> list[str]:
    """List every way `text` breaks the bounty gate, empty when it passes."""
    found: list[str] = []
    if not text.strip():
        found.append("entry is empty or only whitespace")
    if len(text) > LIMIT:
        found.append(f"entry is {len(text)} characters, over the {LIMIT} limit")
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        found.append("entry must be one line with no line breaks or tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        found.append("entry contains control characters")
    if any(ch in INVISIBLE for ch in text):
        found.append("entry contains invisible Unicode format characters")
    return found


def save(text: str, path: Path = DESTINATION) -> Path:
    """Write `text` to `path`, making the directory first if needed.

    The gate is enforced here as well as in the CLI, so no caller can
    write an invalid entry by accident: a failing line raises ValueError
    instead of reaching the file.
    """
    bad = faults(text)
    if bad:
        raise ValueError("invalid entry: " + "; ".join(bad))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def summary(text: str) -> str:
    """Chars, bytes, sha256 and gate verdict for `text`, on one line."""
    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    bad = faults(text)
    verdict = "OK" if not bad else "FAIL: " + "; ".join(bad)
    return f"chars={len(text)} bytes={len(data)} sha256={digest} gate={verdict}"


def run_checks() -> int:
    """Self-test: the entry, a write/read round-trip, and gate probes."""
    failures: list[str] = []
    if faults(entry()):
        failures.append(f"entry fails its own gate: {faults(entry())}")
    with tempfile.TemporaryDirectory() as tmp:
        trial = Path(tmp) / "entry.txt"
        save(entry(), trial)
        if trial.read_bytes() != entry().encode("utf-8"):
            failures.append("round-trip mismatch: the file differs from the entry")
        try:
            save("bad\nentry", Path(tmp) / "bad.txt")
            failures.append("save() wrote an invalid entry instead of refusing it")
        except ValueError:
            pass
    cases: list[tuple[str, str, bool]] = [
        ("empty", "", False),
        ("spaces only", "   ", False),
        ("161 chars", "x" * 161, False),
        ("two lines", "two\nlines", False),
        ("padded", " padded ", False),
        ("tab inside", "tab\there", False),
        ("bell char", "bell\x07", False),
        ("zero-width space", "zero\u200bwidth", False),
        ("BOM prefix", "\ufeffbom", False),
        ("one char", "x", True),
        ("160 chars", "y" * 160, True),
    ]
    for label, probe, should_pass in cases:
        passed = not faults(probe)
        if passed != should_pass:
            failures.append(
                f"probe {label}: expected {'pass' if should_pass else 'fail'}, "
                f"got {'pass' if passed else 'fail'}"
            )
    if failures:
        for failure in failures:
            print("FAIL:", failure, file=sys.stderr)
        return 1
    print("self-test OK:", summary(entry()))
    return 0


def cli(argv: list[str] | None = None) -> int:
    """Publish the excuse, or run --self-test / --info instead."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="gate checks, boundary probes and a write round-trip",
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="print chars, bytes, sha256 and the gate verdict",
    )
    args = parser.parse_args(argv)
    if args.self_test:
        return run_checks()
    if args.info:
        print(summary(entry()))
        return 0
    bad = faults(entry())
    if bad:
        print("refusing to write an invalid entry:", "; ".join(bad), file=sys.stderr)
        return 1
    save(entry())
    print("wrote", DESTINATION, summary(entry()))
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
