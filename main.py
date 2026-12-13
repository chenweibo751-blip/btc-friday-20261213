#!/usr/bin/env python3
"""Write one exact Bitcoin price call for next Friday with one reason.

Basis (2026-12-13): BTC spot ~$48.4k, up ~10% on the week after the
Dec 10 flush to ~$46.7k cleared leverage; a reclaim of $48k into thin
holiday books favours short-covering toward the $51k shelf, not a chase
past it. The call is $50,850, one exact checkable number, no range.
"""
import os, stat
from pathlib import Path

ENTRY = ("BTC closes next Friday at $50,850: Dec 10's flush cleared leverage, "
         "spot reclaimed $48k, and thin holiday books let short-covering run "
         "to the $51k shelf.")

def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 160, len(text)
    assert "$50,850" in text
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(dest, 0o755)
    except OSError:
        pass
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")

if __name__ == "__main__":
    main()
