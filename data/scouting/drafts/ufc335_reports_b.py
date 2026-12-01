"""Second pass, Tuesday 2026-12-01: replacement bouts on UFC Saudi Arabia (Dec 5) and UFC 335 (Dec 12), plus news
folded into existing reports.

New reports: Anvarbek Daniyalbekov and Robert Bryczek (Dec 5, booked on under two weeks' notice), Christopher Ewert
(replaces Baisangur Susurkaev against Damian Pinas, at light heavyweight), Chris Gutierrez and Cody Haddon (added to
UFC 335 on short notice). Roque Conceição Moreira Jr. is now listed as "Roque Conceição Jr.", so his report is also
written under that name.

News added: Mario Pinto vs. Serghei Spivac pulled from Dec 5; Susurkaev out with a broken foot; Oliveira showed a cut
above his eyebrow two weeks out.
"""

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-01T21:00:00+00:00"
DATE = "2026-12-01"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "mania_ewert": src("MMA Mania", "All's forgiven! Fighter cut for weight miss (who also lost on Contender Series) swoops in to save UFC 335",
                       "https://www.mmamania.com/latest-news/489224/chris-ewert-cut-for-weight-miss-who-also-lost-on-contender-series-swoops-in-to-save-ufc-335",
                       "2026-11-30", "Alexander Behunin"),
    "mmaf_susurkaev": src("MMA Fighting", "Baisangur Susurkaev out of UFC 335 due to injury, Damian Pinas calls him a 'p*ssy'",
                          "https://www.mmafighting.com/ufc/523775/baisangur-susurkaev-out-of-ufc-335-due-to-injury-damian-pinas-calls-him-a-pssy",
                          "2026-11-28"),
    "knockout_daniyalbekov": src("MMA Knockout (via Yahoo)", "UFC Newcomer Booked to Fight on Less Than 2 Weeks' Notice at UFC Saudi Arabia",
                                 "https://sports.yahoo.com/mma/articles/ufc-newcomer-booked-fight-less-182300517.html", "2026-11-27"),
    "junkie_daniyalbekov": src("MMA Junkie (via Yahoo)", "Debuting Anvarbek Daniyalbekov plans to let fists talk at UFC Saudi Arabia",
                               "https://sports.yahoo.com/mma/articles/debuting-anvarbek-daniyalbekov-plans-let-221017368.html", "2026-11-30"),
    "junkie_pinto": src("MMA Junkie (via Yahoo)", "UFC Saudi Arabia loses Mario Pinto vs. Serghei Spivac",
                        "https://sports.yahoo.com/mma/articles/ufc-saudi-arabia-loses-mario-171025018.html", "2026-11-30"),
    "knockout_gutierrez": src("MMA Knockout (via Yahoo)", "UFC 335 Adds Short-Notice Fight Featuring 8-Year UFC Veteran",
                              "https://sports.yahoo.com/mma/articles/ufc-335-adds-short-notice-150918032.html", "2026-11-27"),
    "be_oliveira_cut": src("Bloody Elbow", "'Not again'... Fans concerned for Charles Oliveira as he seemingly reveals injury weeks out from UFC 335",
                           "https://bloodyelbow.com/2026/11/27/not-again-fans-concerned-for-charles-oliveira-as-he-seemingly-reveals-injury-weeks-out-from-ufc-335/",
                           "2026-11-27"),
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-01"),
}


def slug(name):
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


R = {}


def report(name, event, summary, how, patterns, concerns, keys, news, sources, depth):
    R[name] = {"name": name, "updated": UPDATED, "event": event, "summary": summary, "how_they_fight": how,
               "patterns": patterns, "concerns": concerns, "keys_to_beat": keys, "news": news,
               "sources": [SRC[k] for k in sources], "depth": depth}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


DEC5 = "UFC Fight Night: Adesanya vs. Magomedov"
U335 = "UFC 335: Oliveira vs. Lopes"

report("Anvarbek Daniyalbekov", DEC5,
       "A Russian middleweight (14-1, age 31) making his UFC debut on under two weeks' notice. His only loss was a R1 "
       "disqualification at UAE Warriors (November 2025); he has won three since, most recently a decision at Fight Nights "
       "in August.",
       {"Striking": "A puncher: twelve of his 14 wins are knockouts, six in R1 and four in R2.",
        "Grappling": "No submissions in our data.",
        "Defense": "Never stopped.",
        "Pace & cardio": "Two decision wins, both recent; most fights end early.",
        "Fight IQ": "Pressure striker."},
       ["R1-R2 knockouts"],
       ["UFC debut on short notice", "Thin opposition"],
       ["Wrestle him and drag him late"],
       [n("2026-11-27", "Booked for his UFC debut against Robert Bryczek on under two weeks' notice.", "knockout_daniyalbekov"),
        n("2026-11-30", "Says he will let his fists do the talking.", "junkie_daniyalbekov")],
       ["knockout_daniyalbekov", "junkie_daniyalbekov", "data"], "thin")

report("Robert Bryczek", DEC5,
       "A Polish middleweight from Veto Team (18-8, age 36), 1-3 in the UFC: he knocked out Brad Tavares (R3) in 2025 but "
       "lost decisions to Ihor Potieria, Cameron Rowston (May) and Rodolfo Vieira (September).",
       {"Striking": "Heavy hands: twelve knockouts, nine in R1, mostly before the UFC.",
        "Grappling": "One submission; struggles against grapplers (Vieira, Rowston).",
        "Defense": "Stopped twice in his career; six decision losses.",
        "Pace & cardio": "Slows over three rounds; all three UFC losses on the cards.",
        "Fight IQ": "Counter puncher."},
       ["R1 knockouts on the regional scene", "Late knockout of Tavares"],
       ["Two straight decision losses", "Age 36"],
       ["Out-work him over three rounds; take him down"],
       [n("2026-11-27", "Faces the debuting Anvarbek Daniyalbekov at UFC Saudi Arabia.", "knockout_daniyalbekov")],
       ["knockout_daniyalbekov", "data"], "moderate")

report("Christopher Ewert", U335,
       "A Chilean light heavyweight (9-2, age 33) from Team Predator, stepping in on 12 days' notice for Baisangur Susurkaev "
       "against Damian Pinas, at light heavyweight. The UFC released him in 2025 after he stayed about 10 pounds over the "
       "middleweight limit for a UFC 317 booking. He lost on the Contender Series (Panferov, decision) and by R1 knockout "
       "at LFA, then won the Mexico Fight League light heavyweight title with a R1 knockout in August.",
       {"Striking": "Seven knockouts, all in R1.",
        "Grappling": "No submissions in our data.",
        "Defense": "Knocked out in R1 by Andrew Stewart (March).",
        "Pace & cardio": "Two decision wins; most fights end early.",
        "Fight IQ": "Puncher."},
       ["R1 knockouts"],
       ["Weight-cut history (released before his UFC debut)", "Knocked out in R1 in March", "12 days' notice"],
       ["Land first: he has been stopped early"],
       [n("2026-11-30", "Replaces Susurkaev against Damian Pinas at light heavyweight on 12 days' notice.", "mania_ewert")],
       ["mania_ewert", "data"], "moderate")

report("Chris Gutierrez", U335,
       "An American bantamweight from Factory X (22-9, age 35), an eight-year UFC veteran, added to UFC 335 on short notice "
       "against Cody Haddon. He lost a decision to Farid Basharat in October 2025, after a split win over John Castaneda.",
       {"Striking": "Leg kicks and counters; nine knockouts spread across R1-R3 (Frankie Edgar, R1).",
        "Grappling": "One submission; good takedown defence.",
        "Defense": "Submitted once (R2); otherwise his losses are decisions.",
        "Pace & cardio": "Goes the distance: 12 decision wins, seven of them split.",
        "Fight IQ": "Technical, patient."},
       ["Decisions, many of them split", "Occasional knockout off kicks"],
       ["Age 35; out 14 months", "Short notice"],
       ["Pressure and volume over three rounds"],
       [n("2026-11-27", "Added to UFC 335 on short notice against Cody Haddon.", "knockout_gutierrez")],
       ["knockout_gutierrez", "data"], "moderate")

report("Cody Haddon", U335,
       "An Australian bantamweight from Luistro Combat Academy (9-1, age 28), 2-0 in the UFC after a Contender Series "
       "submission: a decision over Dan Argueta (2024) and a R2 TKO of Qileng Aori in May.",
       {"Striking": "Six knockouts across all three rounds.",
        "Grappling": "Two submissions (R1, R2).",
        "Defense": "One loss, a decision.",
        "Pace & cardio": "Finishes late as well as early (a R3 knockout).",
        "Fight IQ": "Well-rounded."},
       ["Finishes in any round"],
       ["First veteran opponent"],
       ["Out-point him with experience"],
       [n("2026-11-27", "Faces UFC veteran Chris Gutierrez at UFC 335.", "knockout_gutierrez")],
       ["knockout_gutierrez", "data"], "moderate")

# Same person as data/scouting/reports/roque-conceicao-moreira-jr.json, under the card's new spelling.
roque = json.loads((ROOT / "reports" / "roque-conceicao-moreira-jr.json").read_text())
roque["name"] = "Roque Conceição Jr."
roque["updated"] = UPDATED
R["Roque Conceição Jr."] = roque

# News folded into existing reports.
APPEND = {
    "damian-pinas": [n("2026-11-28", "Baisangur Susurkaev broke his foot in sparring and is out; Pinas stays on UFC 335.", "mmaf_susurkaev"),
                     n("2026-11-30", "Now faces Christopher Ewert at light heavyweight on 12 days' notice.", "mania_ewert")],
    "baisangur-susurkaev": [n("2026-11-28", "Out of UFC 335 with a broken foot from sparring.", "mmaf_susurkaev")],
    "mario-pinto": [n("2026-11-30", "His heavyweight bout with Serghei Spivac was pulled from UFC Saudi Arabia.", "junkie_pinto")],
    "serghei-spivac": [n("2026-11-30", "His heavyweight bout with Mario Pinto was pulled from UFC Saudi Arabia.", "junkie_pinto")],
    "charles-oliveira": [n("2026-11-27", "Posted photos with a bandaged cut above his eyebrow about two weeks before UFC 335.", "be_oliveira_cut")],
}

out = ROOT / "reports"
for name, doc in R.items():
    (out / f"{slug(name)}.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
for s, items in APPEND.items():
    f = out / f"{s}.json"
    raw = f.read_text()
    rep = json.loads(raw)
    have = {(x.get("date"), x.get("text")) for x in rep.get("news", [])}
    rep["news"] = rep.get("news", []) + [x for x in items if (x["date"], x["text"]) not in have]
    rep["updated"] = UPDATED
    f.write_text(json.dumps(rep, indent=1, ensure_ascii=raw.isascii()) + "\n")
print(len(R), "reports;", len(APPEND), "updated")
