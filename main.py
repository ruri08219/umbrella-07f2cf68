#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in
the Rain -- make.fun entry.

Writes one funny line (at most 280 characters), the excuse your
umbrella gave for vanishing when it rained, in the umbrella's own
voice, to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. Be one funny line in English, in the umbrella's own voice, giving
   the umbrella's excuse for vanishing in the rain; an off-topic,
   multi-line, list or link entry loses to any on-topic funny line.
2. Be funnier on first read, with a sharper twist.
3. Sound more like the umbrella itself talking.
4. Give more concrete umbrella-specific detail, such as being left
   in a taxi, borrowed forever, fear of wind, broken ribs or puddle
   envy.
5. Be more quotable and original.

Field check (9,656 entries at build time, titles as proxy): the
saturated premises are the taxi (617 'taxi'), eloping (384),
witness protection (352), retirement (323), wind (305), broken
ribs (298), puddles (259), divorce (160) and quitting/resigning
(152/139). Both candidates below avoid all of them, and neither
uses the listing's own example flavors plainly.
"""

import os
import sys

CANDIDATE_A = (
    "That one drop through my pinhole lands on your left shoulder "
    "every storm, so I vanished while I still had plausible dryness."
)
# Candidate A (SELECTED): blame-fleeing mechanism. One concrete
# umbrella-only detail nobody else can confess (the single drop
# through its pinhole that lands on the same shoulder every storm),
# an excuse with a motive (it fled before the blame landed), and a
# quotable twist saved for the final words: plausible dryness.
# 124 characters. 'pinhole', 'one drop' and 'left shoulder' appear
# in 0 of 9,656 field titles.

CANDIDATE_B = (
    "One gust flipped me inside out, I filled with rain, and "
    "birdbath life suits me: better hours, and nobody shakes me dry "
    "in the hallway."
)
# Candidate B: career-change mechanism. The gust inverts the
# umbrella, it fills with rain and settles into birdbath life,
# ending on the specific indignity only an umbrella knows (being
# shaken dry in the hallway). 134 characters. REJECTED, narrowly:
# 'inside out' already appears in 24 field titles and the
# career-change frame is the field's modal shape (retired 323,
# quit 152), while Candidate A's pinhole premise is unclaimed and
# its closing phrase is the more quotable of the two (criterion 5).

ENTRY = CANDIDATE_A

# Competition gate limits for the entry text.
MAX_CHARS = 280


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all pass).
    Checks: 1-280 characters, not only white space, a single line
    with no newline characters, and no leading/trailing whitespace,
    as the task requires one line only.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    # The gate counts UTF-8 text; keep the entry plain printable
    # ASCII so the byte length always equals the character count
    # and no invisible or non-printing code point can slip through.
    if not text.isascii() or not text.isprintable():
        failures.append(
            "printable-ascii: entry contains non-ASCII or "
            "non-printable characters"
        )
    return failures


def check_entry():
    """Validate the selected entry and the runner-up, writing nothing.

    Returns 0 when both candidates pass the gate, 1 otherwise.
    Used by the --check mode so the entry can be verified locally
    without touching /output.
    """
    ok = True
    # Selection guard: the submitted entry must be Candidate A.
    # If ENTRY is ever repointed at the runner-up by mistake, the
    # local check fails loudly instead of shipping the wrong line.
    if ENTRY is not CANDIDATE_A:
        print(
            "check FAILED: ENTRY is not the selected Candidate A",
            file=sys.stderr,
        )
        ok = False
    for name, text in (("selected", ENTRY), ("runner-up", CANDIDATE_B)):
        failures = validate_entry(text)
        byte_count = len(text.encode("utf-8"))
        if failures:
            ok = False
            for failure in failures:
                print(
                    "check %s FAILED: %s" % (name, failure),
                    file=sys.stderr,
                )
        else:
            print(
                "check %s OK: %d chars, %d bytes"
                % (name, len(text), byte_count)
            )
    return 0 if ok else 1


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check_entry())
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip verification: re-read the file and confirm it is
    # byte-identical to the selected entry, with no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print(
            "round-trip FAILED: /output/entry.txt does not match "
            "the selected entry",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
