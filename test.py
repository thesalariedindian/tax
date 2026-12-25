"""Checks the page's own sums against a second version, written separately in Python, and against worked examples.
Run: python3 test.py   (needs node)"""
import json, pathlib, random, re, subprocess
H = pathlib.Path(__file__).with_name("index.html").read_text()
js = re.search(r"<script>(.*?)const \$ = id", H, re.S).group(1)
def slabs(x, edges, rates): return sum(max(0, min(x, b) - a) * r for a, b, r in zip([0] + edges, edges + [10**12], rates))
def new(s):
    x = max(0, s - 75000); t = slabs(x, [400000, 800000, 1200000, 1600000, 2000000, 2400000], [0, .05, .1, .15, .2, .25, .3])
    return (0 if x <= 1200000 else min(t, x - 1200000)) * 1.04
def old(s, c):
    x = max(0, s - 50000 - c); return 0 if x <= 500000 else slabs(x, [250000, 500000, 1000000], [0, .05, .2, .3]) * 1.04
def hra(s, rent, city): b = s / 2; return max(0, min(b / 2, rent - b / 10, b * city / 100)) if rent else 0
ticked = re.search(r'name="city"[^>]*\schecked', H); print("city question starts empty:", not ticked)   # a ticked default gave Gurugram renters the wrong answer
random.seed(7); cases = [dict(salary=2000000, rent=r * 12, city=50, c80=150000, health=25000, loan=l, other=0) for r, l in ((35000, 0), (35000, 200000), (40000, 200000))]
cases += [dict(salary=x, rent=0, city=50, c80=0, health=0, loan=0, other=0) for x in (1275000, 1275010, 1300000, 1346000, 1500000, 2000000, 3000000, 5000000)]
cases += [dict(salary=random.randrange(100000, 5000001, 500), rent=random.choice([0, random.randrange(0, 90000) * 12]), city=random.choice([0, 40, 50]), c80=random.randrange(0, 250000), health=random.randrange(0, 120000), loan=random.randrange(0, 400000), other=random.randrange(0, 100000)) for _ in range(20000)]
out = json.loads(subprocess.run(["node", "-e", js + ";console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(work)))"], input=json.dumps(cases), capture_output=True, text=True, check=True).stdout)
bad = 0
for c, o in zip(cases, out):
    cl = hra(c["salary"], c["rent"], c["city"]) + min(c["c80"], 150000) + min(c["health"], 75000) + min(c["loan"], 200000) + c["other"]
    ok = abs(o["now"] - new(c["salary"])) <= 1 and abs(o["old"] - old(c["salary"], cl)) <= 1
    if o["need"] is not None: ok = ok and old(c["salary"], o["need"] + 5) <= new(c["salary"]) + 1 and old(c["salary"], o["need"] - 5) >= new(c["salary"]) - 2
    bad += not ok
print("random and edge cases:", len(cases), "wrong:", bad)
a, b, d = out[:3]; got = (a["now"], a["old"], b["old"], d["old"]); print("worked examples:", got, "OK" if got == (192400, 258960, 196560, 177840) else "MISMATCH")
print("claims needed at 15, 20, 30 lakh:", [round(o["need"]) for o in (out[7], out[8], out[9])], "(expected: 5.44, 7.08, 8 lakh)"); raise SystemExit(bool(ticked) or bad > 0 or got != (192400, 258960, 196560, 177840))
