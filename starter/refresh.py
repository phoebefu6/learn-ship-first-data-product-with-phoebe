"""Work out how many bikes will leave each station today. Run it once every morning.

    python refresh.py --today 2021-05-08                  a normal morning
    python refresh.py --today 2021-05-08 --fault half     practise a bad one (late, twice, half, zeros)
"""
import argparse
import json
import os
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

import checks

HERE = Path(__file__).parent
OUT = HERE / "out"


def read_day(day):
    path = HERE / "data" / f"{day}.csv"
    if not path.exists():
        return None
    # Station ids are text. As numbers, 030 becomes 30 and matches nothing.
    return pd.read_csv(path, dtype={"from_station": str, "to_station": str}, parse_dates=["left_at"])


def break_it(trips, fault):
    """Damage the file on purpose, so you can see what your users would see."""
    if fault == "late":
        return None
    if fault == "twice":
        return pd.concat([trips, trips])
    if fault == "half":
        return trips[trips["left_at"].dt.hour < 14]
    if fault == "zeros":
        return trips.assign(from_station=trips["from_station"].str.lstrip("0"))
    return trips


def count(trips):
    real = trips[trips["seconds"] >= 60]  # under a minute is usually a bike put straight back
    return real.groupby("from_station").size()


def write_safely(text, path):
    """Write to a second file, then swap. A reader never sees a half-written file."""
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--today", type=date.fromisoformat, default=date.today())
    p.add_argument("--fault", choices=["late", "twice", "half", "zeros"])
    a = p.parse_args()
    OUT.mkdir(exist_ok=True)
    yesterday = a.today - timedelta(days=1)

    trips = break_it(read_day(yesterday), a.fault)
    problems = checks.run(trips, yesterday)
    status = {"checked_for": str(a.today), "ok": not problems, "problems": problems,
              "ran_at": datetime.now().isoformat(timespec="seconds")}

    if not problems:
        older = [read_day(yesterday - timedelta(days=n)) for n in (1, 2)]
        table = pd.concat([count(t) for t in [trips, *older] if t is not None], axis=1).fillna(0)
        answer = table.mean(axis=1).round().astype(int).rename("bikes").rename_axis("station").reset_index()
        names = pd.read_csv(HERE / "stations.csv", dtype={"station": str})
        answer = answer.merge(names, on="station").sort_values("bikes", ascending=False).assign(answer_for=str(a.today))
        write_safely(answer.to_csv(index=False), OUT / "answer.csv")
    # When a check fails, yesterday's answer.csv is left alone. The page explains why.
    write_safely(json.dumps(status, indent=2), OUT / "status.json")

    print("OK" if not problems else "HELD: " + " ".join(problems))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
