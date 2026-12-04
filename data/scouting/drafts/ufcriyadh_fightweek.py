"""Fight-week updates, Friday 2026-12-04, UFC Fight Night: Adesanya vs. Kopylov (Riyadh, 2026-12-05).

Shara Magomedov withdrew on Wednesday of fight week (health reasons, per Vestnik MMA via MMA Knockout); Roman Kopylov
replaced him on about three days' notice. Everyone made weight (Sherdog's results; Bruno Silva weighed in late at 125.5
and his bout stands). Kopylov's report is brought up to date with his last two fights from our verified records.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-04T18:00:00+00:00"
EVENT = "UFC Fight Night: Adesanya vs. Kopylov"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "weighin": src("Sherdog (via Yahoo)", "UFC Saudi Arabia weigh-in results: Israel Adesanya sets return",
                   "https://sports.yahoo.com/mma/articles/ufc-saudi-arabia-weigh-results-123703337.html", "2026-12-04",
                   "Tyler Treese"),
    "change": src("MMA Knockout (via Yahoo)", "UFC Saudi Arabia Reportedly Hit With Main Event Change Just Days Before Fight Card",
                  "https://sports.yahoo.com/mma/articles/ufc-saudi-arabia-reportedly-hit-181126566.html", "2026-12-02",
                  "Drew Beaupre"),
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-04"),
}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


out = ROOT / "reports"


def load(slug):
    f = out / f"{slug}.json"
    raw = f.read_text()
    return f, raw, json.loads(raw)


def save(f, raw, rep):
    rep["updated"] = UPDATED
    f.write_text(json.dumps(rep, indent=1, ensure_ascii=raw.isascii()) + "\n")


def add_news(rep, items):
    have = {(x.get("date"), x.get("text")) for x in rep.get("news", [])}
    rep["news"] = rep.get("news", []) + [x for x in items if (x["date"], x["text"]) not in have]


f, raw, k = load("roman-kopylov")
k["event"] = EVENT
k["summary"] = ("A Russian southpaw pressure striker (age 35) on a two-fight win streak: a decision over Marco Tulio (May) and "
                "a R1 knockout of Ateba Gautier at UFC 332 (October). Beaten on points by the better middleweights (Paulo "
                "Costa, Gregory Rodrigues). Replaces Shara Magomedov against Israel Adesanya on about three days' notice, "
                "in his first five-round fight.")
k["how_they_fight"]["Pace & cardio"] = ("Steady for three rounds; has never fought five. Short notice makes rounds 4-5 the "
                                        "question.")
k["concerns"] = ["About three days' notice for a five-round main event", "Plateaued against top-15 opposition",
                 "Submitted by Anthony Hernandez (R2)"]
k["keys_to_beat"] = ["Make it long: drag him into rounds 4-5", "Keep him on the outside"]
add_news(k, [n("2026-12-02", "Replaces Shara Magomedov against Israel Adesanya on about three days' notice.", "change"),
             n("2026-12-04", "Made weight for the main event (186).", "weighin")])
k["sources"] = k.get("sources", []) + [SRC["change"], SRC["weighin"], SRC["data"]]
save(f, raw, k)

f, raw, a = load("israel-adesanya")
a["event"] = EVENT
add_news(a, [n("2026-12-02", "Opponent changed in fight week: Shara Magomedov withdrew and Roman Kopylov steps in.", "change"),
             n("2026-12-04", "Made weight (185). Stopped in each of his last three losses (Du Plessis R4, Imavov R2, Pyfer R2).",
               "weighin")])
save(f, raw, a)

f, raw, m = load("sharabutdin-magomedov")
add_news(m, [n("2026-12-02", "Withdrew from the Adesanya fight in fight week for health reasons (per Vestnik MMA).", "change")])
save(f, raw, m)

f, raw, b = load("bruno-gustavo-da-silva")
add_news(b, [n("2026-12-04", "Missing from the UFC's official weigh-in list at first, but weighed 125.5 and the bout with Jafel Filho stands.",
               "weighin")])
save(f, raw, b)
print("4 reports updated")
