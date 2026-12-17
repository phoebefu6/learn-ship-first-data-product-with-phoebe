const fs = require("fs"), p = __dirname + "/../assets/"; globalThis.window = undefined;
(0, eval)(fs.readFileSync(p + "mornings-data.js", "utf8").replace("window.FDP_DATA", "globalThis.FDP_DATA")); (0, eval)(fs.readFileSync(p + "mornings-live.js", "utf8"));
const o = {}; for (const lv of ["loose", "normal", "tight"]) for (let b = 0; b < 256; b++) { const on = FDP.checks.filter((_, i) => b >> i & 1); const r = FDP.evaluate(on, lv); o[lv + b] = [r.counts.right, r.counts.silent, r.counts.warned, r.counts.false, r.rows.map(x => x.state[0]).join("")]; }
console.log(JSON.stringify(o));
