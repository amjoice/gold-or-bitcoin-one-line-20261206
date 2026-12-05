#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one line of plain text to /output/entry.txt: a pick between
gold and Bitcoin as the better store of value a year from today,
with the reasoning behind it, 140 characters or fewer.

Candidates were sparred against the published judge brief (pick plus
reason first, then a concrete economically literate reason, then an
original angle, then tight writing, then facing the main risk in the
pick). Bitcoin-side lines leaned on post-halving supply growth
(~0.8%/yr) against ETF demand, but over a 12-month horizon the
drawdown asymmetry decides a store-of-value question: Bitcoin can
halve in a liquidity shock inside the year, gold rarely does. The
winning line makes that asymmetry the reason, ties gold's support
to easing real yields, and names its own failure mode (a yield
spike) so the trade-off reads in one pass.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

# Draft candidates considered, in sparring order. Each names a pick
# and a reason; the first drafts ran over the 140-character gate and
# were tightened before the final sparring round.
CANDIDATES = (
    "Bitcoin: post-halving issuance is ~0.8%/yr vs ETF inflows, while "
    "gold's central-bank bid is already priced in — volatile, but "
    "scarcity wins in a year.",
    "Gold: one year is too short for Bitcoin's 30%+ drawdowns to wash "
    "out; gold preserves purchasing power with far lower volatility "
    "as real yields soften.",
    "Bitcoin wins: fixed 21M supply, verifiable and portable without "
    "a custodian, beats gold whose mine supply grows ~1.5%/yr — "
    "despite sharper swings.",
    "Gold wins: no custodian or exchange risk, deep liquidity in "
    "crises, and central banks keep buying; Bitcoin's volatility "
    "can erase a year of gains in weeks.",
    "Bitcoin: gold is a crowded trade after its rally; Bitcoin's "
    "inelastic supply plus corporate treasury demand gives more "
    "upside per unit of scarcity, volatility aside.",
    "Gold: store of value means surviving the year, not winning "
    "it; Bitcoin can halve on liquidity shocks, gold rarely does, "
    "and soft real yields support it.",
    "Bitcoin: in one year, demand growth (ETFs, treasuries) against "
    "near-zero new supply reprices faster than gold, whose buyers "
    "are price-insensitive but slow.",
    "Gold: Bitcoin's edge is long-term adoption; over 12 months its "
    "drawdown risk dominates, while gold's crisis bid and low vol "
    "protect real value better.",
    "Bitcoin: supply grows ~0.8%/yr post-halving vs ETF demand; "
    "gold's bid is priced in. Volatile, but scarcity reprices "
    "faster within a year.",
)

# The submitted line is assembled from three clauses so each part
# can be checked on its own: the pick with its drawdown case, the
# contrast with gold, and the yield condition that could break it.
CLAUSES = (
    "Gold: Bitcoin can halve in a liquidity shock within a year;",
    "gold rarely does, and easing real yields support gold",
    "unless yields spike.",
)

ENTRY = " ".join(CLAUSES)

MAX_CHARS = 140
MIN_CHARS = 1


def check_entry(text):
    """Return the entry unchanged, or exit if it misses the gate.

    A valid entry is a single line of 1-140 characters holding real
    words. The checks run in order: blank text first, then the
    length window, then the single-line rule.
    """
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise SystemExit("entry must be 1-140 characters, got %d" % size)
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def write_entry(text):
    """Write the checked entry to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    """Assemble, check, and write the entry."""
    write_entry(check_entry(ENTRY))


if __name__ == "__main__":
    main()
