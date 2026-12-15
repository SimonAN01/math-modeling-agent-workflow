"""CUMCM 2024 B, Table 1. Diagnostic contrasts, not a full production policy.
Run with python3 examples/decision_probe.py. Money is CNY per fulfilled order.
"""
from fractions import Fraction as F
from itertools import product

# case, defect rates (%) of part 1/part 2/assembly, inspection costs 1/2/end,
# replacement loss (excluding replacing the item), disassembly cost. Parts cost
# 4+18, assembly costs 6 and price is 56 in each published scenario.
CASES = [
    (1, 10, 10, 10, 2, 3, 3, 6, 5),
    (2, 20, 20, 20, 2, 3, 3, 6, 5),
    (3, 10, 10, 10, 2, 3, 3, 30, 5),
    (4, 20, 20, 20, 1, 1, 2, 30, 5),
    (5, 10, 20, 10, 8, 1, 2, 10, 5),
    (6, 5, 5, 5, 2, 3, 3, 10, 40),
]

def probe(row):
    _, x, y, z, _, _, c, loss, _ = row
    a, b, d = (F(v, 100) for v in (x,y,z))
    good = (1-a)*(1-b)*(1-d)
    q = 1-good
    # Cross-check by enumerating the two latent defect indicators and process shock.
    mass = {}
    for i, j, k in product([0, 1], repeat=3):
        mass[i,j,k] = (a if i else 1-a)*(b if j else 1-b)*(d if k else 1-d)
    assert sum(mass.values()) == 1
    assert sum(w for state,w in mass.items() if any(state)) == q
    # Both policies discard failures and restart with new parts. No input tests.
    # E = purchase + assembly + extra + q*E, with revenue collected only once.
    test = (28+c)/good
    skip = (28+loss*q)/good
    assert test == 28 + c + q*test and skip == 28 + q*(loss + skip)
    assert skip-test == (loss*q-c)/good
    # Separate experiment: keep the SAME pair after a failure. No repairs,
    # new process shock, no input tests, no mixing with the inventory.
    ever_bad = sum(w for (i,j,k),w in mass.items() if i or j)
    assert ever_bad == a+b-a*b
    pair_bad_if_failure = ever_bad/q
    next_success = mass[0,0,1]/q*(1-d)
    assert next_success == (1-pair_bad_if_failure)*(1-d)
    return q, F(c,1)/q, skip-test, pair_bad_if_failure, next_success

def main():
    assert [i for i,(a,b) in enumerate(zip(CASES[0],CASES[2])) if a!=b] == [0,7]
    print('case   q      loss_threshold   saving_by_test   bad_pair_given_fail   next_success_same_pair')
    for row in CASES:
        q, limit, delta, posterior, retry = map(float,probe(row))
        print(f'{row[0]:4} {q:7.3%} {limit:15.4f} {delta:16.4f} {posterior:21.3%} {retry:24.3%}')
    assert probe(CASES[0])[2] < 0 < probe(CASES[2])[2]
    assert probe(CASES[0])[0] == F(271,1000)
    assert probe(CASES[0])[4] == F(729,2710)
    # Boundary: with assured good inputs, repeated assembly faces only process risk.
    clean = (0, 0, 0, 10, 0, 0, 3, 6, 5)
    assert probe(clean)[3:] == (0,F(9,10))
    # When loss*q = c, final inspection is cost-neutral.
    assert probe((0,0,0,10,0,0,3,30,5))[2] == 0
    print('OK: controlled pair, event enumeration, cost recursion and boundary checks.')

if __name__ == '__main__':
    main()
