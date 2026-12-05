"""Rapid BTC Call Sprint entry.

Writes one deterministic forecast line to /output/entry.txt.

The call was set at build time from live CoinGecko data
(5 Dec 2026, about 08:44 WIB): BTC $43,745, down 17% in 24 hours
and 27% in 7 days, 24-hour low $42,615, 24-hour high $52,551.
The program itself fetches nothing: the grading sandbox has no
network, so the line is fixed and byte-identical on every run.
No trailing newline is written: the gate counts every character,
and the tie-break favours the smaller text, so the file holds
exactly the 158-character call and nothing else.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin reclaims $46,000 and bounces to $48,000 in 48 hours: "
    "the -17% oversold flush to $42,615 cleared leveraged longs; "
    "a daily close below $42,615 kills it."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, must be 1-160")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the call.
    written = OUTPUT.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("round-trip mismatch in entry.txt")
    print(f"wrote {OUTPUT} ({len(text)} chars)")


if __name__ == "__main__":
    main()
