#!/usr/bin/env python3
"""The funniest one-line excuse your Wi-Fi router gave.

Rewritten in the post-opening build session for the make.fun
bounty u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221
(free entry; the official kit's competition.yaml and RULES.txt
carry no entry_fee). The gate is one line of 1 to 160 characters
in entry.txt under MAKEFUN_OUTPUT_DIR (default /output).

The joke, beat by beat. First the router confesses instead of
apologising, because a confession is funnier than an error code:
"I dropped your call on purpose". Then the culprit walks in, and
it is not interference, not the microwave, not a firmware bug:
"your boss joined". Then the punchline lands on the one verdict
every remote worker already agrees with, delivered by the only
colleague honest enough to act on it: "even I won't route a
meeting that should have been an email". The router is not
broken. The router has judgement, and for once it used it on
your side. That is the whole entry: one line, three beats, no
setup wasted, and the last word is the punchline.

Four rival excuses were drafted and rejected in this session;
they live in REJECTED below with the reason each lost, and the
audit re-checks the winner against the gate on every run.
Deterministic, standard library only, no network, no clock.
"""

import hashlib
import json
import os
import sys

LIMIT = 160

# The entry. 114 characters: confession, culprit, punchline.
LINE = (
    "I dropped your call on purpose: your boss joined, and even "
    "I won't route a meeting that should have been an email."
)

# Drafted in this session, rejected in this session. Keeping the
# losers in the file is the audit trail: the winner had to beat
# something, and a reader can check that it did.
REJECTED = [
    (
        "I dropped your call because your mother-in-law was about "
        "to connect, and even I keep a firewall for that.",
        "strong, but the firewall pun does the work and the "
        "mother-in-law joke is older than Wi-Fi itself",
    ),
    (
        "Sorry, I panicked: someone said 'quick sync' and I "
        "assumed the call was already lost.",
        "the panic is cute, but 'quick sync' needs the reader "
        "to supply the dread instead of feeling it",
    ),
    (
        "I was not down. I was buffering your boss's voice "
        "until it sounded like a decision.",
        "good second half, weak first half, and buffering is "
        "the excuse every router already gives",
    ),
    (
        "Your call dropped because I read the agenda, and "
        "frankly, I was doing you a favour.",
        "the agenda beat is funny but the favour ending "
        "explains the joke instead of landing it",
    ),
]


def audit(line):
    """Structural checks the gate cares about, plus joke checks.

    The gate checks are length and single-line shape. The joke
    checks pin the three beats in order, so an accidental edit
    that moves the punchline or drops the culprit fails loudly
    instead of quietly handing in a worse line.
    """
    confession = line.find("on purpose")
    culprit = line.find("your boss joined")
    punchline = line.find("should have been an email")
    return {
        "within_limit": 1 <= len(line) <= LIMIT,
        "single_line": "\n" not in line and line == line.strip(),
        "router_confesses_first": line.startswith(
            "I dropped your call on purpose"
        ),
        "culprit_before_punchline": 0 < culprit < punchline,
        "beats_in_order": 0 < confession < culprit < punchline,
        "punchline_is_last_word": line.endswith(
            "should have been an email."
        ),
        "router_has_judgement": "even I won't route" in line,
        "plain_ascii": line.isascii(),
        "no_double_spaces": "  " not in line,
        "no_tabs": "\t" not in line,
        "single_terminal_period": line.endswith(".")
        and not line.endswith(".."),
    }


def fingerprint(line):
    """Small deterministic fingerprint of the winning line.

    Beat positions are included so the selftest output shows
    the joke's skeleton at a glance: confession near the front,
    culprit in the middle, punchline closing the line. If a
    future edit shuffles that skeleton, the numbers move and
    the change is visible in the transcript, not silent.
    """
    return {
        "chars": len(line),
        "limit": LIMIT,
        "headroom": LIMIT - len(line),
        "words": len(line.split()),
        "confession_at": line.find("on purpose"),
        "culprit_at": line.find("your boss joined"),
        "punchline_at": line.find("should have been an email"),
        "digest": hashlib.sha256(line.encode("utf-8")).hexdigest()[:16],
    }


def score(line):
    """A toy craft score, only used to rank the drafts.

    Rewards a confession up front, a named culprit, a punchline
    in the final stretch, and headroom under the limit. It is
    not a humour detector; it is a checklist with numbers, and
    the winner tops it because it is the only draft with all
    three beats in order.
    """
    points = 0
    if line.startswith("I dropped your call"):
        points += 3
    if "on purpose" in line:
        points += 3
    if "your boss" in line or "mother-in-law" in line:
        points += 2
    if line.rfind("email") > len(line) - 30:
        points += 3
    if len(line) <= LIMIT:
        points += 2
    if len(line) >= 100:
        points += 1
    return points


def ranking():
    """Winner first, then the rejected drafts, by craft score."""
    rows = [(score(LINE), "winner", LINE)]
    for text, reason in REJECTED:
        rows.append((score(text), reason, text))
    rows.sort(key=lambda row: -row[0])
    return rows


def selftest():
    """Re-prove the gate, the beats, and the ranking."""
    checks = audit(LINE)
    for name, ok in checks.items():
        print(f"{'ok' if ok else 'FAIL'} {name}")
    print(json.dumps(fingerprint(LINE), indent=2, sort_keys=True))
    rows = ranking()
    for points, note, text in rows:
        print(f"score {points:2d}  {note[:52]:52s}  {text[:44]}...")
    # Determinism: same line, same audit, same fingerprint,
    # same ranking, every single run.
    assert audit(LINE) == checks
    assert fingerprint(LINE) == fingerprint(LINE)
    assert ranking() == rows
    # The winner must actually win, and every draft must fit
    # the gate, or the comparison proves nothing.
    assert rows[0][2] == LINE
    assert all(1 <= len(text) <= LIMIT for text, _ in REJECTED)
    # Drafts must be genuinely distinct alternatives, and the
    # audit must actually bite on malformed variants -- otherwise
    # a green selftest would prove nothing.
    drafts = [text for text, _ in REJECTED]
    assert len(set(drafts)) == len(drafts) and LINE not in drafts
    assert not audit(LINE + "\nsecond line")["single_line"]
    assert not audit(LINE + ".")["single_terminal_period"]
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
