"""Own linear algebra algorithms in exact rational arithmetic (no NumPy/SymPy)."""
import re
from fractions import Fraction


def parse_vector(text, dim):
    parts = text.strip().strip("()[]").replace(",", " ").split()
    if len(parts) != dim:
        raise ValueError(f"'{text.strip()}' needs exactly {dim} numbers.")
    try:
        if any(len(p) > 20 or not re.fullmatch(r"[+-]?(\d+\.?\d*|\.\d+)(/[+-]?\d+)?", p, re.ASCII) for p in parts):
            raise ValueError
        return [Fraction(p) for p in parts]
    except (ValueError, ZeroDivisionError):
        raise ValueError(f"Invalid number in '{text.strip()}'. Use 2, -0.5 or 3/4.")


def fmt(M):
    return "\n".join("[ " + "  ".join(f"{str(x):>6}" for x in row) + " ]" for row in M)


def rref(matrix):
    M, pivots, steps = [r[:] for r in matrix], [], []
    r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        ops = []
        if p != r:
            M[r], M[p] = M[p], M[r]
            ops.append((f"R{r+1} <-> R{p+1}", [x[:] for x in M]))
        k = M[r][c]
        if k != 1:
            M[r] = [x / k for x in M[r]]
            ops.append((f"R{r+1} -> R{r+1} / ({k})", [x[:] for x in M]))
        for i in range(len(M)):
            f = M[i][c]
            if i != r and f != 0:
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
                ops.append((f"R{i+1} -> R{i+1} - ({f})R{r+1}", [x[:] for x in M]))
        steps += ops
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    return M, pivots, steps


def det(A, log=None):
    """Determinant by cofactor expansion along the first row."""
    if len(A) == 1:
        return A[0][0]
    total = Fraction(0)
    for j, a in enumerate(A[0]):
        minor = [row[:j] + row[j+1:] for row in A[1:]]
        cof = (-1) ** j * det(minor)
        if log is not None:
            log.append(f"a1{j+1} = {a}, cofactor C1{j+1} = {cof}")
        total += a * cof
    return total


def analyse(vectors, dim, b=None):
    if not vectors:
        raise ValueError("Enter at least one vector.")
    if len(vectors) > 8:
        raise ValueError("Please use at most 8 vectors.")
    n = len(vectors)
    A = [[v[i] for v in vectors] for i in range(dim)]
    R, pivots, steps = rref(A)
    rank = len(pivots)
    relations = []
    for f in (c for c in range(n) if c not in pivots):
        terms = [f"({R[i][f]})v{p+1}" for i, p in enumerate(pivots) if R[i][f] != 0]
        relations.append(f"v{f+1} = " + (" + ".join(terms) or "0"))
    if rank == 0:
        span = "Only the origin {0}"
    elif rank == dim:
        span = f"All of R^{dim}"
    else:
        span = "A line through the origin" if rank == 1 else "A plane through the origin"
    res = dict(dim=dim, n=n, vectors=vectors, A=A, R=R, pivots=pivots, steps=steps,
               rank=rank, independent=rank == n, relations=relations, span=span,
               basis=[vectors[p] for p in pivots], det=None, cofactors=[], system=None)
    if n == dim:
        res["det"] = det(A, res["cofactors"])
    if b is not None:
        aug = [row + [b[i]] for i, row in enumerate(A)]
        S, piv, s_steps = rref(aug)
        ok = n not in piv
        sol = None
        if ok:
            sol = [Fraction(0)] * n
            for i, p in enumerate(piv):
                sol[p] = S[i][n]
        res["system"] = dict(aug=aug, steps=s_steps, consistent=ok, solution=sol,
                             unique=ok and rank == n)
    return res


def meaning(r):
    """Plain-English geometric meaning of the result."""
    d, k = r["dim"], r["rank"]
    kind = {0: "only the origin, so every vector is the zero vector.",
            1: "a line through the origin: all vectors point along one direction.",
            2: "a plane through the origin." if d == 3 else "all of R^2: any point can be reached."}.get(k, "all of R^3: any point can be reached.")
    ind = "No vector is a combination of the others." if r["independent"] else "At least one vector is a combination of the others, so it adds nothing new."
    return f"Geometrically the vectors reach {kind} {ind}"
