import json, subprocess, os
import mornings_reference as R
A, _ = R.load(); js = json.loads(subprocess.check_output(["node", os.path.join(R.H, "mornings_node.js")])); bad = 0
def py(lv, b):
    c, rows = R.run(A, [k for i, k in enumerate(R.CHECKS) if b >> i & 1], lv)
    return [c["right"], c["silent"], c["warned"], c["false"], "".join(r["state"][0] for r in rows)]
for lv in R.LEVELS:
    for b in range(256): bad += py(lv, b) != js[f"{lv}{b}"]
A[0][5][12] += 60; planted = sum(py("normal", b) != js[f"normal{b}"] for b in range(256))
print(f"{len(js)} designs, {bad} differ; planted fault changes {planted}"); raise SystemExit(bool(bad) or not planted)
