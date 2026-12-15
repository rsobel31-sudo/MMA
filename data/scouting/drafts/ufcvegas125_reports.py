"""Scouting reports, Tuesday 2026-12-15: UFC Vegas 125 (UFC Fight Night: Bonfim vs. Brady, Meta APEX, 2027-01-23).

Twenty-one fighters on the card had no report. Written from our verified records (data/verified/fights.csv: Sherdog,
UFCStats and Wikipedia cross-checked; per-minute rates from the export, quoted only for fighters with UFC minutes), the
bookings in data/scouting/news.jsonl and a few profile lookups for the two fighters our data doesn't hold yet (Tre'ston
Vines, Christopher Alvidrez's Contender Series win). The card was booked in November and the outlets have not run
previews; the reports are refreshed in fight week. Existing reports for Bonfim, Brady, Bekoev, Klein and Franco get the
news since they were written.

Contender Series results appear here only as a fighter's history; nothing from the Contender Series goes into the model.
"""

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-15T20:00:00+00:00"
EV = "UFC Fight Night: Bonfim vs. Brady"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-15"),
    "sherdog_12": src("Sherdog", "UFC Vegas 125 lineup grows to 12 bouts with Smilla Sundell's debut",
                      "https://sherdog.com/news/articles/UFC-Vegas-125-lineup-grows-to-12-bouts-with-Smilla-Sundells-debut-203782",
                      "2026-11-29", "Sourav Chakraborty"),
    "sherdog_rebook": src("Sherdog", "Sean Brady vs. Gabriel Bonfim rebooked to headline UFC Vegas 125",
                          "https://www.sherdog.com/news/news/Sean-Brady-vs-Gabriel-Bonfim-rebooked-to-headline-UFC-Vegas-125-203655",
                          "2026-11-16", "Sourav Chakraborty"),
    "mmaf_brady_out": src("MMA Fighting", "Sean Brady reveals injury that forced him out of UFC Vegas 124 main event",
                          "https://www.mmafighting.com/ufc/518528/sean-brady-reveals-injury-that-forced-him-out-of-ufc-vegas-124-main-event",
                          "2026-10-30"),
    "be_brady": src("Bloody Elbow", "Sean Brady explains why he withdrew from Gabriel Bonfim main event on short notice: 'I couldn't walk'",
                    "https://bloodyelbow.com/2026/10/29/sean-brady-explains-why-he-withdrew-from-gabriel-bonfim-main-event-i-couldnt-walk/",
                    "2026-10-29"),
    "lowkick_staph": src("LowKick MMA", "Alexander Volkanovski Reacts To Sean Brady Detailing Injury Behind UFC Vegas 124 Withdrawal",
                         "https://www.lowkickmma.com/sean-brady-staph-infection-reactions/", "2026-10-31"),
    "yahoo_bonfim": src("MMA Junkie (via Yahoo)", "Gabriel Bonfim reacts to UFC Vegas 124 main event cancellation",
                        "https://sports.yahoo.com/articles/gabriel-bonfim-reacts-ufc-vegas-020054349.html", "2026-10-30"),
    "bjpenn_din": src("BJPenn.com", "Sean Brady confirms Din Thomas will be in his corner despite controversial 'retirement'",
                      "https://www.bjpenn.com/mma-news/sean-brady/sean-brady-confirms-din-thomas-corner-controversial-retirement/",
                      "2026-12-02"),
    "yahoo_magny": src("MMA Junkie (via Yahoo)", "Neil Magny books UFC fight No. 39 vs. Daniil Donchenko",
                       "https://sports.yahoo.com/articles/neil-magny-books-ufc-fight-050103401.html", "2026-11-24"),
    "yahoo_ko_magny": src("MMA Junkie (via Yahoo)", "Seokhyeon Ko calls out UFC welterweight gatekeeper Neil Magny after grinding win",
                          "https://sports.yahoo.com/articles/seokhyeon-ko-calls-ufc-welterweight-221024199.html", "2026-11-10"),
    "yahoo_delvalle": src("MMA Junkie (via Yahoo)", "UFC books Yadier del Valle vs. Ezra Elliott",
                          "https://sports.yahoo.com/articles/ufc-books-yadier-del-valle-031524738.html", "2026-11-14"),
    "yahoo_sabatini": src("MMA Junkie (via Yahoo)", "UFC books Vinicius Oliveira vs. Pat Sabatini",
                          "https://sports.yahoo.com/articles/ufc-books-vinicius-oliveira-vs-013044941.html", "2026-11-06"),
    "sbn_undercard": src("SB Nation (via Yahoo)", "Gabriel Bonfim vs. Sean Brady fight night event adds slew of undercard fights",
                         "https://sports.yahoo.com/mma/articles/gabriel-bonfim-vs-sean-brady-000000103.html", "2026-11-25"),
    "sherdog_sundell": src("Sherdog", "Smilla Sundell beats Alex Pereira's sister, wins UFC deal despite doubts",
                           "https://www.sherdog.com/news/news/Smilla-Sundell-beats-Alex-Pereiras-sister-wins-UFC-deal-despite-doubts-203211",
                           "2026-10-14"),
    "lowkick_sundell": src("LowKick MMA", "Smilla Sundell Dominates Aline Pereira to Earn UFC Contract in DWCS Season 10 Finale",
                           "https://www.lowkickmma.com/smilla-sundell-dominates-aline-pereira-to-earn-ufc-contract-in-dwcs-season-10-finale/",
                           "2026-10-14"),
    "si_vines": src("SI (FanNation MMA)", "UFC newcomer called in during fight week to face feared knockout artist at UFC 320",
                    "https://www.si.com/fannation/mma/news/newcomer-fight-knockout-artist-ateba-gautier-ufc-320", "2025-10-01"),
    "ufc_vines": src("UFC.com", "Tre'ston Vines athlete profile", "https://www.ufc.com/athlete/treston-vines", "2026-12-15"),
    "ufc_alvidrez": src("UFC.com", "Christopher Alvidrez athlete profile", "https://www.ufc.com/athlete/christopher-alvidrez", "2026-12-15"),
    "abq_miller": src("Albuquerque Journal", "Albuquerque's Ty Miller targets statement win in UFC debut at UFC 324",
                      "https://www.abqjournal.com/sports/for-abq-fighter-miller-the-goal-remains-the-same/2965738", "2026-01-20"),
    "cageside_klein": src("Cageside Press", "UFC Vegas 123: DWCS Alum Joseph Kropschot Subs Nick Klein in Debut",
                          "https://cagesidepress.com/2026/10/31/ufc-vegas-123-dwcs-alum-joseph-kropschot-subs-nick-klein-in-debut/",
                          "2026-10-31"),
    "cageside_franco": src("Cageside Press", "Felipe Franco's Takedown Backfires as Brendson Ribeiro Scores Guillotine Victory",
                           "https://cagesidepress.com/2026/10/10/felipe-francos-takedown-backfires-as-brendson-ribeiro-scores-guillotine-victory/",
                           "2026-10-10"),
}


def slug(name):
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


R = {}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


def report(name, summary, s, g, d, p, iq, patterns, concerns, keys, news, sources, depth):
    R[name] = {"name": name, "updated": UPDATED, "event": EV, "summary": summary,
               "how_they_fight": {"Striking": s, "Grappling": g, "Defense": d, "Pace & cardio": p, "Fight IQ": iq},
               "patterns": patterns, "concerns": concerns, "keys_to_beat": keys, "news": news,
               "sources": [SRC[k] for k in sources], "depth": depth}


# ---- Featherweight: Vinicius Oliveira vs. Pat Sabatini
report("Pat Sabatini",
       "A Renzo Gracie Philly featherweight grappler (22-5, age 36), on four straight wins since his R1 knockout loss to "
       "Diego Lopes in 2023: a R1 submission of Jonathan Pearce, then decisions over Brito, Mariscal and Gomis.",
       "Functional at best; lands about 2.4 significant strikes a minute and uses strikes to set up shots.",
       "The whole game: about four takedowns per 15 minutes and 65% control time; 12 submission wins, seven in R1.",
       "Hard to hit while he's on top (absorbs 1.3 a minute), but all three of his stoppage losses were R1 knockouts.",
       "Grinds three full rounds; his last three wins all went the distance.",
       "Disciplined, one-dimensional; chains takedowns until one lands.",
       ["R1 submissions or 15 minutes of control", "Chain wrestling to the back"],
       ["Knocked out in R1 three times (Lopes the latest)", "Age 36"],
       ["Stuff the first takedowns and punch him on the way in", "Make him strike"],
       [n("2026-11-06", "Booked against Vinicius Oliveira at UFC Vegas 125.", "yahoo_sabatini")],
       ["yahoo_sabatini", "sherdog_12", "data"], "moderate")

report("Vinicius Oliveira",
       "A Brazilian featherweight knockout artist (24-7, age 31; Sombra Team), 5-1 in the UFC: decisions over Ricky Simon, "
       "Said Nurmagomedov and Kyler Phillips, a R2 submission loss to Mario Bautista in February, then a R2 knockout of Andre "
       "Fili in June.",
       "Volume and power: about 5.4 significant strikes and 0.6 knockdowns per 15 minutes; 17 knockouts, 12 in R1.",
       "Defends 73% of takedowns but was submitted by Bautista in R2.",
       "Absorbs 2.7 a minute; stopped four times by knockout earlier in his career.",
       "Goes three hard rounds; three of his UFC wins were decisions.",
       "Aggressive; walks forward behind combinations.",
       ["Early knockouts against strikers", "Wins decisions on volume against good opponents"],
       ["Submitted by a wrestler (Bautista)", "Can be taken down and held"],
       ["Wrestle him, take the back", "Make him carry weight on the fence"],
       [n("2026-11-06", "Booked against Pat Sabatini at UFC Vegas 125.", "yahoo_sabatini")],
       ["yahoo_sabatini", "sherdog_12", "data"], "moderate")

# ---- Welterweight: Daniil Donchenko vs. Neil Magny
report("Neil Magny",
       "The UFC's welterweight gatekeeper (32-14, age 39; Elevation Fight Team), booked for his 39th UFC fight. Alternates "
       "wins and losses since 2024: knocked out by Morales and Prates in R1, beat Zaleski and Matthews, submitted by Amosov "
       "in R1, then stopped Ramiz Brahimaj in R2 in August.",
       "Long, busy jab-and-knee striker (3.2 a minute); five of his wins are R2-R3 knockouts.",
       "Clinch and top pressure late in fights; submissions in R2-R3.",
       "Hittable (absorbs 2.6 a minute, 48% defense); stopped in R1 eight times, including his last three losses.",
       "His best rounds are late; 13 of his wins are three-round decisions.",
       "Experienced and patient; outlasts rather than outclasses.",
       ["Wins late: decisions, or R2-R3 stoppages", "Grinds tiring opponents in the clinch"],
       ["Finished in R1 by power and by grapplers", "Age 39"],
       ["Hit him early", "Take the back in R1"],
       [n("2026-11-10", "Called out by Seokhyeon Ko as the welterweight gatekeeper.", "yahoo_ko_magny"),
        n("2026-11-24", "Books UFC fight No. 39 against Daniil Donchenko.", "yahoo_magny")],
       ["yahoo_magny", "yahoo_ko_magny", "data"], "moderate")

report("Daniil Donchenko",
       "A 25-year-old Ukrainian welterweight striker (15-2; Tiger Muay Thai), 4-0 in the UFC: knockouts of Sezinando (R1) "
       "and Berggren (R2), decisions over Morono and Soriano. Magny is the biggest name he has faced.",
       "Sharp, high-output kickboxer: about 6.1 significant strikes and 1.4 knockdowns per 15 minutes; nine knockouts, six "
       "in R2.",
       "Rarely wrestles; has a R4 and a R1 submission from his regional run.",
       "Hard to hit (71% defense, 2.1 absorbed a minute); never finished.",
       "Has gone five rounds twice; his finishes come in R1-R2.",
       "Composed; picks shots and builds to the finish.",
       ["R2 knockouts", "Wins decisions on volume against durable opponents"],
       ["Untested against an elite grappler", "Thin takedown record (defends 72%)"],
       ["Clinch and wrestle", "Make it a long, ugly fight"],
       [n("2026-11-24", "Booked against Neil Magny at UFC Vegas 125.", "yahoo_magny")],
       ["yahoo_magny", "sherdog_12", "data"], "moderate")

# ---- Middleweight: Azamat Bekoev vs. Eric McConico
report("Eric McConico",
       "A middleweight (11-6, age 36; MMA Lab) who alternates wins and losses in the UFC: knocked out by Ruziboev (R2), "
       "Susurkaev (R3) and Donte Johnson (R1, August), with a split decision over Cody Brundage and a decision over Rodolfo "
       "Vieira in between.",
       "Mid-volume (3.3 a minute); four knockouts, two of them in R3.",
       "Three R1 submission wins on the regional scene; went the distance with Vieira, a black-belt grappler.",
       "Absorbs more than he lands (3.7 a minute); knocked out five times, three of them in the UFC.",
       "Goes three rounds; finishes late as well as early.",
       "Gritty; outlasts grapplers.",
       ["Decisions over grapplers", "Late knockouts"],
       ["Knocked out in three of his five UFC fights", "Age 36"],
       ["Strike with him; he has been knocked out in every round", "Pressure early"],
       [n("2026-11-29", "Faces Azamat Bekoev at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Featherweight: Yadier Del Valle vs. Ezra Elliott
report("Yadier Del Valle",
       "A Tampa featherweight grappler (11-1, age 30; Gracie Barra Westchase), 3-1 in the UFC: R1 submissions of Connor "
       "Matthews and Isaac Dulgarian, a decision loss to Jordan Leavitt in February, and a R1 knockout of Darren Elkins in "
       "August.",
       "Limited; lands about 2.1 a minute and uses strikes to close distance.",
       "Takes people down often (about 6.7 per 15 minutes) and hunts submissions (1.7 per 15); four R1 submission wins.",
       "Never finished; his one loss was to another grappler on the cards.",
       "Front-loads his offence; his wins are R1 finishes or decisions.",
       "Grappler first; works off the takedown.",
       ["R1 submissions off takedowns", "Wears opponents down on top"],
       ["Out-grappled by Leavitt", "Little damage on the feet"],
       ["Defend the first takedown and strike", "Stay off the mat early"],
       [n("2026-11-14", "Booked against Ezra Elliott at UFC Vegas 125.", "yahoo_delvalle")],
       ["yahoo_delvalle", "sherdog_12", "data"], "moderate")

report("Ezra Elliott",
       "An unbeaten 26-year-old featherweight (8-0; MMA Lab) who won his UFC debut on points over Damien Anderson in July "
       "after five straight R1 finishes on the regional scene (four submissions, one knockout).",
       "Took heavy fire in his debut (absorbed about 5 a minute).",
       "A finisher on the mat: five R1 submissions.",
       "Never finished, but was hit a lot in his only UFC fight.",
       "Went 15 minutes for the first time in his debut.",
       "Opportunistic; early submissions.",
       ["R1 submissions", "Scrambles into chokes"],
       ["Absorbed heavy volume in his debut", "Untested against a strong wrestler"],
       ["Out-wrestle him; keep him on the bottom", "Volume on the feet"],
       [n("2026-11-14", "Booked against Yadier Del Valle at UFC Vegas 125.", "yahoo_delvalle")],
       ["yahoo_delvalle", "data"], "thin")

# ---- Middleweight: Nick Klein vs. Trent Miller
report("Trent Miller",
       "A Las Vegas middleweight (10-3, age 31; Xtreme Couture) who won a UFC contract at the second try on the Contender "
       "Series in August (R2 submission), a year after being knocked out in R1 there. UFC debut.",
       "Puncher: five R1 knockouts among his ten wins.",
       "Has two submission wins (R1, R2); submitted twice himself (R1, R2).",
       "Knocked out in R1 by Ryan Gandra on the Contender Series in 2025.",
       "Has gone the distance once (a split decision).",
       "Aggressive early.",
       ["R1 knockouts"],
       ["Submitted twice", "Knocked out in R1 in 2025"],
       ["Take him down; he has been submitted twice", "Survive the first round"],
       [n("2026-11-29", "Makes his UFC debut against Nick Klein at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Featherweight: Roman Puga vs. Ramon Taveras
report("Ramon Taveras",
       "A featherweight striker (11-4, age 33; Bulldog Boxing), 1-2 in the UFC: a split decision over Serhiy Sidey in 2024, "
       "then decision losses to Davey Grant and Jack Jenkins.",
       "Boxing-based; six knockouts, three in R1.",
       "Three submission wins on the regional scene; rarely shoots in the UFC.",
       "Knocked out twice in R1 (once by Sidey on the Contender Series); went the distance in both UFC losses.",
       "Has gone the distance in all three UFC fights.",
       "Measured; has lost close decisions to busier fighters.",
       ["Goes the distance in the UFC"],
       ["Two straight losses", "Outworked over three rounds"],
       ["Outwork him", "Pressure and volume"],
       [n("2026-11-29", "Faces Roman Puga at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

report("Roman Puga",
       "A featherweight (6-1, age 30) who won a UFC contract on the Contender Series in August with a decision over Taner "
       "Trembley, after four straight knockouts on the regional scene (three in R1, two of them in LFA). UFC debut.",
       "Knockout puncher: five knockouts, three in R1.",
       "One R1 submission win.",
       "Knocked out once, in R2 at Bellator in 2019.",
       "Went 15 minutes for the first time on the Contender Series.",
       "Aggressive early.",
       ["R1 knockouts"],
       ["Thin record against top opposition"],
       ["Take him into the later rounds"],
       [n("2026-11-29", "Makes his UFC debut against Ramon Taveras at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Featherweight: Jamall Emmers vs. Ramiro Jimenez
report("Jamall Emmers",
       "A veteran featherweight (23-8, age 37; Pinnacle MMA) on three straight wins: R1 knockouts of Gabriel Miranda and "
       "Lerryan Douglas and a decision over Hyder Amil. 6-4 in the UFC.",
       "Busy, powerful striker: about 4.5 a minute and 0.9 knockdowns per 15 minutes; six R1 knockouts.",
       "Mixes in takedowns (2.6 per 15 minutes) and control (30%).",
       "Knocked out in R1 by Nate Landwehr in 2024; three of his losses are split decisions.",
       "Comfortable over three rounds (nine decision wins).",
       "Experienced; mixes striking and wrestling.",
       ["R1 knockouts or decisions", "Close fights on the cards"],
       ["Age 37", "Knocked out by Landwehr"],
       ["Pressure him early", "Win the close rounds with volume"],
       [n("2026-11-29", "Faces unbeaten newcomer Ramiro Jimenez at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "moderate")

report("Ramiro Jimenez",
       "An unbeaten Mexican featherweight (11-0, age 28) and Combate Global tournament winner who knocked out Tommy Cuozzi "
       "in R1 on the Contender Series in August 2025. His UFC debut comes about 17 months after that win.",
       "Knockout puncher: six knockouts, all in R1; won a tournament semifinal and final on the same night in 2023.",
       "Three R1 submission wins.",
       "Never finished.",
       "Has gone the distance once; most of his wins are over in R1.",
       "Fast starter.",
       ["R1 finishes"],
       ["About 17 months out", "Untested past R1 against good opposition"],
       ["Survive the first round and make him work", "Take him down"],
       [n("2026-11-29", "Makes his UFC debut against Jamall Emmers at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Women's flyweight/strawweight: Anna Melisano vs. Marina Spasic
report("Anna Melisano",
       "A Texas flyweight (6-2, age 30; Spartan Fitness MMA) and former Fury FC fighter, submitted in R1 by Dione Barbosa in "
       "her UFC debut in July.",
       "Mid-volume striker; two knockouts (one in R3).",
       "One R1 submission win; submitted twice (R1, R2).",
       "Submitted in both her losses.",
       "Three of her wins went the distance.",
       "Steady.",
       ["Wins on the cards"],
       ["Submitted in both losses"],
       ["Take her down and hunt submissions"],
       [n("2026-11-29", "Faces Marina Spasic at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

report("Marina Spasic",
       "A Serbian women's strawweight/flyweight striker (7-2) from FNC and Brave CF, submitted in R1 by Stephanie Luciano "
       "in her UFC debut in August.",
       "Finisher on the feet: six knockouts spread across R1-R3.",
       "Little shown; submitted in R1 in her debut.",
       "Lost a decision at Brave in 2025.",
       "Finishes late as well as early.",
       "Aggressive striker.",
       ["Knockouts in any round"],
       ["Submitted quickly on the mat"],
       ["Take her down"],
       [n("2026-11-29", "Faces Anna Melisano at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Women's bantamweight: Melissa Mullins vs. Smilla Sundell
report("Smilla Sundell",
       "A 22-year-old Swedish former ONE Championship Muay Thai champion (3-0 in MMA; Fairtex) who won her UFC contract in "
       "October with a decision over Alex Pereira's sister Aline on the Contender Series. Makes her UFC debut against Melissa "
       "Mullins.",
       "Elite Muay Thai: knees, kicks and clinch work; two knockouts (R1, R2).",
       "The question mark: three pro MMA fights.",
       "Never finished.",
       "Went 15 minutes on the Contender Series.",
       "Composed; Sherdog noted doubts about her readiness despite the win.",
       ["Clinch knees and kicks", "Finishes strikers"],
       ["Three MMA fights; grappling untested"],
       ["Take her down", "Avoid the clinch on the feet"],
       [n("2026-10-14", "Won her UFC contract with a decision over Aline Pereira on the Contender Series.", "sherdog_sundell"),
        n("2026-11-29", "Makes her UFC debut against Melissa Mullins at women's bantamweight.", "sherdog_12")],
       ["sherdog_sundell", "lowkick_sundell", "sherdog_12", "data"], "thin")

report("Melissa Mullins",
       "An English bantamweight (7-3, age 35; Lions Gym Coventry), 2-3 in the UFC and on two straight losses: a decision to "
       "Darya Zheleznyakova and a R1 submission by Beatriz Mesquita in June.",
       "Power puncher: four knockouts (three in R1).",
       "Mixes in takedowns (1.9 per 15 minutes) and control (40%).",
       "Knocked out in R2 by Nora Cornolle; submitted in R1 by Mesquita.",
       "Three decision wins.",
       "Straightforward.",
       ["R1 knockouts", "Wrestles when she can"],
       ["Two straight losses", "Finished by a striker and a grappler"],
       ["Strike with her at range", "Grapple her"],
       [n("2026-11-29", "Faces debuting Smilla Sundell at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

# ---- Middleweight: Martin Kozak vs. Tre'ston Vines
report("Martin Kozak",
       "An unbeaten Czech middleweight (7-0, age 24; Mattix MMA) from Real Fight Arena who won his UFC contract with a R2 "
       "knockout of Christian Echols on the Contender Series in September. UFC debut.",
       "Five knockouts across R1-R3.",
       "Two submission wins (R1, R2).",
       "Never finished.",
       "Finishes in all three rounds.",
       "Finisher.",
       ["Knockouts in any round"],
       ["Untested at UFC level"],
       ["Pressure him early"],
       [n("2026-11-29", "Makes his UFC debut against Tre'ston Vines at UFC Vegas 125.", "sherdog_12")],
       ["sherdog_12", "data"], "thin")

report("Tre'ston Vines",
       "An Alabama middleweight ('TV Time', 10-4-1; Kage Fit Academy) who took his UFC debut on less than a week's notice "
       "and was knocked out by Ateba Gautier in R1 at UFC 320 in October 2025, then fought to a split draw in the Road to "
       "UFC semifinals in August. Our dataset does not hold his record yet; this report leans on his profiles.",
       "Six knockout wins.",
       "One submission win (a rear-naked choke).",
       "Knocked out in R1 by Gautier on short notice.",
       "Went 15 minutes in the Road to UFC draw.",
       "Unknown.",
       ["Knockouts"],
       ["Knocked out in R1 in his debut"],
       ["Pressure him early"],
       [n("2025-10-01", "Took a UFC 320 debut on less than a week's notice against Ateba Gautier.", "si_vines"),
        n("2026-11-29", "Faces Martin Kozak at UFC Vegas 125.", "sherdog_12")],
       ["si_vines", "ufc_vines", "sherdog_12"], "thin")

# ---- Light heavyweight: Damian Piwowarczyk vs. Felipe Franco
report("Damian Piwowarczyk",
       "A Polish light heavyweight (12-4, age 29; Czerwony Smok) from KSW who won his UFC contract with a R1 knockout of "
       "Emilio Quissua on the Contender Series in September. UFC debut.",
       "Seven knockouts, five in R1.",
       "Four submission wins (R1-R2); submitted in R1 by Marcin Wojcik at KSW 98.",
       "Knocked out once and submitted once, both in R1.",
       "Mostly finishes inside two rounds.",
       "Fast starter.",
       ["R1 finishes"],
       ["Finished in R1 twice"],
       ["Take him down; he has been submitted"],
       [],
       ["data"], "thin")

# ---- Welterweight: Christopher Alvidrez vs. Ty Miller
report("Christopher Alvidrez",
       "A welterweight (7-1, age 30; The Goat Shed Academy) who won his UFC contract with a R1 TKO of Eliezer Kubanza on "
       "the Contender Series in September 2025, his fifth straight R1 knockout. UFC debut, after an earlier booking fell "
       "through.",
       "Five R1 knockouts in a row.",
       "One R1 submission win.",
       "His only loss was a 2022 decision.",
       "Has gone the distance twice (one win, one loss).",
       "Fast starter.",
       ["R1 knockouts"],
       ["Untested past R1 against good opposition", "Over a year between fights"],
       ["Survive R1 and take him late"],
       [n("2026-11-29", "Makes his UFC debut against Ty Miller at welterweight.", "sherdog_12")],
       ["ufc_alvidrez", "sherdog_12", "data"], "thin")

report("Ty Miller",
       "An unbeaten Albuquerque welterweight (8-0, 1 NC, age 26; FIT NHB), 2-0 in the UFC: a R1 TKO of Adam Fugitt with a "
       "second left in the round at UFC 324 (Performance of the Night) and a R3 TKO of Billy Goff in August.",
       "Busy striker: about 5.6 significant strikes a minute and 0.6 knockdowns per 15 minutes; four knockouts.",
       "Rarely wrestles (0.6 takedowns per 15).",
       "Takes a lot back (4.2 a minute) but has never been finished.",
       "Can finish late (Goff in R3); three decision wins.",
       "Composed; keeps working until the finish comes.",
       ["Knockouts late in rounds", "Wins on volume"],
       ["Absorbs a lot"],
       ["Wrestle him", "Counter as he comes forward"],
       [n("2026-01-20", "Targeted a statement win in his UFC debut at UFC 324.", "abq_miller"),
        n("2026-11-29", "Faces Christopher Alvidrez at UFC Vegas 125.", "sherdog_12")],
       ["abq_miller", "sherdog_12", "data"], "moderate")

for name in R:
    (ROOT / "reports" / f"{slug(name)}.json").write_text(json.dumps(R[name], indent=1, ensure_ascii=False) + "\n")

APPEND = {
    "gabriel-bonfim": ([n("2026-10-30", "Main event with Brady at UFC Vegas 124 cancelled when Brady withdrew; said he was "
                                        "confused by the late pullout.", "yahoo_bonfim"),
                        n("2026-11-16", "Brady fight rebooked to headline UFC Vegas 125 (five rounds).", "sherdog_rebook")], None),
    "sean-brady": ([n("2026-10-29", "Withdrew from the UFC Vegas 124 main event against Bonfim with a staph infection: 'I "
                                    "couldn't walk.'", "be_brady"),
                    n("2026-10-30", "Detailed the injury (a staph infection) behind the withdrawal.", "mmaf_brady_out"),
                    n("2026-11-16", "Bonfim fight rebooked to headline UFC Vegas 125.", "sherdog_rebook"),
                    n("2026-12-02", "Confirmed Din Thomas will still be in his corner.", "bjpenn_din")],
                   ["Withdrew from the November main event with a staph infection"]),
    "azamat-bekoev": ([n("2026-11-29", "Faces Eric McConico at UFC Vegas 125.", "sherdog_12")], None),
    "nick-klein": ([n("2026-10-31", "Submitted by Joseph Kropschot in R2 at UFC Vegas 123; 0-3 in the UFC.", "cageside_klein"),
                    n("2026-11-29", "Faces debuting Trent Miller at UFC Vegas 125.", "sherdog_12")],
                   ["0-3 in the UFC, stopped in R2 each time"]),
    "felipe-franco": ([n("2026-10-10", "Submitted by Brendson Ribeiro's guillotine in R1 off his own takedown.", "cageside_franco")],
                      ["Caught in a guillotine off his own takedown"]),
}
for s, (items, concerns) in APPEND.items():
    f = ROOT / "reports" / f"{s}.json"
    raw = f.read_text()
    rep = json.loads(raw)
    have = {(x.get("date"), x.get("text")) for x in rep.get("news", [])}
    rep["news"] = rep.get("news", []) + [x for x in items if (x["date"], x["text"]) not in have]
    if concerns:
        rep["concerns"] = list(rep.get("concerns", [])) + [c for c in concerns if c not in rep.get("concerns", [])]
    rep["event"] = EV
    rep["updated"] = UPDATED
    f.write_text(json.dumps(rep, indent=1, ensure_ascii=raw.isascii()) + "\n")
print(len(R), "reports;", len(APPEND), "updated")
