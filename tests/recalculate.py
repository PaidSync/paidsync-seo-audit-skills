#!/usr/bin/env python3
"""Works out every number in expected-answers.md again from the sample files. Reads files only."""
import csv, json, math, pathlib, re, sys
S = pathlib.Path(__file__).resolve().parent.parent / "samples"; bad = 0
def check(what, got, want):
    global bad; ok = got == want; bad += not ok; print("ok  " if ok else "FAIL", what, got, "" if ok else f"(written down: {want})")
def rows(path, skip=0):
    text = (S / path).read_text(encoding="utf-8").split("\n", skip)[-1]; return list(csv.DictReader(text.splitlines()))
num = lambda r, k: float(r[k] or 0)

# website-seo-audit
src = {p.stem: p.read_text(encoding="utf-8") for p in (S / "website-seo-audit/case").glob("*.html")}
check("pages with noindex", [k for k, t in src.items() if "noindex" in t], ["pent-sheds"])
check("titles", {k: re.search("<title>(.*?)</title>", t)[1] for k, t in sorted(src.items())}, {"home": "Home", "log-stores": "Larchfold", "pent-sheds": "Pent Garden Sheds in Scottish Larch, Built for You | Larchfold"})
check("price in the product data against the page", (json.loads(re.search(r'ld\+json">(.*?)</script>', src["pent-sheds"])[1])["offers"]["price"], "£1,240" in src["pent-sheds"]), ("1190", True))
check("pages with the same description", sorted(k for k, t in src.items() if "Welcome to our website." in t), ["home", "log-stores"])
check("menu entries that are no links", sorted(k for k, t in src.items() if "<span onclick" in t), ["home", "pent-sheds"])
quiet = (S / "website-seo-audit/quiet/larch-planters.html").read_text(encoding="utf-8")
check("length of the good title and description", (len(re.search("<title>(.*?)</title>", quiet)[1]), len(re.search('description" content="(.*?)"', quiet)[1])), (57, 161))

# keyword-research
kw = rows("keyword-research/case/keyword-planner.csv", 2); vol = {r["Keyword"]: int(r["Avg. monthly searches"]) for r in kw}
check("keywords in the file", len(kw), 17)
check("spellings with one figure", [(a, b) for a, b in (("garden sheds", "garden shed"), ("pent sheds", "pent shed"), ("log stores", "log store")) if vol[a] == vol[b]], [("garden sheds", "garden shed"), ("pent sheds", "pent shed"), ("log stores", "log store")])
check("garden sheds counted once", vol["garden sheds"], 60500)
check("building the shed, three searches", [vol[k] for k in ("sheds with installation", "shed installation service", "shed built on site")], [480, 320, 210])
check("not sold, or wanted for doing it alone", [vol[k] for k in ("plastic sheds", "metal shed", "shed plans", "how to build a shed")], [33100, 27100, 4400, 5400])
check("no click price given", [r["Keyword"] for r in kw if not r["Top of page bid (low range)"]], ["shed plans", "how to build a shed", "do i need planning permission for a shed"])

# near-page-one
own = lambda q: "larchfold" in q or "larch fold" in q
np1 = [r for r in rows("near-page-one/case/searches-and-pages.csv") if num(r, "Impressions") > 0 and num(r, "Position") > 0 and not own(r["Top queries"])]
top = [r for r in np1 if round(num(r, "Position")) <= 3]; clicks = sum(num(r, "Clicks") for r in top); rate = clicks / sum(num(r, "Impressions") for r in top)
check("clicks and own rate at places 1 to 3", (int(clicks), round(100 * rate, 2)), (195, 13.54))
band = [r for r in np1 if 4 <= num(r, "Position") <= 20 and num(r, "Impressions") >= 100 and "metal" not in r["Top queries"]]
win = sorted(((round(num(r, "Impressions") * rate - num(r, "Clicks")), r["Top queries"], r["Page"].rsplit("/", 1)[1]) for r in band), reverse=True)
check("clicks to win", win, [(355, "pent shed with window", "pent-sheds"), (217, "shed installation", "about"), (213, "wooden log store", "log-stores"), (183, "log store", "log-stores"), (164, "log store", "log-store-ideas"), (154, "shed planning permission scotland", "planning"), (47, "sheds built on site scotland", "pent-sheds")])
q = [r for r in rows("near-page-one/quiet/searches-and-pages.csv") if 4 <= num(r, "Position") <= 20 and num(r, "Impressions") >= 100]
check("nothing between 4 and 20 in the quiet sample", len(q), 0)

# pages-against-each-other
def overlaps(folder):
    search = {r["Top queries"]: num(r, "Impressions") for r in rows(f"pages-against-each-other/{folder}/searches.csv")}; out = {}
    for s in search:
        p = sorted((num(r, "Impressions") for r in rows(f"pages-against-each-other/{folder}/searches-and-pages.csv") if r["Top queries"] == s), reverse=True)
        out[s] = "too small" if p[1] < 50 or p[1] < p[0] / 10 else round((sum(p) - search[s]) / p[1], 2)
    return out
check("overlap", overlaps("case"), {"larchfold": 1.0, "log store": 0.02, "pent shed with window": 1.0, "shed planning permission scotland": "too small", "black friday sheds": 0.06, "summer house": 0.0})
check("overlap, quiet", overlaps("quiet"), {"pottery kiln hire": 1.0, "kiln hire for schools": "too small"})

# page-brief
check("jobs with a bad base, in 100", round(31 / 214 * 100), 14)

# seo-or-ads
ads = {}
for r in rows("seo-or-ads/case/google-ads-search-terms.csv"):
    a = ads.setdefault(r["Search term"], [0, 0, 0]); a[0] += num(r, "Clicks"); a[1] += num(r, "Cost"); a[2] += num(r, "Conversions")
check("larch log store over both campaigns", ads["larch log store"], [82, 99, 9])
check("share that must come back", round(100 * (1 - 99 / (9 * 60)), 1), 81.7)
check("orders a pause may lose", round(99 / 60, 2), 1.65)
check("orders that must stay", (math.ceil(9 - 99 / 60), math.ceil(9 - 210 / 60)), (8, 6))
check("the example in the skill", (math.ceil(100 * (1 - 210 / (9 * 60))), 210 / 60), (62, 3.5))
gsc = {r["Top queries"]: (num(r, "Position"), num(r, "Impressions"), num(r, "Clicks") / num(r, "Impressions")) for r in rows("seo-or-ads/case/search-console.csv")}
check("free result really first", [s for s, (p, i, c) in gsc.items() if p <= 1.5 and i >= 100 and c >= .2], ["larchfold", "larch log store"])
check("first place without clicks", [s for s, (p, i, c) in gsc.items() if p <= 1.5 and c < .2], ["shed planning permission scotland"])
check("cost of one result", {s: round(a[1] / a[2], 2) for s, a in ads.items() if a[2]}, {"larchfold": 2.21, "larch log store": 11.0, "pent shed with window": 23.14, "shed installation": 24.0})
check("ad money in all", sum(a[1] for a in ads.values()), 526)

# ai-answers-check
def may_read(robot, path, text):
    groups, names, fresh = {}, [], False
    for line in text.splitlines():
        k, _, v = line.split("#")[0].partition(":"); k, v = k.strip().lower(), v.strip()
        if k == "user-agent": names = [v.lower()] if fresh or not names else names + [v.lower()]; fresh = False; groups.setdefault(v.lower(), [])
        elif k in ("allow", "disallow"):
            fresh = True
            for n in names: groups[n] += [(len(v), k == "allow")] if v and path.startswith(v) else []
    hit = groups.get(robot.lower(), groups.get("*", [])); return max(hit)[1] if hit else True
ROBOTS = ("OAI-SearchBot", "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot", "Googlebot", "Google-Extended")
def doors(folder, path): t = (S / f"ai-answers-check/{folder}/robots.txt").read_text(encoding="utf-8"); return [r for r in ROBOTS if may_read(r, path, t)]
check("robots let in, case", doors("case", "/guides/how-long-does-a-larch-shed-last"), ["OAI-SearchBot"])
check("robots let in, quiet", doors("quiet", "/guides/how-hot-does-a-raku-kiln-get"), list(ROBOTS))
sys.exit(1 if bad else 0)
