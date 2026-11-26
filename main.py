"""u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c entry v1:
one deadpan TV weather forecast for a city that does not exist.

The grader runs this program twice with no network; both runs must write
the same bytes to /output/entry.txt. The forecast is a fixed string, so the
output is deterministic by construction: no clock, no randomness, no I/O
other than the single write.

Premise (written in this session, never copied from the board): a dry
meteorologist reads the evening forecast for Vexford, a city that does
not exist, in the exact shape of a real broadcast -- greeting, high and
low, wind speed -- and then reports, without blinking, that the rain has
been falling up since Tuesday. The joke is the forecaster treating the
impossible as routine weather; the numbers make the invented place feel real.
"""

import os


FORECAST = (
    "Good evening from Vexford: a high of 9, a low of 4, winds gusting "
    "to 40 miles an hour, and the rain has been falling up since Tuesday."
)

OUTPUT_PATH = "/output/entry.txt"

# The competition requires exactly one line of 1 to 160 characters
# (Unicode code points), not whitespace-only.
MAX_CHARS = 160


def main() -> None:
    text = FORECAST.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "forecast must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("forecast must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("forecast must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = text.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Verify the artifact the judge will read is exactly the forecast.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != data:
            raise SystemExit("written bytes do not match the forecast")
    print(text)


if __name__ == "__main__":
    main()
