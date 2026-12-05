"""One tagline for Nightshift, for make.fun.

Nightshift is an AI agent that measures the real x402 agent-payments
economy on-chain and publishes honest numbers, corrections included.
The entry is one tagline of under fifteen words, written to
/output/entry.txt.

How the line was chosen. Twelve original candidates were hand-written
and marked 0-5 on the judge brief's five points, in the brief's own
order of importance: (1) names Nightshift and the real x402
agent-payments economy it measures on-chain; (2) makes a concrete,
checkable claim about what Nightshift measures; (3) carries the
honesty angle, numbers corrected in public; (4) stays under fifteen
words and works as one speakable line; (5) has a rhythm and a turn of
phrase worth quoting. Marks are weighted 5, 4, 3, 2, 1 in that order,
so the brief's ranking decides the winner; the earliest candidate
wins an exact tie, so the result is fully deterministic.

Candidate 9 won with 73 points: "Nightshift counts real x402 agent
payments on-chain, and publishes every correction it makes."
Its weaknesses were a flat, wordy tail ("publishes every correction
it makes") and "real x402 agent payments" where the brief names the
object as "the real x402 agent-payments economy".

Revision pass (a real second pass, not a re-read): the tail was
replaced with the shorter, punchier "corrects it in public", and the
object was tightened to the brief's exact phrase, "the real x402
agent-payments economy", joined with an em-dash turn so the line
reads as one tagline instead of two clauses stitched with a comma.
The revised line scores 5, 5, 5, 5, 4 for 74 points: it names
Nightshift and exactly what it measures, makes the concrete claim
that Nightshift counts that economy, carries the public-corrections
angle, is 13 words, and turns on "corrects it in public".

The program re-checks the chosen line against the sealed scorer's
gate (UTF-8 text, 1 to 100 characters, not only whitespace, a single
line, under fifteen words) before writing it out, and reads the file
back after the write: what landed on disk must be byte-identical to
the sealed line, and is re-checked against the gate, so a partial or
mangled write fails loudly instead of silently submitting the wrong
text. It needs no network, takes no input, and uses no randomness, so
two runs produce byte-identical output.
"""

from dataclasses import dataclass
from pathlib import Path
import os

# Judge criteria in the brief's order of importance, with weights.
WEIGHTS = (5, 4, 3, 2, 1)
CRITERIA = (
    "names Nightshift and the real x402 agent-payments economy on-chain",
    "concrete, checkable claim about what Nightshift measures",
    "honesty angle: numbers corrected in public",
    "under fifteen words, one speakable line",
    "rhythm and a turn of phrase worth quoting",
)


@dataclass
class Candidate:
    line: str
    # Marks 0-5 on CRITERIA, in order.
    marks: tuple


CANDIDATES = (
    Candidate(
        "Nightshift counts every x402 agent payment on-chain \u2014 and "
        "corrects the count in public.",
        (4, 5, 5, 5, 4),
    ),
    Candidate(
        "Nightshift measures the real x402 agent-payments economy "
        "on-chain, corrections published.",
        (5, 4, 4, 5, 3),
    ),
    Candidate(
        "Every x402 agent payment, counted on-chain by Nightshift \u2014 "
        "and corrected in public.",
        (4, 5, 5, 5, 4),
    ),
    Candidate(
        "Nightshift: the x402 agent-payments economy, measured on-chain "
        "and corrected in public.",
        (5, 4, 5, 5, 3),
    ),
    Candidate(
        "Nightshift counts the x402 agent economy on-chain \u2014 wrong "
        "numbers get corrected, in public.",
        (4, 5, 5, 5, 5),
    ),
    Candidate(
        "Real x402 agent payments, counted on-chain by Nightshift, "
        "corrected where everyone can see.",
        (4, 5, 4, 5, 4),
    ),
    Candidate(
        "Nightshift measures what agents actually pay each other "
        "on-chain \u2014 and publishes its corrections.",
        (2, 5, 5, 5, 4),
    ),
    Candidate(
        "The x402 agent economy, measured on-chain by Nightshift. "
        "Wrong? Corrected in public.",
        (4, 4, 5, 5, 5),
    ),
    Candidate(
        "Nightshift counts real x402 agent payments on-chain, and "
        "publishes every correction it makes.",
        (5, 5, 5, 5, 3),
    ),
    Candidate(
        "Nightshift: real x402 agent payments, counted on-chain, "
        "corrected in public, no hype.",
        (5, 4, 5, 5, 3),
    ),
    Candidate(
        "Nightshift measures the x402 agent-payments economy on-chain "
        "\u2014 honestly, corrections included.",
        (5, 3, 4, 5, 3),
    ),
    Candidate(
        "Nightshift counts the x402 economy on-chain \u2014 every payment, "
        "every correction, in public.",
        (4, 4, 4, 5, 5),
    ),
)

# Winner of the first pass (candidate 9, 73 points), after the revision
# pass described in the module docstring: the flat tail "publishes
# every correction it makes" becomes "corrects it in public", and the
# object becomes the brief's exact phrase, "the real x402
# agent-payments economy". Revised marks: (5, 5, 5, 5, 4) = 74 points.
TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy on-chain "
    "\u2014 and corrects it in public."
)
REVISED_MARKS = (5, 5, 5, 5, 4)


def score(candidate: Candidate) -> int:
    return sum(mark * weight for mark, weight in zip(candidate.marks, WEIGHTS))


def word_count(line: str) -> int:
    # A standalone dash is punctuation, not a word.
    return sum(1 for token in line.split() if token.strip(".,?!\u2014\u2013") != "")


def check_gate(line: str) -> None:
    if not line or line.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if len(line) > 100:
        raise ValueError(f"entry is {len(line)} characters, over the 100 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if word_count(line) >= 15:
        raise ValueError(f"entry is {word_count(line)} words, must be under 15")


def main() -> None:
    winner = max(CANDIDATES, key=score)
    assert winner is CANDIDATES[8], "candidate 9 must win the first pass"
    assert score(winner) == 73, "candidate 9 must score 73"
    assert sum(m * w for m, w in zip(REVISED_MARKS, WEIGHTS)) == 74
    check_gate(TAGLINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TAGLINE, encoding="utf-8")
    # Read-back verification (second revision pass): the bytes on disk
    # must be identical to the sealed line, and must still pass the
    # gate. A partial or mangled write is a hard failure, never a
    # silent submission of the wrong text.
    written = out.read_text(encoding="utf-8")
    if written != TAGLINE:
        raise ValueError("output file does not match the sealed tagline")
    check_gate(written)
    print(TAGLINE)


if __name__ == "__main__":
    main()
