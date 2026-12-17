#!/usr/bin/env python3
"""Write index.html for learn-ship-first-data-product-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("❓", G, "Find a question someone asks every week, and test whether the answer changes enough to be worth a product.", ["Four signs", "The ten-day test", "One sentence"], "▶ Start here"),
 "a2": ("✂️", G, "Set a time budget first, keep only what one person needs, and write down what you leave out.", ["Time budget", "The smallest version", "The not-now list"], None),
 "a3": ("🧾", Y, "Find the source, agree what each number counts, and ask for access the right way.", ["One row is what?", "Definitions", "Asking for access"], None),
 "a4": ("⏰", Y, "Turn a notebook into a job that runs each morning and can safely run twice.", ["From notebook to job", "A schedule", "Safe to repeat"], None),
 "a5": ("🌧️", O, "Late, doubled and missing data. Test your checks on 30 real mornings and write the honest message.", ["Exact checks", "Needless warnings", "Last good answer"], "the main exercise"),
 "a6": ("🖥️", Y, "The answer first, how fresh it is second, and almost nothing else. Then watch one person use it.", ["Answer first", "Show the date", "Test with one"], None),
 "a7": ("🚀", O, "Give access to three people, tell them what it does and does not do, and give them a name to call.", ["Three users", "The launch note", "Who to call"], "launch"),
 "a8": ("🔍", O, "Who came back, what broke, and a clear choice: keep, fix or stop.", ["Who came back", "What broke", "Keep, fix, stop"], "final demo"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "One question", "a2": "Two weeks", "a3": "Trusted data", "a4": "Runs alone", "a5": "Bad morning", "a6": "One screen", "a7": "Launch", "a8": "Two-week review"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "First Data\nProduct", "centerColor": "#143F5E", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 I have never shipped anything", [(f"S{i}", L[f"a{i}"]) for i in range(1, 9)], "in order, one or two a week"),
        path("📓 I have a notebook people like", [("S1", L["a1"]), ("S4", L["a4"]), ("S5", L["a5"]), ("S7", L["a7"])], "make it run, make it honest, give it away"),
        path("📣 It is live and I am not sure it works", [("S5", L["a5"]), ("S6", L["a6"]), ("S8", L["a8"])], "checks, one screen, then the review"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Eight hands-on sessions for analysts and data scientists who have never shipped: one question, one small data product, three real users and an honest two-week review. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Ship Your First Data Product with Phoebe">
<meta property="og:description" content="One question, one small data product, three real users. Eight hands-on sessions.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-ship-first-data-product-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-ship-first-data-product-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Ship Your First Data Product with Phoebe">
<meta name="twitter:description" content="One question, one small data product, three real users. Eight hands-on sessions.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-ship-first-data-product-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Ship Your First Data Product with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Let's Ship It End to End</div>
    <h1>Ship Your <span class="accent">First Data Product</span></h1>
    <p class="sub">For analysts and data scientists who answer questions every day and have never shipped a product. Choose one question that one person keeps asking. Build the smallest thing that answers it every morning without you. Then give it to three people and find out whether they come back. You need a little SQL or Python, or a spreadsheet.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="8">8</b><span>sessions</span></div>
      <div class="stat"><b data-count="1">1</b><span>product you build</span></div>
      <div class="stat"><b data-count="3">3</b><span>real users</span></div>
      <div class="stat"><b data-count="30">30</b><span>mornings to survive</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The eight sessions 🚲</h2>
      <p class="plede">Each session adds one piece to your own product. The worked example answers one question for a bike-share crew: how many bikes does each station need today?</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>with real users and bad data</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Leave a few days between sessions. Some of the work is waiting for other people.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Eight stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The company is made up and the data is real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Bike trips</td><td>Real: Helsinki, May 2021, published by HSL under CC BY 4.0. We use a 50% sample from the five busiest stations</td></tr>
      <tr><td>Wrenfold, its crew and the faults in the files</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>Results of the thirty mornings exercise</td><td>Calculated in your browser from your choices, and matched by a separate check</td></tr>
      <tr><td>The starter product</td><td>Runs as printed. <a href="https://github.com/phoebefu6/learn-ship-first-data-product-with-phoebe/tree/main/starter">Get the starter files ↗</a></td></tr>
      <tr><td>Quotes and rules from other people</td><td>Read at the original source in December 2026, with the source named in each session</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All eight sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-ship-first-data-product-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-data-product-owner-with-phoebe/">Data Product Owner ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
