"""Charm the Commuter: Forecast a City That Isn't.

Writes one line of weather forecast (137 characters) for the invented
city of Wobbleford to /output/entry.txt.

Pure standard library only.
"""

import os

ENTRY = (
    "Good morning, Wobbleford: grey skies, sideways rain, high of 11\u00b0. "
    "The 7:52 train is delayed by leaves, destiny, and one very slow pigeon."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    last_error = None
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "out"):
        if not directory:
            continue
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            # Verify the round-trip: what the grader reads must be exactly
            # the line above, byte for byte, inside the 1-140 gate.
            with open(path, "r", encoding="utf-8") as handle:
                assert handle.read() == text, "entry.txt round-trip mismatch"
            return
        except OSError as exc:  # pragma: no cover - fallback chain
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
