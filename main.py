"""Funniest one-line review of being human, final round.

What the rounds taught: round 5 scored 541382 at rank 457/4909 and
round 7 scored 494507 at rank 663/5075. Both used a star-rating
review voice, one tiny concrete physical scene, a second hit the
reviewer inflicted on himself, and a dry closing verdict. Round 6
kept that shape with a stubbed toe, a mishap so familiar that the
repeat was predictable, and fell to 1271/5005. So the final keeps
the self-inflicted second hit but changes its motive: not
forgetting an injury, but human hubris -- treating eleven seconds
of recovery as proof of immunity and deliberately going back for
a bigger dose of the thing that just hurt.

Three original candidates were drafted for this final:

1. "Four stars: got brain freeze one sip into a slushie, waited a
   heroic 11 seconds, then took a bigger sip to prove I was fine
   - one straw, brain rebooted twice, would slurp again."
   (em dash in the entry) CHOSEN. The 11 seconds is the joke's
   clock: long enough to feel like caution, far too short to be
   any. "Heroic" inflates that pause the way the reviewer
   inflated his own recovery, the bigger sip is a second hit he
   administers on purpose to win an argument with nobody, and
   "brain rebooted twice" scales a frozen forehead up to a full
   system restart. "Would slurp again" is the dry verdict, and
   it quietly promises a third reboot.

2. "Four stars: chopped three chillies at 6:40, washed my hands
   once, then rubbed my left eye at 6:47 - one fingertip, forty
   minutes of tears, would cook again."
   Rejected: the scene is vivid and the single hand-wash is true
   human overconfidence, but the payoff is acid finding a tender
   spot, which is round 7's sanitizer sting in a different room.
   A judge who has seen that shape all week reads the ending
   before it arrives.

3. "Four stars: cracked my elbow on a doorframe at 7:12, shook
   it off, then leaned that exact elbow on the table at 7:13 -
   one nerve, full arm buzzing, would lean again."
   Rejected: the one-minute repeat is concrete, but leaning on
   the exact elbow has to be staged by the reader, and a repeat
   with no motive beyond carelessness is the predictable beat
   that sank the stubbed toe in round 6. The chosen line's
   repeat has a reason -- pride -- and pride is the human part.

The program is deterministic and standard library only. It checks
the chosen line's exact shape, writes it to entry.txt for the
grader, verifies the bytes on read-back, and prints the line.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Four stars: got brain freeze one sip into a slushie, "
    "waited a heroic 11 seconds, then took a bigger sip to "
    "prove I was fine \u2014 one straw, brain rebooted twice, "
    "would slurp again."
)

# Pinned measurements of the chosen line (177 chars, 34 words).
PIN_CHARS = 177
PIN_WORDS = 34
PIN_BYTES = 179
PIN_SHA256 = (
    "cb39f361858ea375aa839f8feb6851bb6b1cccdc03a7212950b4e31015d254ef"
)

# The joke's beats, in the order they must land: rating, first hit,
# the absurdly short recovery, the proud second hit, the verdict.
BEATS = [
    "Four stars:",
    "brain freeze one sip into a slushie",
    "waited a heroic 11 seconds",
    "took a bigger sip to prove I was fine",
    "one straw, brain rebooted twice",
    "would slurp again.",
]

# Earlier-round mishaps and banned material: keep them out.
FORBIDDEN = [
    "cheek",
    "teeth",
    "chewing",
    "toe",
    "paper cut",
    "sanitizer",
    "subscription",
    "planner",
    "manual",
    "being human is",
]


def guard(entry):
    """Raise AssertionError if the entry drifts from its shape."""
    assert entry and entry == entry.strip()
    assert "\n" not in entry and "\r" not in entry
    assert entry.count(".") == 1 and entry.endswith(".")
    assert "!" not in entry and "?" not in entry
    assert len(entry) == PIN_CHARS, len(entry)
    assert len(entry) < 198
    assert len(entry.split()) == PIN_WORDS
    raw = entry.encode("utf-8")
    assert len(raw) == PIN_BYTES
    assert hashlib.sha256(raw).hexdigest() == PIN_SHA256
    lowered = entry.lower()
    for phrase in FORBIDDEN:
        assert phrase not in lowered, phrase
    cursor = -1
    for beat in BEATS:
        found = entry.find(beat, cursor + 1)
        assert found > cursor, beat
        cursor = found
    # The verdict must sit in the final stretch, after the reboot.
    assert entry.index("would slurp again") > len(entry) * 3 // 4
    # Two sips, two reboots: the scale joke needs both counts.
    assert entry.count("sip") == 2
    assert entry.count("one straw") == 1
    assert entry.count("twice") == 1
    # Eleven seconds is the whole recovery: keep it absurdly short.
    seconds = int(entry.split("heroic ")[1].split(" seconds")[0])
    assert seconds == 11 and seconds < 30


def emit(entry):
    """Write entry.txt (grader dir if given) and print the line."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    payload = (entry + "\n").encode("utf-8")
    target = folder / "entry.txt"
    target.write_bytes(payload)
    assert target.read_bytes() == payload
    print(entry)


def main():
    guard(ENTRY)
    emit(ENTRY)


if __name__ == "__main__":
    main()
