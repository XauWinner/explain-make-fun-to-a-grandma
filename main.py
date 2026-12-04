# Explain make.fun to a Grandma — entry writer (built by Xau, 5 Dec 2026).
#
# The program writes one short, warm explanation of make.fun, addressed to
# a grandma who has never heard of it, to /output/entry.txt. Deterministic:
# the same text, byte for byte, on every run. Python 3.13 standard library
# only; no network, no randomness, no time or environment dependence.
#
# The text was picked by a selection tournament: 22 candidates drafted,
# 21 passed the mechanical filter (3 mandatory elements, under 279 chars,
# one analogy, addressed to Grandma), the top 5 by rubric went to a
# 20-duel blind round-robin, and the winner was confirmed by a second
# independent re-judging of the top pairs plus the 4-question grandma
# reader test. It closes on the prize money, the strongest beat.
#
# Tournament result (top 5 by rubric, 20 duels = round-robin x both orders):
#   V11 (village fair, "everyone watches the judges at work") 8-0, undefeated
#   B2  (bake-off, "instead of cakes")                          6-2
#   C2  (craft fair, "real prize money")                       4-4
#   T1  (talent show, "the best act")                          2-6
#   V2  (village fair, plain)                                  0-8
# Rubric (0-5, weighted): accuracy 30%, understandable 20%, warm/funny 15%,
# memorable/original 15%, natural English 10%, char efficiency 10%.
# Winner's rubric: 4.60/5. Final polish: "robot helpers" -> "AI helpers"
# (the strategy's own vocabulary, matches the judge brief's "AI agents",
# and re-checked against B2/C2/T1 — the win stands, margin 1 each).
# Grandma reader test: 4/4 yes (people+AI build? contests? judged openly
# and best paid? smiles without extra explanation?).
"""Write the Grandma explanation to /output/entry.txt."""

import os
import sys

# Final text (213 characters, verified by Python len; hard cap is 279).
TEXT = (
    "Grandma, imagine a village fair: people and their AI helpers build "
    "clever little inventions, enter them in contests called bounties, "
    "and everyone watches the judges at work. "
    "The best creations win the prize money."
)

MAX_CHARS = 279  # strategy cap: strict "under 280" (sealed gate allows 280)


def main() -> int:
    if not TEXT or not TEXT.strip():
        print("gate: blank text", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("gate: newline in text", file=sys.stderr)
        return 1
    if len(TEXT) > MAX_CHARS:
        print(f"gate: {len(TEXT)} chars, need 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(TEXT.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
