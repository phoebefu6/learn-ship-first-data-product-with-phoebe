"""Python reference for the Thirty Mornings exercise. Internal.
Real part: departures per station, day and hour from the sibling Testing course's seeded 50% sample of HSL trips (CC BY 4.0).
Constructed part: which mornings the delivered file is faulty, and how. python3 mornings_reference.py [--search]"""
import itertools, json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(H, "..", "..", "learn-testing-data-ml-code-with-phoebe", "assets", "tdm-sample.js")
# morning (day of May) -> fault in yesterday's file. Constructed, spread over the month by hand.
FAULTS = {4: "late", 6: "twice", 8: "half", 11: "zeros", 13: "part", 15: "old", 18: "station", 21: "twice", 23: "half", 25: "late", 30: "part"}
CHECKS = ["arrived", "dated", "repeats", "stations", "evening", "total", "each", "peak"]
LEVELS = {"loose": .6, "normal": .4, "tight": .25}
OFF = .10


def load():
    s = open(SRC).read(); d = json.loads(s[s.index("{"):s.rindex(";")])
    A = [[[0] * 24 for _ in range(31)] for _ in range(5)]; t = 0
    for ds, du, si in zip(d["dsec"], d["dur"], d["s"]):
        t += ds
        if du >= 60: A[si][t // 86400][t % 86400 // 3600] += 1
    return A, d["meta"]


def delivered(A, m):
    """The file that arrives on the morning of day m (1-based), holding day m-1. Index of yesterday is m-2."""
    y = m - 2; f = FAULTS.get(m); g = [A[s][y][:] for s in range(5)]; date = y; rep = False
    if f == "late": g = None
    elif f == "old": g = [A[s][y - 1][:] for s in range(5)]; date = y - 1
    elif f == "twice": g = [[2 * v for v in r] for r in g]; rep = True
    elif f == "half": g = [[v if h < 14 else 0 for h, v in enumerate(r)] for r in g]
    elif f == "station": g[1] = [0] * 24
    elif f == "zeros":
        for s in (0, 3, 4): g[s] = [0] * 24      # 030, 041, 021 lose their leading zero and match nothing
    elif f == "part": g = [[v * 6 // 10 for v in r] for r in g]
    return g, date, rep


def days(A, m):
    return [x for x in range(m - 4, m - 1) if x >= 0]


def answer(A, m, g, date):
    """Average of the last three days. The delivered file replaces yesterday; with no new day the two older days are used."""
    y = m - 2; out = []
    for s in range(5):
        v = [sum(A[s][x]) for x in days(A, m) if x != y]
        if g is not None: v.append(sum(g[s]))
        out.append(sum(v) / len(v) if v else 0)
    return out


def fails(A, m, g, date, rep, lv):
    y = m - 2; bad = set()
    if g is None: return {"arrived", "dated"}
    if date != y: bad.add("dated")
    if rep: bad.add("repeats")
    T = [sum(r) for r in g]
    if min(T) == 0: bad.add("stations")
    if sum(sum(r[20:]) for r in g) == 0: bad.add("evening")
    h = [x for x in range(y - 3, y) if x >= 0]
    if h:
        us = [sum(sum(A[s][x]) for x in h) / len(h) for s in range(5)]
        if abs(sum(T) / sum(us) - 1) > LEVELS[lv]: bad.add("total")
        if any(abs(T[s] / us[s] - 1) > LEVELS[lv] for s in range(5)): bad.add("each")
    hh = [sum(r[k] for r in g) for k in range(24)]; pk = hh.index(max(hh))
    if not 15 <= pk <= 18: bad.add("peak")
    return bad


def run(A, on, lv="normal"):
    rows = []
    for m in range(2, 32):
        g, date, rep = delivered(A, m); got = answer(A, m, g, date)
        y = m - 2; true = [sum(A[s][y]) for s in range(5)]
        right = answer(A, m, [A[s][y] for s in range(5)], y)
        wrong = any(abs(a - b) > OFF * b for a, b in zip(got, right))
        fired = sorted(fails(A, m, g, date, rep, lv) & set(on))
        rows.append(dict(m=m, fault=FAULTS.get(m), wrong=wrong, fired=fired,
                         state=("warned" if wrong else "false") if fired else ("silent" if wrong else "right")))
    c = {k: sum(r["state"] == k for r in rows) for k in ("right", "silent", "warned", "false")}
    return c, rows


if __name__ == "__main__":
    A, meta = load()
    ladder = {"none": [], "arrived": ["arrived"], "precise": ["dated", "repeats", "stations", "evening"], "precise+total": ["dated", "repeats", "stations", "evening", "total"], "all": CHECKS}
    out = {}
    for lv in LEVELS:
        for k, v in ladder.items(): out[f"{k}|{lv}"] = run(A, v, lv)[0]; print(k, lv, out[f"{k}|{lv}"])
    for r in run(A, CHECKS, "normal")[1]: print(r)
    if "--search" in sys.argv:
        best = {}
        for lv in LEVELS:
            for r in range(9):
                for on in itertools.combinations(CHECKS, r):
                    c = run(A, on, lv)[0]; best.setdefault((c["silent"], c["false"]), []).append((r, lv, on))
        fr = [k for k in best if not any((o[0] <= k[0] and o[1] <= k[1] and o != k) for o in best)]
        for k in sorted(fr): print("FRONTIER silent,false", k, len(best[k]), min(best[k], key=lambda z: z[0]))
