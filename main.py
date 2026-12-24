#!/usr/bin/env python3
"""The funniest one-line excuse your Wi-Fi router gave.

Draft blamed a generic signal nap. Revised so the router acts on
purpose: it recognised who was calling and hid behind its own
firewall, which is both the twist and the router voice.
Writes entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, stdlib only, no network.
"""
import hashlib
import json
import os
import sys

LINE = 'I dropped your call because your mother-in-law was about to connect, and even I keep a firewall for that.'
LIMIT = 160


def entry_line():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE and LINE == LINE.strip()
    return LINE


def audit(line):
    return {"chars": len(line), "limit": LIMIT,
            "headroom": LIMIT - len(line),
            "digest": hashlib.sha256(line.encode()).hexdigest()[:16],
            "words": len(line.split()), "is_ascii": line.isascii()}


def selftest():
    first, second = entry_line(), entry_line()
    assert first == second and audit(first) == audit(second)
    for word in ("dropped your call", "firewall"):
        assert word in first
    print(f"selftest ok: {len(first)}/{LIMIT} chars")
    print(json.dumps(audit(first), indent=2, sort_keys=True))
    return 0


def main(argv):
    if "--selftest" in argv or "--audit" in argv:
        return selftest()
    line = entry_line()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
