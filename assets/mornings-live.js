/* Thirty Mornings: choose checks, replay 30 mornings of real trip counts with constructed faults.
   FDP.evaluate(checks, level) is pure; materials/mornings_reference.py computes the same numbers in Python. */
(function (root) {
  "use strict";
  var D = root.FDP_DATA, A = D.trips, S = [0, 1, 2, 3, 4];
  var CHECKS = [
    ["arrived", "A file arrived", "There is a file for this morning, and it has rows"],
    ["dated", "It is yesterday's file", "The newest trip in the file is from yesterday"],
    ["repeats", "No trip appears twice", "Every row is different"],
    ["stations", "All five stations are there", "Each station has at least one trip"],
    ["evening", "The day is complete", "There are trips after 20:00"],
    ["total", "The total looks usual", "All trips together, against the three days before"],
    ["each", "Each station looks usual", "Every station, against its own three days before"],
    ["peak", "The busiest hour looks usual", "The busiest hour is between 15:00 and 18:59"]
  ];
  var NAMES = { late: "the file did not arrive", twice: "every row came twice", half: "the file stopped at 14:00", zeros: "three station ids lost a leading zero",
    part: "four of every ten trips were lost", old: "the day before was sent again", station: "one station was missing" };
  var LEVELS = [["loose", "60%"], ["normal", "40%"], ["tight", "25%"]];
  var sum = function (a) { return a.reduce(function (x, y) { return x + y; }, 0); };

  function delivered(m) {
    var y = m - 2, f = D.faults[m] || null, o = { date: y, rep: false };
    var g = S.map(function (s) { return A[s][y].slice(); });
    if (f === "late") g = null;
    if (f === "old") { g = S.map(function (s) { return A[s][y - 1].slice(); }); o.date = y - 1; }
    if (f === "twice") { g = g.map(function (r) { return r.map(function (v) { return 2 * v; }); }); o.rep = true; }
    if (f === "half") g = g.map(function (r) { return r.map(function (v, h) { return h < 14 ? v : 0; }); });
    if (f === "station") g[1] = g[1].map(function () { return 0; });
    if (f === "zeros") [0, 3, 4].forEach(function (s) { g[s] = g[s].map(function () { return 0; }); });
    if (f === "part") g = g.map(function (r) { return r.map(function (v) { return Math.floor(v * 6 / 10); }); });
    o.g = g; return o;
  }
  function answer(m, g) {
    var y = m - 2;
    return S.map(function (s) {
      var v = [y - 2, y - 1].filter(function (x) { return x >= 0; }).map(function (x) { return sum(A[s][x]); });
      if (g) v.push(sum(g[s]));
      return v.length ? sum(v) / v.length : 0;
    });
  }
  function fails(m, o, lv) {
    if (!o.g) return ["arrived", "dated"];
    var y = m - 2, bad = [], T = o.g.map(sum), lim = D.levels[lv];
    if (o.date !== y) bad.push("dated");
    if (o.rep) bad.push("repeats");
    if (Math.min.apply(null, T) === 0) bad.push("stations");
    if (!sum(o.g.map(function (r) { return sum(r.slice(20)); }))) bad.push("evening");
    var h = [y - 3, y - 2, y - 1].filter(function (x) { return x >= 0; });
    if (h.length) {
      var us = S.map(function (s) { return sum(h.map(function (x) { return sum(A[s][x]); })) / h.length; });
      if (Math.abs(sum(T) / sum(us) - 1) > lim) bad.push("total");
      if (S.some(function (s) { return Math.abs(T[s] / us[s] - 1) > lim; })) bad.push("each");
    }
    var hh = []; for (var k = 0; k < 24; k++) hh.push(sum(o.g.map(function (r) { return r[k]; })));
    var pk = hh.indexOf(Math.max.apply(null, hh));
    if (pk < 15 || pk > 18) bad.push("peak");
    return bad;
  }
  function evaluate(on, lv) {
    var c = { right: 0, silent: 0, warned: 0, "false": 0 }, rows = [];
    for (var m = 2; m <= 31; m++) {
      var o = delivered(m), got = answer(m, o.g), y = m - 2;
      var right = answer(m, S.map(function (s) { return A[s][y]; }));
      var wrong = S.some(function (s) { return Math.abs(got[s] - right[s]) > D.off * right[s]; });
      var fired = fails(m, o, lv).filter(function (k) { return on.indexOf(k) >= 0; });
      var st = fired.length ? (wrong ? "warned" : "false") : (wrong ? "silent" : "right");
      c[st]++; rows.push({ m: m, fault: D.faults[m] || null, state: st, fired: fired, got: got, right: right });
    }
    return { counts: c, rows: rows };
  }
  root.FDP = { evaluate: evaluate, checks: CHECKS.map(function (c) { return c[0]; }) };
  if (typeof document === "undefined") return;
  var mount = document.getElementById("fdp-bench"); if (!mount) return;

  var on = [], lv = "normal", pick = null;
  var PRE = [["No checks", []], ["Only: did it arrive?", ["arrived"]], ["Four exact checks", ["dated", "repeats", "stations", "evening"]], ["Everything on", FDP.checks.slice()]];
  var LOOK = { right: ["Right number", "OK"], silent: ["Wrong, and nobody was told", "!"], warned: ["Wrong, and a warning was shown", "W"], "false": ["Warning, but the number was close", "?"] };
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function btn(label, isOn, fn, attr) { var b = el("button", "fdp-chip" + (isOn ? " is-on" : ""), label); b.type = "button"; b.setAttribute("aria-pressed", isOn ? "true" : "false"); Object.keys(attr).forEach(function (k) { b.setAttribute(k, attr[k]); }); b.onclick = fn; return b; }
  function day(m) { return m + " May"; }
  function verdict(c, n) {
    if (!n) return ["is-bad", "No checks: " + c.silent + " mornings showed a wrong number and nobody was told. The page looked normal on every one of them."];
    var s = c.silent + (c.silent === 1 ? " morning was" : " mornings were") + " wrong without a warning, and " + c["false"] + (c["false"] === 1 ? " warning was" : " warnings were") + " not needed. ";
    if (c["false"] >= 8) return ["is-bad", s + "People who are warned this often stop reading warnings."];
    if (c.silent >= 4) return ["is-bad", s + "Too many wrong mornings still pass."];
    if ([[3, 0], [2, 1], [1, 5]].some(function (q) { return q[0] === c.silent && q[1] === c["false"]; })) return ["is-good", s + "No set of checks does better on both counts at once. To catch more, you must accept more warnings."];
    return ["is-ok", s + "Try removing one check at a time. Does anything get worse?"];
  }
  function draw(focus) {
    var r = evaluate(on, lv), c = r.counts; mount.textContent = ""; mount.className = "fdp-panel";
    mount.appendChild(el("p", "fdp-title", "Thirty mornings: which checks would you switch on?"));
    mount.appendChild(el("p", "fdp-intro", "Trip counts are real, from Helsinki in May 2021. The faults are constructed, with more of them than a normal month so that you can practise. A number is wrong when any station is more than 10% away from the number the full file would give."));
    var p = el("div", "fdp-row"); p.appendChild(el("span", "fdp-rlabel", "Start from"));
    PRE.forEach(function (x, i) { p.appendChild(btn(x[0], x[1].length === on.length && x[1].every(function (k) { return on.indexOf(k) >= 0; }), function () { on = x[1].slice(); pick = null; draw("pre" + i); }, { "data-k": "pre" + i })); });
    mount.appendChild(p);
    var v = verdict(c, on.length), ve = el("div", "fdp-verdict " + v[0], v[1]); ve.setAttribute("role", "status"); mount.appendChild(ve);
    var ms = el("div", "fdp-metrics");
    ["right", "silent", "warned", "false"].forEach(function (k) { var b = el("div", "fdp-metric fdp-" + k); b.appendChild(el("span", "fdp-mlabel", LOOK[k][0])); b.appendChild(el("span", "fdp-mvalue", c[k] + " of 30")); ms.appendChild(b); });
    mount.appendChild(ms);
    var cal = el("div", "fdp-cal");
    r.rows.forEach(function (x) { var b = el("button", "fdp-day fdp-" + x.state); b.type = "button"; b.setAttribute("data-k", "d" + x.m); b.setAttribute("aria-label", day(x.m) + ": " + LOOK[x.state][0]); b.setAttribute("aria-pressed", pick === x.m ? "true" : "false"); b.appendChild(el("b", null, x.m)); b.appendChild(el("span", null, LOOK[x.state][1])); b.onclick = function () { pick = x.m; draw("d" + x.m); }; cal.appendChild(b); });
    mount.appendChild(cal);
    mount.appendChild(el("p", "fdp-hint", "OK right · ! wrong and silent · W wrong with a warning · ? warning not needed. Click a morning to see what happened."));
    if (pick) {
      var x = r.rows[pick - 2], d = el("div", "fdp-answer");
      d.appendChild(el("span", "fdp-alabel", day(x.m)));
      d.appendChild(el("div", null, (x.fault ? "Constructed fault: " + NAMES[x.fault] + ". " : "No fault in the file. ") + "Station " + D.stations[0] + " would show " + x.got[0].toFixed(0) + " bikes; the full file gives " + x.right[0].toFixed(0) + ". " + (x.fired.length ? "Failed: " + x.fired.map(function (k) { return CHECKS.filter(function (c) { return c[0] === k; })[0][1].toLowerCase(); }).join("; ") + "." : "None of your checks failed.")));
      mount.appendChild(d);
    }
    var bl = el("div", "fdp-block"); bl.appendChild(el("div", "fdp-bh", "Your checks"));
    CHECKS.forEach(function (k) {
      var row = el("div", "fdp-need"), h = el("div", "fdp-nh"); h.appendChild(el("b", null, k[1])); h.appendChild(el("span", null, k[2])); row.appendChild(h);
      var isOn = on.indexOf(k[0]) >= 0, o = el("div", "fdp-opts"), b = btn(isOn ? "On" : "Off", isOn, function () { on = isOn ? on.filter(function (z) { return z !== k[0]; }) : on.concat(k[0]); draw(k[0]); }, { "data-k": k[0], "aria-label": k[1] });
      o.appendChild(b); row.appendChild(o); bl.appendChild(row);
    });
    var l = el("div", "fdp-row"); l.appendChild(el("span", "fdp-rlabel", "\"Usual\" allows a change of"));
    LEVELS.forEach(function (x) { l.appendChild(btn(x[1], lv === x[0], function () { lv = x[0]; draw("lv" + x[0]); }, { "data-k": "lv" + x[0] })); });
    bl.appendChild(l); mount.appendChild(bl);
    mount.appendChild(el("p", "fdp-attr", "Data: " + D.source + ", " + D.licence + ". A 50% sample of trips from the five busiest stations. Each morning uses the average of the last three days."));
    if (focus) { var f = mount.querySelector('[data-k="' + focus + '"]'); if (f) f.focus({ preventScroll: true }); }
  }
  draw();
})(typeof window === "undefined" ? globalThis : window);
