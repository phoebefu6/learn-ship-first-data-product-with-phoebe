# The starter product

A small data product you can run, break and copy. Each morning it answers one question for the crew that moves bikes: how many bikes does each of five stations need today?

## Run it

```
pip install -r requirements.txt
python refresh.py --today 2021-05-08
streamlit run app.py
```

Use a date from 2 May to 1 June 2021. Those are the mornings the sample can answer.

## Break it

```
python refresh.py --today 2021-05-09 --fault half
```

Faults you can try: `late`, `twice`, `half`, `zeros`. Look at the page after each one.

## What is inside

| File | Job |
|---|---|
| `data/` | One trip file for each day, as if a system delivered it overnight |
| `checks.py` | Five checks, each with one plain sentence when it fails |
| `refresh.py` | Reads, checks, works out the answer, saves it |
| `app.py` | The page people open |
| `schedule-example.yml` | An example of running it every morning on GitHub |
| `spreadsheet-one-week.csv` | The first seven days, for the spreadsheet route |
| `test_starter.py` | Runs a normal morning and four bad ones |

Keep company data out of a public repository. For real work, use the tools your company has approved.

## Data

City bike trips in Helsinki and Espoo, May 2021. Published by Helsinki Region Transport (HSL), data owned by City Bike Finland, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source: https://dev.hsl.fi/citybikes/od-trips-2021/2021-05.csv

Changed for teaching: a 50% random sample of trips from the five busiest stations, split into one file per day, with a trip number added. So the counts are about half of the real ones.
