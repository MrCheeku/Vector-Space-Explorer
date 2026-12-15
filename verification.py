"""Independent check of our results with NumPy and SymPy."""
import numpy as np
import sympy as sp


def verify(r):
    S = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in row] for row in r["A"]])
    s_rank, s_piv = S.rank(), list(S.rref()[1])
    n_rank = int(np.linalg.matrix_rank(np.array(r["A"], dtype=float)))
    rows = [("Rank", r["rank"], n_rank, s_rank),
            ("Dimension", r["rank"], n_rank, s_rank),
            ("Independent", r["independent"], n_rank == r["n"], s_rank == r["n"]),
            ("Pivot columns", [p+1 for p in r["pivots"]], "n/a", [p+1 for p in s_piv])]
    if r["det"] is not None:
        rows.append(("Determinant", r["det"], round(float(np.linalg.det(np.array(r["A"], float))), 6), S.det()))
    ok = n_rank == s_rank == r["rank"] and s_piv == r["pivots"]
    if r["det"] is not None:
        ok = ok and str(S.det()) == str(r["det"])
    return rows, ok
