"""Bounded LoA cases. Human-Curated, AI-Enabled (HCAE)."""
from itertools import product
from fractions import Fraction


def check(condition, claim):
    if not condition:
        raise ValueError(claim)
    print("PASS", claim)


def detector_cases():
    # Tagged signals take disjoint routes through a two-channel ideal detector.
    # A trial can be quiet or contain either or both signals.
    trials = list(product((0, 1), repeat=2))
    def output(trial):
        left, right = trial
        return (2 * left, 3 * right)

    def admissible(voltages):
        return sum(v > 0 for v in voltages) == 1

    selected = [trial for trial in trials if sum(trial) == 1]
    realized = {output(trial) for trial in selected}
    check(len(realized) == 2 and all(map(admissible, realized)),
          "each single-signal trial energizes exactly one rail")
    check(output((1, 1)) == (2, 3) and not admissible((2, 3)),
          "removing the single-signal premise permits two live rails")
    check(admissible((1, 0)) and (1, 0) not in realized,
          "one-volt left rail passes the predicate but has no source witness")
    def switch(voltages, threshold):
        return voltages[0] > threshold

    check({switch(v, 1) for v in realized} == {False, True},
          "matched switch distinguishes the realized rail states")
    check({switch(v, 2) for v in realized} == {False},
          "raising the threshold erases downstream distinguishability")


def lattice_case():
    # Labels: bottom (), whole plane ('plane',), lines represented by slopes.
    bottom, plane = (), ('plane',)
    p, q, r = (Fraction(0),), (Fraction(1),), (Fraction(-1),)
    def meet(a, b):
        if a == b or b == plane:
            return a
        return b if a == plane else bottom

    def join(a, b):
        if a == b or b == bottom:
            return a
        return b if a == bottom else plane

    check(meet(p, join(q, r)) == p and join(meet(p, q), meet(p, r)) == bottom,
          "CM-5: distributivity fails for three distinct plane lines")


if __name__ == "__main__":
    detector_cases()
    lattice_case()
