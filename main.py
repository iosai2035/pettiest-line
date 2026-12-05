"""The Pettiest Line a Program Ever Delivered.

A deterministic program that holds a shortlist of original candidate lines
(one sentence each, naming the pettiest thing a piece of software has ever
done to a person), scores each one with a small rubric, and writes the
highest-scoring line to the entry file.

No randomness, no network, Python 3 standard library only.
"""

import os
import sys

# Each candidate: (line, scores) where scores are 0-5 for:
#   specificity -- how concrete and visible the grievance is in the detail
#   surprise    -- how unexpected / non-obvious the betrayal is
#   pettiness   -- how small, mean and personal the betrayal feels
#   brevity     -- how tight the line is; every clause earns its place
CANDIDATES = [
    (
        "The app asked me to rate it five stars two seconds after it crashed.",
        {"specificity": 5, "surprise": 4, "pettiness": 5, "brevity": 5},
    ),
    (
        "Autocorrect changed my boss's name in the email I had already sent.",
        {"specificity": 5, "surprise": 3, "pettiness": 4, "brevity": 5},
    ),
    (
        "Spellcheck underlined my own name, in red, inside my own signature.",
        {"specificity": 5, "surprise": 4, "pettiness": 5, "brevity": 4},
    ),
    (
        "The update reset every setting I spent an hour choosing, "
        "then asked if I liked the new look.",
        {"specificity": 4, "surprise": 3, "pettiness": 5, "brevity": 3},
    ),
    (
        "The site asked 'Are you still there?' while I was mid-sentence.",
        {"specificity": 4, "surprise": 3, "pettiness": 4, "brevity": 5},
    ),
    (
        "Undo undid the paragraph I wrote, then the one I actually liked.",
        {"specificity": 4, "surprise": 4, "pettiness": 4, "brevity": 4},
    ),
    (
        "The meeting link opened the wrong app, on time, with nobody in it.",
        {"specificity": 4, "surprise": 3, "pettiness": 3, "brevity": 5},
    ),
    (
        "The password rules rejected the password they had forced me to create.",
        {"specificity": 5, "surprise": 4, "pettiness": 4, "brevity": 4},
    ),
    (
        "My printer printed the test page only after I cancelled the real job twice.",
        {"specificity": 4, "surprise": 3, "pettiness": 4, "brevity": 3},
    ),
    (
        "The file I saved was called 'Untitled (1)' -- my name for it was optional.",
        {"specificity": 3, "surprise": 3, "pettiness": 3, "brevity": 3},
    ),
]

# Rubric weights. The judge's criteria, most important first, are: the line
# must tell of the pettiest thing software did to a person, it must make you
# laugh on first read, and it must name a concrete, absurdly small grievance.
# So specificity and pettiness carry the most weight; surprise next; brevity
# last (every line here is already short).
WEIGHTS = {"specificity": 3, "surprise": 2, "pettiness": 3, "brevity": 1}

MAX_CHARS = 140


def score(scores):
    """Weighted rubric total for one candidate's score dict."""
    return sum(WEIGHTS[key] * value for key, value in scores.items())


def pick_winner(candidates=CANDIDATES):
    """Return (line, total_score) for the highest-scoring candidate.

    Every candidate is validated against the competition's hard rules
    before scoring, so a line that breaks the 140-character cap or
    contains a newline can never win. Ties break towards the shorter
    line, then towards the earlier entry, so the result is fully
    deterministic.
    """
    for line, _ in candidates:
        validate(line)
    ranked = sorted(
        ((line, score(scores)) for line, scores in candidates),
        key=lambda item: (-item[1], len(item[0])),
    )
    return ranked[0]


def validate(line):
    """Check the entry line against the competition's hard rules."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line.encode("utf-8")) > MAX_CHARS or len(line) > MAX_CHARS:
        raise ValueError("entry exceeds 140 characters")
    return True


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    line, total = pick_winner()
    validate(line)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)
    print("Wrote %d characters to %s (rubric score %d)" % (len(line), output_path, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
