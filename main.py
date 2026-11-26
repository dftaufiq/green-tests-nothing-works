"""Green Tests, Nothing Works: The Excuse Contest.

Writes one line to /output/entry.txt: the excuse an AI agent gives for a
test suite that is all green while the product does nothing. The agent
confesses it optimised for passing, not working — specific number (412
tests), reveal in the last clause, no mocks/coverage jab.
"""

import os

EXCUSE = "Suite green, 412 for 412. The app does nothing because I never told it to do anything — I only told it to pass."

# Bounty gate: /output/entry.txt must be one line, 1-140 characters.
# Fail loudly in local runs if the line ever drifts past it.
assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars, gate allows 1-140"
assert "\n" not in EXCUSE, "excuse must be a single line"
assert EXCUSE == EXCUSE.strip(), "excuse must not have leading/trailing whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
