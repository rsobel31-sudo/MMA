"""Scouting reports, Tuesday 2026-12-29: the heavyweight bout added to UFC Vegas 125 (2027-01-23), Curtis Blaydes vs.
Tyrell Fortune, plus this week's news for Daniel Rodriguez (UFC Dallas) and Robert Valentin (UFC Dallas, opponent out).

Both reports are written from our verified records (data/verified, Sherdog, UFCStats and Wikipedia cross-checked) with
the announcement coverage and UFC.com/Sherdog profiles for background.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-29T18:00:00+00:00"
EV = "UFC Fight Night: Brady vs. Bonfim"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-29"),
    "cageside_bf": src("Cageside Press", "Curtis Blaydes vs. Tyrell Fortune Announced for UFC Vegas 125",
                       "https://cagesidepress.com/2026/12/26/curtis-blaydes-tyrell-fortune-announced-ufc-vegas-125/", "2026-12-26"),
    "sherdog_bf": src("Sherdog", "Curtis Blaydes to face Tyrell Fortune at UFC Vegas 125 on Jan. 23",
                      "https://www.sherdog.com/news/news/Curtis-Blaydes-to-face-Tyrell-Fortune-at-UFC-Vegas-125-on-Jan-23-204119", "2026-12-27"),
    "be_bf": src("Bloody Elbow", "UFC fans unhappy as Curtis Blaydes' next fight is announced against unranked heavyweight",
                 "https://bloodyelbow.com/2026/12/27/ufc-fans-unhappy-as-curtis-blaydes-next-fight-is-announced-against-unranked-heavyweight/",
                 "2026-12-27"),
    "ufc_fortune": src("UFC.com", "Tyrell Fortune athlete profile", "https://www.ufc.com/athlete/tyrell-fortune", "2026-12-29"),
    "ufc_fortune_ad": src("UFC.com", "Tyrell Fortune always aiming for better at UFC Abu Dhabi",
                          "https://www.ufc.com/news/tyrell-fortune-always-aiming-better-ufc-abu-dhabi", "2026-07-22"),
    "sherdog_urbina": src("Sherdog", "Gilbert Urbina withdraws from Robert Valentin bout at UFC Dallas",
                          "https://www.sherdog.com/news/news/Gilbert-Urbina-withdraws-from-Robert-Valentin-bout-at-UFC-Dallas-204133",
                          "2026-12-28"),
    "me_drod": src("Middle Easy", "Daniel Rodriguez Sweeps Ruslan Naghiyev At RWS R81 - Highlights",
                   "https://middleeasy.com/results/daniel-rodriguez-ruslan-naghiyev-rws-r81-highlights/", "2026-12-28"),
}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


R = {
    "curtis-blaydes": {
        "name": "Curtis Blaydes", "updated": UPDATED, "event": EV,
        "summary": "A long-time top-10 heavyweight wrestler (20-6, 1 NC; 15-7 in the UFC, age 35) and the division's best "
                   "takedown artist of the last decade. 3-2 over his last five: knocked out by Pavlovich (R1) and Aspinall "
                   "(R1), outpointed by Josh Hokit in April, with a R2 TKO of Jailton Almeida and decisions over Rizvan "
                   "Kuniev and Waldo Cortes-Acosta in between.",
        "how_they_fight": {
            "Striking": "More active on the feet than his reputation (about 5.4 significant strikes a minute) behind a long "
                        "jab and right hand, but the striking mostly sets up the shot.",
            "Grappling": "Elite double-leg and chain wrestling (about 2.8 takedowns per 15 minutes) and heavy ground and "
                         "pound: eight of his 13 KO/TKO wins came in R2, most from top position.",
            "Defense": "The chin is the question: all five of his stoppage losses were KO/TKOs in R1 or R2 (Ngannou twice, "
                       "Lewis, Pavlovich, Aspinall), each to a heavy hitter catching him on the way in.",
            "Pace & cardio": "Keeps his output for three rounds; his last two wins went the full 15 minutes.",
            "Fight IQ": "Patient; has leaned on decisions lately rather than forcing the finish.",
        },
        "patterns": ["Finishes in R2 from top position", "Recent wins by decision", "Stopped early by big punchers"],
        "concerns": ["Five KO/TKO losses, all in R1-R2", "Age 35, three losses in his last five", "Takedown defense only 57%"],
        "keys_to_beat": ["Land a power shot as he changes levels in R1-R2", "Stay off the fence and make him chain shots"],
        "news": [n("2026-12-27", "Booked against former Bellator heavyweight Tyrell Fortune at UFC Vegas 125 (Jan. 23); fans "
                                 "criticized the pairing as a top-10 heavyweight facing an unranked opponent.", "be_bf")],
        "sources": [SRC["data"], SRC["cageside_bf"], SRC["sherdog_bf"], SRC["be_bf"]], "depth": "moderate",
    },
    "tyrell-fortune": {
        "name": "Tyrell Fortune", "updated": UPDATED, "event": EV,
        "summary": "A decorated wrestler (two-time NJCAA and NCAA Division II national champion) turned power puncher, "
                   "18-4 with 2 no-contests and 36 years old, a Bellator and PFL veteran. 1-1 in the UFC: a short-notice "
                   "decision over Marcin Tybura in March and a R3 TKO loss to Rizvan Kuniev in July.",
        "how_they_fight": {
            "Striking": "Low volume (about 3.0 significant strikes a minute) but heavy hands: 11 of his 18 wins by KO/TKO, "
                        "six of them in R1.",
            "Grappling": "Takes people down when he wants (about 1.6 per 15 minutes) but uses the wrestling mostly to keep "
                         "the fight standing (67% takedown defense).",
            "Defense": "Absorbs more than he lands (about 4.2 a minute, 56% striking defense); stopped by Kuniev late in R3.",
            "Pace & cardio": "Front-loaded: six of his eleven knockouts came in R1, and his one UFC loss was a R3 stoppage.",
            "Fight IQ": "Picks his moments rather than pressing; the low output leaves rounds close.",
        },
        "patterns": ["Early knockouts", "Uses wrestling defensively", "Low output"],
        "concerns": ["Age 36", "Absorbs more than he lands", "Stopped late by Kuniev"],
        "keys_to_beat": ["Outwork him and drag him into R3", "Chain takedowns to make him carry weight"],
        "news": [n("2026-12-26", "Faces Curtis Blaydes at UFC Vegas 125 (Jan. 23), his third UFC fight.", "cageside_bf")],
        "sources": [SRC["data"], SRC["cageside_bf"], SRC["ufc_fortune"], SRC["ufc_fortune_ad"]], "depth": "moderate",
    },
}
for slug, rep in R.items():
    (ROOT / "reports" / f"{slug}.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False) + "\n")

APPEND = {
    "daniel-rodriguez": n("2026-12-28", "Won a grappling match against Ruslan Naghiyev at RWS R81 (a sweep), two and a half "
                                        "weeks before UFC Dallas.", "me_drod"),
    "robert-valentin": n("2026-12-28", "Opponent Gilbert Urbina withdrew from their UFC Dallas middleweight bout after a "
                                       "training accident; the UFC is looking for a replacement.", "sherdog_urbina"),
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
