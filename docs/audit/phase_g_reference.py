"""Optional independent check of the archived Phase G statistics by direct pair enumeration.

Run from the repository root with NumPy. Reads the fixed CSV and the published scores only.
"""
import csv
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = HERE.parents[1] / "baseline/runs/6c-v3/processed_mainonly.csv"
DIGEST = "bff138c2151c01499655ac2a8b7ee6f18945f079475298cf8994768e572a6967"


def replay(x, y):
    center, scale = x.mean(axis=0), x.std(axis=0)
    matrix = np.column_stack((np.ones(len(y)), (x-center)/scale))
    coef = np.zeros(3)

    def probability(z):
        return 1/(1+np.exp(-np.clip(z, -500, 500)))

    for _ in range(2000):
        coef -= .05 * (matrix.T @ (probability(matrix @ coef) - y)) / len(y)
    return lambda t: probability(coef[0] + ((t-center)/scale) @ coef[1:])


def direct(score, y, branch, hits):
    def compare(keep):
        i, j = keep & (y == 1), keep & (y == 0)
        pos, neg = branch[i], branch[j]
        wins = (np.sign(score[i, None] - score[None, j]) + 1.) / 2
        counts = np.bincount(branch[keep])
        weights = 1./counts[pos, None]/counts[neg][None, :]
        return wins, pos, neg, np.average(wins, weights=weights)

    allwins, _, _, all_balanced = compare(hits >= 0)
    first = allwins[hits[y == 1] == 0].mean()
    wins, p, n, rep_balanced = compare(hits > 0)
    same = p[:, None] == n[None, :]
    both = sorted(set(p) & set(n))
    macro = np.mean([wins[np.ix_(p == u, n == u)].mean() for u in both])
    eligible = np.isin(p, both)[:, None] & np.isin(n, both)[None, :]
    cell_weights = 1./np.bincount(p)[p, None]/np.bincount(n)[n][None, :]
    distinct = eligible & ~same
    return dict(all_rows=allwins.mean(), first_vs_unflagged=first, repeats=wins.mean(),
                equal_id_mass_all=all_balanced, equal_id_mass_repeats=rep_balanced,
                different_id_pairs=wins[~same].mean(), same_id_pairs=wins[same].mean(),
                same_id_equal_ids=macro, mixed_ids_only=wins[eligible].mean(),
                mixed_distinct_equal_ids=np.average(wins[distinct], weights=cell_weights[distinct]))


def main():
    if sha256(CSV.read_bytes()).hexdigest() != DIGEST:
        raise SystemExit("Unknown input")
    groups = defaultdict(list)
    with CSV.open(encoding="utf-8-sig", newline="") as stream:
        for r in csv.DictReader(stream):
            groups[r["program"], r["repetition"]].append(r)
    models, tests = {}, {}
    for k, rows in groups.items():
        x = np.array([[int(r["path_length"]), int(r["branch_hit_count"])] for r in rows])
        y = np.array([int(r["is_interesting"]) for r in rows])
        b = np.unique([r["branch_id"] for r in rows], return_inverse=True)[1].reshape(-1)
        models[k] = replay(x, y)
        tests[k] = (x, y, b)

    pending = {(i, j) for i in groups for j in groups if i != j}
    errors = []
    with (HERE / "G_SCORES.tsv").open(encoding="utf-8", newline="") as stream:
        for r in csv.DictReader(stream, delimiter="\t"):
            i = r["train"], r["train_run"]
            j = r["test"], r["test_run"]
            pending.remove((i, j))
            x, y, b = tests[j]
            stats = direct(models[i](x), y, b, x[:, 1])
            for name, score in stats.items():
                error = abs(score - float(r[name]))
                if not error < 5.1e-9:
                    raise SystemExit(f"Difference in {i} to {j} for {name}: {error}")
                errors.append(error)
    if pending or len(errors) != 900:
        raise SystemExit("Missing scores")
    print(f"Verified {len(errors)} statistics. Largest rounding difference {max(errors):.4g}.")


if __name__ == "__main__":
    main()
