from fractions import Fraction


def solve_determined(rows, n_cols):
    """rows: list of [coeffs: dict[col, Fraction], bx, by]. Returns {col: (x, y)}."""
    pivots, used = {}, set()
    for col in range(n_cols):
        pr = next(
            (i for i, r in enumerate(rows) if i not in used and col in r[0]), None
        )
        if pr is None:
            continue
        used.add(pr)
        pivots[col] = pr
        r = rows[pr]
        pv = r[0][col]
        r[0] = {k: v / pv for k, v in r[0].items()}
        r[1] /= pv
        r[2] /= pv
        for i, o in enumerate(rows):  # eliminate above AND below
            if i == pr or col not in o[0]:
                continue
            f = o[0][col]
            for k, v in r[0].items():
                nv = o[0].get(k, 0) - f * v
                if nv == 0:
                    o[0].pop(k, None)
                else:
                    o[0][k] = nv
            o[1] -= f * r[1]
            o[2] -= f * r[2]
    return {
        c: (rows[p][1], rows[p][2]) for c, p in pivots.items() if len(rows[p][0]) == 1
    }
