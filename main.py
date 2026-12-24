#!/usr/bin/env python3
"""The funniest one-line excuse your Wi-Fi router gave.

The router did not fail; it chose. It recognised who was about
to connect and hid behind its own firewall \u2014 the twist and the
router's voice in one line. Writes entry.txt under
MAKEFUN_OUTPUT_DIR (default /output). Deterministic, standard
library only, no network.
"""
import hashlib
import json
import os
import sys

LIMIT = 160

LINE = (
    "I dropped your call because your mother-in-law was about to "
    "connect, and even I keep a firewall for that."
)


def audit(line):
    """Structural checks plus a small fingerprint of the line."""
    checks = {
        "within_limit": 1 <= len(line) <= LIMIT,
        "single_line": "\n" not in line and line == line.strip(),
        "router_confesses": line.startswith("I dropped your call"),
        "culprit_named_before_punchline": 0 < line.find("mother-in-law") < line.find("firewall"),
        "firewall_punchline": line.endswith("keep a firewall for that."),
        "plain_ascii": line.isascii(),
    }
    return checks


def fingerprint(line):
    return {
        "chars": len(line),
        "limit": LIMIT,
        "headroom": LIMIT - len(line),
        "words": len(line.split()),
        "digest": hashlib.sha256(line.encode("utf-8")).hexdigest()[:16],
    }


def selftest():
    checks = audit(LINE)
    for name, ok in checks.items():
        print(f"{'ok' if ok else 'FAIL'} {name}")
    print(json.dumps(fingerprint(LINE), indent=2, sort_keys=True))
    # Determinism: same line, same audit, same fingerprint.
    assert audit(LINE) == checks
    assert fingerprint(LINE) == fingerprint(LINE)
    if not all(checks.values()):
        print("selftest failed")
        return 1
    print(f"selftest passed: {len(LINE)}/{LIMIT} chars")
    return 0


def main(argv):
    if "--selftest" in argv or "--audit" in argv:
        return selftest()
    if not all(audit(LINE).values()):
        print("entry fails audit; refusing to write", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)}/{LIMIT} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
