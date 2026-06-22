"""
biased_coin.py — Simulate a biased coin and demonstrate convergence of the
empirical frequency to the true bias p.

A biased Bernoulli coin satisfies P(H) = p and P(T) = 1 − p for some p ∈ (0,1).
The Law of Large Numbers guarantees that the fraction of heads converges to p
as the number of flips grows — this simulation makes that concrete.

Usage:
    python biased_coin.py                        # 1 000 flips, p = 0.3
    python biased_coin.py 50000 --bias 0.7       # 50 000 flips with p = 0.7
    python biased_coin.py 10000 --bias 0.1 --seed 42   # reproducible run
"""

import argparse
import random
from collections import Counter


# ---------------------------------------------------------------------------
# Core simulation — implement these
# ---------------------------------------------------------------------------

def flip_coin(p: float, rng: random.Random) -> str:
    """
    Return 'H' with probability p and 'T' with probability 1 − p.

    Args:
        p:   Probability of heads, must satisfy 0 < p < 1.
        rng: Random number generator instance (for reproducibility).
    """
    # TODO: your implementation here
    raise NotImplementedError


def simulate(n: int, p: float, rng: random.Random) -> list[str]:
    """
    Flip a biased coin n times and return the list of outcomes.

    Args:
        n:   Number of flips.
        p:   Probability of heads.
        rng: Random number generator instance.
    """
    # TODO: your implementation here
    raise NotImplementedError


def running_frequency(outcomes: list[str], target: str = "H") -> list[float]:
    """
    Return the running frequency of `target` after each successive flip.

    Example:
        running_frequency(["H","T","H","H"], "H") → [1.0, 0.5, 0.667, 0.75]
    """
    # TODO: your implementation here
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Output / reporting
# ---------------------------------------------------------------------------

def report(outcomes: list[str], p: float) -> None:
    """Print a summary comparing empirical frequencies to the true bias."""
    counts = Counter(outcomes)
    n = len(outcomes)
    empirical_p = counts["H"] / n

    print(f"\n{'='*40}")
    print(f"  Biased coin — {n:,} flips, p = {p:.4f}")
    print(f"{'='*40}")
    for outcome in ("H", "T"):
        freq = counts[outcome] / n
        bar = "#" * int(freq * 40)
        print(f"  {outcome}  {counts[outcome]:>7,}  ({freq:.4f})  {bar}")
    print(f"{'='*40}\n")
    print(f"  Theoretical  P(H) = {p:.4f}   P(T) = {1-p:.4f}")
    print(f"  Empirical    P(H) = {empirical_p:.4f}   P(T) = {1-empirical_p:.4f}")
    deviation = abs(empirical_p - p)
    print(f"  Deviation from true p: {deviation:.6f}\n")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Biased coin simulation")
    parser.add_argument("n", type=int, nargs="?", default=1_000,
                        help="Number of flips (default: 1000)")
    parser.add_argument("--bias", type=float, default=0.3,
                        help="Probability of heads, p ∈ (0,1) (default: 0.3)")
    parser.add_argument("--seed", type=int, default=None,
                        help="Random seed for reproducibility")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not (0 < args.bias < 1):
        raise ValueError(f"--bias must be strictly between 0 and 1, got {args.bias}")

    rng = random.Random(args.seed)
    outcomes = simulate(args.n, args.bias, rng)
    report(outcomes, args.bias)


if __name__ == "__main__":
    main()
