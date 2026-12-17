"""Write starter/data/*.csv (one file per day) and the spreadsheet-route files from the sibling course's real sample."""
import csv, json, os, datetime as dt
import mornings_reference as R
d = json.loads((lambda s: s[s.index("{"):s.rindex(";")])(open(R.SRC).read()))
out = os.path.join(R.H, "..", "starter", "data"); os.makedirs(out, exist_ok=True)
t = 0; days = {}; n = 0
for ds, du, di, s, r in zip(d["dsec"], d["dur"], d["dist"], d["s"], d["r"]):
    t += ds; when = dt.datetime(2021, 5, 1) + dt.timedelta(seconds=t); n += 1
    days.setdefault(when.date(), []).append([n, when.strftime("%Y-%m-%d %H:%M:%S"), d["ids"][s], d["ids"][r], du, di])
H = ["trip_id", "left_at", "from_station", "to_station", "seconds", "metres"]
for k, rows in sorted(days.items()):
    with open(os.path.join(out, f"{k}.csv"), "w", newline="") as f: w = csv.writer(f); w.writerow(H); w.writerows(rows)
with open(os.path.join(out, "..", "stations.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["station", "name"]); w.writerows(zip(d["meta"]["forecast"], d["meta"]["names"]))
with open(os.path.join(out, "..", "spreadsheet-one-week.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(H); [w.writerow(x) for k in sorted(days) if k.day <= 7 for x in days[k]]
print(len(days), "days", n, "trips")
