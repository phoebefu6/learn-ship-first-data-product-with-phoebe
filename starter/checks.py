"""Five checks on yesterday's file. Each returns None when it passes, or one plain sentence when it fails."""
import pandas as pd

STATIONS = ["030", "126", "113", "041", "021"]


def arrived(trips, day):
    if trips is None or trips.empty:
        return f"The trip file for {day} has not arrived."


def dated(trips, day):
    newest = trips["left_at"].max().date()
    if newest != day:
        return f"The newest trip in the file is from {newest}, and we expected {day}."


def repeats(trips, day):
    n = int(trips["trip_id"].duplicated().sum())
    if n:
        return f"{n} trips appear more than once."


def stations(trips, day):
    missing = [s for s in STATIONS if s not in set(trips["from_station"])]
    if missing:
        return f"No trips from station {', '.join(missing)}."


def evening(trips, day):
    if not (trips["left_at"].dt.hour >= 20).any():
        return f"The file stops at {trips['left_at'].max():%H:%M}, so the day is not complete."


def run(trips, day):
    problem = arrived(trips, day)
    if problem:
        return [problem]
    return [p for p in (c(trips, day) for c in (dated, repeats, stations, evening)) if p]
