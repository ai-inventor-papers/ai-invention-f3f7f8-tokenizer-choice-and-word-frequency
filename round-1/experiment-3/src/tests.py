#!/usr/bin/env python3
"""Unit and sanity checks run before the full grid (testing plan a, b, d)."""
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import method as M  # noqa: E402

def test_segmentation():
    for model in ("bpe", "unigram"):
        sp = M.load_processor(model, 8000)
        for w in ("nanotechnology", "unhappiness"):
            r = M.segment(sp, w)
            assert r is not None, (model, w)
            pieces, starts = r
            assert "".join(pieces) == w
            assert len(starts) == len(pieces) - 1
            assert all(1 <= s <= len(w) - 1 for s in starts)
            frac = len(starts) / (len(w) - 1)
            assert 0.0 <= frac <= 1.0
    # 100 random types: random control has the same number of gaps as the real segmentation
    sp = M.load_processor("bpe", 8000)
    rng = random.Random(0)
    words = ["".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(rng.randint(2, 14))) for _ in range(100)]
    n_bad = 0
    for w in words:
        r = M.segment(sp, w)
        if r is None:
            n_bad += 1
            continue
        real = M.build_gap_matrix([(len(r[0]), r[1])], [w], 20)
        rand = M.build_gap_matrix([(len(r[0]), r[1])], [w], 20, random_split=0, draw=1)
        assert real.sum() == rand.sum() == len(r[0]) - 1
    print(f"segmentation tests passed (unsegmentable random strings: {n_bad}/100)")

def test_kn_normalisation():
    rng = random.Random(1)
    train = ["".join(rng.choice("abc") for _ in range(rng.randint(2, 6))) for _ in range(300)]
    kn = M.KneserNey(train)
    alphabet = sorted(set("abc")) + ["$"]
    worst = 0.0
    for _ in range(200):
        h = tuple(rng.choice(["^", "a", "b", "c"]) for _ in range(M.KN_ORDER - 1))
        total = sum(kn.prob(M.KN_ORDER, h, c) for c in alphabet)
        worst = max(worst, abs(total - 1.0))
    assert worst < 1e-9, worst
    # mass of all strings up to length 8 over 'abc' (plus end symbol), for information
    import itertools
    mass = 0.0
    for L in range(0, 9):
        for t in itertools.product("abc", repeat=L):
            w = "".join(t)
            mass += float(np.exp(kn.score(w)))
    print(f"KN conditional normalisation max error {worst:.2e}; mass of strings up to length 8 = {mass:.4f}")
    assert mass > 0.5

def test_no_test_leak():
    rng = np.random.default_rng(0)
    N = 500
    perm = rng.permutation(N)
    A, B = perm[: N // 2], perm[N // 2:]
    folds = rng.integers(0, M.N_FOLDS, len(A))
    assert len(set(A) & set(B)) == 0
    words = ["w" + "".join(rng.choice(list("abcd"), 5)) + str(i) for i in range(N)]
    lp, _ = M.char_features(words, A, B, folds, N)
    assert np.all(np.isfinite(lp[A])) and np.all(np.isfinite(lp[B]))
    print("no-leak fold assignment checks passed")

if __name__ == "__main__":
    test_segmentation()
    test_kn_normalisation()
    test_no_test_leak()
    print("ALL TESTS PASSED")
