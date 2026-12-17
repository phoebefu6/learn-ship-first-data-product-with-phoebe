# Source map - Ship Your First Data Product

Internal. Single track, 8 sessions of 45 minutes. Page codes a1 to a8; say "session 1" to "session 8" on pages.
For analysts and data scientists who know some SQL or Python and have never shipped. A spreadsheet route is offered in sessions 3, 4 and 6.
Result: one small product with at least three real users, and a two-week review.

## 1. Sessions, documents

| Session | Document or thing made |
|---|---|
| 1 Pick one question | one sentence: who asks, what they decide, how often, what they do today |
| 2 Cut it to two weeks | one-page plan with a time budget and a "not now" list |
| 3 Get data you can trust | one clean table and its definitions (what counts, what one row is, who owns it) |
| 4 Make it run without you | a job that has run twice without help |
| 5 Catch the bad morning | five checks and one honest "not ready" message |
| 6 One screen, one answer | a working page, tested with one person |
| 7 Launch to three people | three users, a launch note, a name to call |
| 8 The first two weeks | a two-week review: keep, fix or stop, and a 5-minute demo |

## 2. Seams (link once where useful, do not reteach). Base https://phoebefu6.github.io/<slug>/

learn-asking-right-questions-as-da-with-phoebe (first meeting, s1) · learn-product-thinking-with-phoebe (cutting, saying no, s2) ·
learn-requirements-specs-with-phoebe (specs, s2) · learn-data-pipelines-with-phoebe (how pipelines work, s4) ·
learn-testing-data-ml-code-with-phoebe (unit tests and checks, s5; uses the same trips) · learn-data-reliability-with-phoebe (targets, on-call, s5) ·
learn-dashboard-design-with-phoebe (layout, s6) · learn-change-management-with-phoebe (wider adoption, s7) ·
learn-product-analytics-with-phoebe (measuring use, s8) · learn-data-product-owner-with-phoebe (what comes next, s8) ·
learn-ship-data-app-aws-with-phoebe (hosting for a company, s7) · learn-github-for-builders-with-phoebe (s4)

## 3. Running case

Wrenfold is a constructed city bike-share operator (the same one as in Testing Data & ML Code). Say on pages: "Wrenfold is constructed. The trips are real: Helsinki, May 2021."
Every morning a crew of two with one van fills stations before 8:00. The person we build for: the crew lead. The analyst (the learner's stand-in) builds the product. People have roles, never names; they/them.
Question: "How many bikes does each of our five busiest stations need today?" Answer: the average of the last three days of departures from that station.
Today, before the product: the crew lead opens a shared spreadsheet, filled by hand, often two days old (constructed).

REAL, computed (`mornings_reference.py`; sample is 50% of trips from the five busiest stations, so counts are about half the real ones):
- Sample: 13,810 trips; 344 last under 60 seconds and are not counted (usually a bike put straight back: our definition, a choice); 13,466 counted. 31 daily files.
- Raw public file: 814,676 lines, 407,338 different rows: EVERY ROW APPEARS EXACTLY TWICE in the published May 2021 file (real fact; counted for the Testing course). Great story for "no repeats".
- Station ids are text: 030, 126, 113, 041, 021. Read as numbers, 030, 041 and 021 become 30, 41 and 21 and match nothing. Names: 030 Itämerentori, 126 Kalasatama (M), 113 Pasila railway station, 041 Ympyrätalo, 021 Töölönlahdenkatu.
- FIRST IDEA THAT FAILED: "Which station should we fill first?" The answer is 030 on all 30 mornings (2 to 31 May). It was truly the busiest on 26 of those 30 days. An answer that never changes needs no product. "How many for each?" does change: for 030 it runs from 89 (2 May) and 101 (9 May) to 109 (27 May) and 142 (31 May).
- Answers for 9 May: 030 101, 113 85, 126 69, 041 58, 021 51 (what then left: 80, 67, 64, 55, 71). The page sorts by size. For 8 May, 030 is 87.
- Daily totals, all five stations, 1 to 31 May: 320 350 372 260 201 389 354 345 337 428 619 669 583 528 421 505 314 443 393 416 415 533 402 574 571 159 481 555 524 525 480. 26 May had 159 trips after 571 the day before. We do NOT know why: never say rain or a holiday.
- How far off (average miss in bikes per station per day): average of three days 20.7; average of seven days 21.4; yesterday only 22.9 (150 station-days each); same day last week 33.3 (115 station-days). Small differences between the first three: simple rules, close together.
- Busiest hour over the month: 16:00 (1,384 trips). 6:00 to 9:59 has 1,866 trips.

FAULTS ARE CONSTRUCTED, 11 of 30 mornings, more than a normal month for practice: 4 May late, 6 twice, 8 stopped at 14:00, 11 three ids lost a leading zero, 13 four of ten trips lost, 15 the day before sent again, 18 one station missing, 21 twice, 23 stopped at 14:00, 25 late, 30 four of ten lost.
A number is "wrong" when any station is more than 10% from what the full file gives. Full-file against faulty, for station 030: 6 May 74 against 91; 8 May 87 against 65; 13 May 146 against 124; 21 May 97 against 132.

Exercise results (right / wrong and silent / wrong with a warning / warning not needed, of 30; "usual" at 40%):
| Checks | right | silent | warned | not needed |
|---|---|---|---|---|
| none | 21 | 9 | 0 | 0 |
| only "a file arrived" | 20 | 8 | 1 | 1 |
| four exact checks (yesterday's, no repeats, all stations, day complete) | 19 | 2 | 7 | 2 |
| all five exact (add "arrived") | 19 | 2 | 7 | 2 |
| everything on (8) | 9 | 1 | 8 | 12 |
All 768 designs searched (256 sets at 3 limits, 25%, 40%, 60%). None reaches 0 and 0. The best trade-offs: 3 silent and 0 not needed; 2 and 1; 1 and 5; 0 and 15.
Leaving out "yesterday's file" but keeping "arrived" gives 2 and 1: it scores better only because on 15 May the old file happened to give a close number. We would still keep the check: next time luck may not help. Good teaching point.
The two that stay silent with exact checks: 13 and 30 May, where part of the file was lost. A total check at 40% does not see 13 May either: the day before was so busy that the cut file looks ordinary.
11 faults but 9 wrong mornings: on 15 and 25 May the number was still within 10%.

## 3b. The starter product (folder `starter/` in the repository; tested on every clean morning and four faults)

Link: https://github.com/phoebefu6/learn-ship-first-data-product-with-phoebe/tree/main/starter . Quote code only from these files; they run as printed (pandas 2, Streamlit 1.58).
`python refresh.py --today 2021-05-09` prints `OK`. Faults print:
- late: `HELD: The trip file for 2021-05-08 has not arrived.`
- twice: `HELD: 351 trips appear more than once.`
- half: `HELD: The file stops at 13:56, so the day is not complete.`
- zeros: `HELD: No trips from station 030, 041, 021.`
On a bad morning the last good answer stays, and the page says: "Today's numbers are not ready. The file stops at 13:56, so the day is not complete. This is the answer for 2021-05-08."
refresh.py: reads yesterday's file, runs five checks, averages three days, writes answer.csv to a second file then swaps it (os.replace), writes status.json.
Schedule example uses 03:17 UTC. `spreadsheet-one-week.csv` is for people who do not code: pivot by from_station and day.
Use dates 2 May to 1 June 2021. Run with today's real date and it correctly says the file has not arrived.

## 3c. Fixed by finished sessions (match)

- Success line: "they open the page on at least eight of ten working days", written in session 1. Session 8 compares with it.
- 9 May with a file that stopped at 14:00: station 030 would show 79 instead of 101.
- Session 1 homework: ten past answers, kept for session 5.
- Session 2 time budget: ten working days. Session 7: the three users are the crew lead, the evening crew lead and the operations planner.
- Session 8, constructed first two weeks (10 working days): the crew lead opened it on 9 days, the evening crew lead on 4, the planner on 1. Two mornings held by a check, both with a message, nobody called. One question from a user: "Is this for today or yesterday?" Decision: keep it, fix the date line, stop building the planner's extra view.

## 4. Verified facts (read at source 2026-12-17; quote only these words)

| id | Source | Usable words |
|---|---|---|
| SU | Basecamp, Shape Up, Set Boundaries | appetite: "You can think of the appetite as a time budget for a standard team size." · "Estimates start with a design and end with a number. Appetites start with a number and end with a design." · "fixed time, variable scope" |
| MVP | Eric Ries, August 2009 | "that version of a new product which allows a team to collect the maximum amount of validated learning about customers with the least effort" · "MVP, despite the name, is not about creating minimal products." |
| GHA | GitHub Docs, schedule event | PARAPHRASE ONLY, no quotes: runs can be delayed when GitHub is busy; cron times are UTC by default; shortest gap is 5 minutes; in public repositories schedules stop after 60 days without activity |
| STC | Streamlit docs, caching | st.cache_data is for "functions that return data" · "`ttl` sets a time to live on a cached function." |
| STS | Streamlit docs, share your app | "if your repo is private your app will be private and if your repo is public your app will be public" · "A private app will not be visible to anyone else unless you grant them explicit permission." |
| SEC | Streamlit docs, secrets | "Storing unencrypted secrets in a git repository is a bad practice." |
| DBT | dbt docs, freshness, updated December 2026 | warn_after: "How old the most recent data can be before a freshness check reports a warning." and error_after for an error |
| RT | Nielsen, response times, 1993 (update 2014) | 1 second "is about the limit for the user's flow of thought to stay uninterrupted" · 10 seconds "is about the limit for keeping the user's attention focused on the dialogue" |
| PB | GOV.UK, beta phase, updated February 2021 | "You'll start in private beta by inviting a limited number of people to use your service." |
| OSR | Python docs, os.replace | PARAPHRASE: a successful rename happens in one step on the same file system |
| GDS | GOV.UK Service Manual phases (2016, updated 2019-2021; retiring page updated August 2025) | discovery: "You should not start building your service in discovery." · finished "when you've decided whether or not you want to move on to alpha" · alpha: "try out different solutions to the problems you learnt about during discovery" · beta: "take your best idea from alpha and start building it for real", private then public · live: "supporting the service in a sustainable way, and continuing to iterate" · retire "if you find out users do not need it anymore" |
| GDS-US | GOV.UK Writing user stories (2016) | "As a", "I need/want/expect to", "So that" · "it's done when" · acceptance criteria are "a list of outcomes that you use as a checklist" |
| NN5 | Nielsen, NN/g, March 2000 | "The best results come from testing no more than 5 users and running as many small tests as you can afford" · 85% of problems after five, built on an average find rate of 31% per user · test more with "several highly distinct groups of users". Contested: the 31% is an average, not a law |
| SLO | Google SRE book, chapter 4 (2017) | SLO: "a target value or range of values for a service level" · "Start by thinking about (or finding out!) what your users care about, not what you can measure" |
| SRE6 | Google SRE book, chapter 6 (2017) | "Every page should be actionable." · "Can I take action in response to this alert?" |
| NNH | Nielsen heuristics, 1994, reviewed January 2024 | "The design should always keep users informed about what is going on" |
| NNE | Kaplan, NN/g, September 2021 | "Do not default to totally empty states." · communicate status, give learning cues, give direct pathways |
| OST | Torres, Product Talk, December 2023 | opportunity = "an unmet customer need, pain point, or desire" |
| WC | W3C WCAG 2.2, contrast minimum | 4.5:1 for text, 3:1 for large text |
| LP | NIST glossary, least privilege | "the minimum necessary to accomplish assigned tasks" |

## 5. Not covered: forecasting methods, company hosting and security sign-off, orchestration tools, large-scale adoption. Say who to ask instead.
