"""Scouting reports, Tuesday 2026-12-22: the bout added to UFC Dallas (2027-01-16), Jackson McVey vs. Douglas da Lapa,
plus this week's UFC Dallas news for John Garza, Chidi Njokuani and MarQuel Mederos.

McVey is written from our verified records. Da Lapa is not in our dataset yet: his report leans on his Sherdog and ESPN
profiles and the Contender Series coverage (a history only; Contender Series data never goes into the model).
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-22T20:00:00+00:00"
EV = "UFC Fight Night: Rodríguez vs. Garcia"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-22"),
    "sherdog_dalapa": src("Sherdog", "Douglas 'Robozinho' da Lapa fighter page", "https://www.sherdog.com/fighter/Douglas-da-Lapa-374446",
                          "2026-12-22"),
    "espn_dalapa": src("ESPN", "Douglas da Lapa MMA profile", "https://www.espn.com/mma/fighter/_/id/5401598/douglas-da-lapa", "2026-12-22"),
    "yahoo_dalapa": src("MMA Junkie (via Yahoo)", "Dana White mistakes Douglas Lapa for 34-year-old at DWCS contract reveal",
                        "https://sports.yahoo.com/articles/dana-white-mistakes-douglas-lapa-055419942.html", "2026-10-14"),
    "yahoo_garza": src("MMA Junkie (via Yahoo)", "John Garza draws confidence from UFC debut loss to Farid Basharat: 'I'm capable'",
                       "https://sports.yahoo.com/mma/articles/john-garza-draws-confidence-ufc-000033668.html", "2026-12-20"),
    "yahoo_chidi": src("MMA Junkie (via Yahoo)", "Chidi Njokuani and the 19-year journey to UFC Dallas, through blown hamstrings, janitor gigs",
                       "https://sports.yahoo.com/mma/articles/chidi-njokuani-19-journey-ufc-160125191.html", "2026-12-19"),
    "yahoo_mederos": src("MMA Junkie (via Yahoo)", "MarQuel Mederos deems all wins imperative – but UFC Dallas a little extra",
                         "https://sports.yahoo.com/mma/articles/marquel-mederos-deems-wins-imperative-135027662.html", "2026-12-16"),
}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


R = {
    "jackson-mcvey": {
        "name": "Jackson McVey", "updated": UPDATED, "event": EV,
        "summary": "An MMA Lab middleweight (8-2, age 27), 2-2 in the UFC: submitted by Brunno Ferreira (R1) and Zachary "
                   "Reese (R2) in his first two, then a R1 submission of Sedriques Dumas and a R1 knockout of Wesley Schultz in "
                   "August. Every one of his ten fights has ended inside two rounds.",
        "how_they_fight": {
            "Striking": "Aggressive and busy (about 5.7 significant strikes a minute) with real power: about 1.1 knockdowns "
                        "per 15 minutes, four R1 knockouts.",
            "Grappling": "Four R1 submission wins; hunts chokes in scrambles.",
            "Defense": "Very hittable (43% striking defense, 4.1 absorbed a minute) and stops only about a third of takedowns; "
                       "both losses were submissions.",
            "Pace & cardio": "Never past R2 in his career.",
            "Fight IQ": "All-action; looks for the finish from the opening exchange.",
        },
        "patterns": ["Every fight ends in R1 or R2", "R1 knockouts and submissions"],
        "concerns": ["Submitted in both losses", "Poor takedown defense", "Untested in a long fight"],
        "keys_to_beat": ["Take him down and hunt the neck", "Survive the opening rush and drag him into R3"],
        "news": [n("2026-12-22", "Faces debuting Contender Series winner Douglas da Lapa at UFC Dallas.", "sherdog_dalapa")],
        "sources": [SRC["data"], SRC["sherdog_dalapa"]], "depth": "moderate",
    },
    "douglas-da-lapa": {
        "name": "Douglas da Lapa", "updated": UPDATED, "event": EV,
        "summary": "An unbeaten Brazilian middleweight ('Robozinho', 7-0) who won his UFC contract on the Contender Series in "
                   "October by dropping Davi Cabral with a two-punch combination and finishing him with ground strikes at "
                   "0:19 of R3. UFC debut. Our dataset doesn't hold his record yet; this report leans on his profiles.",
        "how_they_fight": {
            "Striking": "Power puncher: six of his seven wins are knockouts.",
            "Grappling": "No submission wins; finishes with ground strikes after knockdowns.",
            "Defense": "Never beaten.",
            "Pace & cardio": "Has gone into R3 and still finished.",
            "Fight IQ": "Patient enough to build to a finish.",
        },
        "patterns": ["Knockouts, including late", "Follows knockdowns with ground strikes"],
        "concerns": ["UFC debut", "Untested against a submission threat"],
        "keys_to_beat": ["Take him down", "Hurt him early"],
        "news": [n("2026-10-14", "Won his UFC contract on the Contender Series (TKO of Davi Cabral in R3).", "yahoo_dalapa"),
                 n("2026-12-22", "Makes his UFC debut against Jackson McVey at UFC Dallas.", "sherdog_dalapa")],
        "sources": [SRC["sherdog_dalapa"], SRC["espn_dalapa"], SRC["yahoo_dalapa"]], "depth": "thin",
    },
}
for slug, rep in R.items():
    (ROOT / "reports" / f"{slug}.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False) + "\n")

APPEND = {
    "john-garza": n("2026-12-20", "Says his debut loss to Farid Basharat showed him he is 'capable' at UFC level.", "yahoo_garza"),
    "chidi-njokuani": n("2026-12-19", "Profiled on his 19-year road to UFC Dallas, through two blown hamstrings and janitor jobs.",
                        "yahoo_chidi"),
    "marquel-mederos": n("2026-12-16", "Says every win is imperative but UFC Dallas means a little extra.", "yahoo_mederos"),
}
for slug, item in APPEND.items():
    f = ROOT / "reports" / f"{slug}.json"
    raw = f.read_text()
    rep = json.loads(raw)
    if (item["date"], item["text"]) not in {(x.get("date"), x.get("text")) for x in rep.get("news", [])}:
        rep["news"] = rep.get("news", []) + [item]
    rep["updated"] = UPDATED
    f.write_text(json.dumps(rep, indent=1, ensure_ascii=raw.isascii()) + "\n")
print(len(R), "reports;", len(APPEND), "updated")
