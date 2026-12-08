"""Scouting reports, Tuesday 2026-12-08: the UFC Dallas card (UFC Fight Night: Rodriguez vs. Garcia, 2027-01-16) and the
last UFC 335 gaps (John Yannis; King Green and Malcolm Wellmaker refreshed).

Written from our verified records (data/verified/fights.csv: Sherdog, UFCStats and Wikipedia cross-checked; per-minute
rates from the export) and the outlets' news collected in data/scouting/news.jsonl. Most of the Dallas card was booked in
mid-November and the outlets have not run previews yet; the reports are refreshed in fight week.
"""

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATED = "2026-12-08T20:00:00+00:00"
DALLAS = "UFC Fight Night: Rodríguez vs. Garcia"
U335 = "UFC 335: Oliveira vs. Lopes"


def src(outlet, title, url, date, author=""):
    return {"outlet": outlet, "author": author, "title": title, "url": url, "date": date}


SRC = {
    "data": src("Fight Lab verified records", "data/verified/fights.csv (Sherdog, UFCStats and Wikipedia, cross-checked)",
                "https://www.sherdog.com/", "2026-12-08"),
    "mmaf_main": src("MMA Fighting", "Yair Rodriguez vs. Steve Garcia set for UFC Dallas main event",
                     "https://www.mmafighting.com/ufc/521613/yair-rodriguez-vs-steve-garcia-set-for-ufc-dallas-main-event", "2026-11-15"),
    "mania_yair": src("MMA Mania", "UFC Dallas' Yair Rodriguez opens up about 'rough' 21-month layoff",
                      "https://www.mmamania.com/latest-news/489415/ufc-dallas-yair-rodriguez-opens-up-about-rough-21-month-layoff-my-income-is-through-fighting", "2026-12-02"),
    "sherdog_yair_lopes": src("Sherdog", "Yair Rodriguez insists Diego Lopes fight is only a matter of time",
                              "https://www.sherdog.com/news/news/Yair-Rodriguez-insists-Diego-Lopes-fight-is-only-a-matter-of-time-203838", "2026-12-03"),
    "yahoo_garcia": src("MMA Junkie (via Yahoo)", "Steve Garcia has no room for B-side mentality before second UFC main event",
                        "https://sports.yahoo.com/articles/steve-garcia-no-room-b-185024696.html", "2026-11-20"),
    "mmaf_soldic": src("MMA Fighting", "Roberto Soldic vs. Daniel Rodriguez targeted for UFC Dallas",
                       "https://www.mmafighting.com/ufc/520233/roberto-soldic-vs-daniel-rodriguez-targeted-for-ufc-dallas", "2026-11-09"),
    "sherdog_six": src("Sherdog", "UFC adds six fights to 2027 Dallas card, including Magomed Zaynukov",
                       "https://www.sherdog.com/news/news/UFC-adds-six-fights-to-2027-Dallas-card-including-Magomed-Zaynukov-203700", "2026-11-19"),
    "be_zaynukov": src("Bloody Elbow", "'John Pork' Magomed Zaynukov gets rebooked after missing UFC Qatar",
                       "https://bloodyelbow.com/2026/11/19/john-pork-magomed-zaynukov-gets-rebooked-after-missing-ufc-qatar-in-list-of-new-ufc-dallas-bouts/", "2026-11-19"),
    "be_complete": src("Bloody Elbow", "UFC Dallas update: Yair Rodriguez card complete with 13 fights confirmed",
                       "https://bloodyelbow.com/2026/11/23/ufc-dallas-update-yair-rodriguez-card-complete-with-13-fights-confirmed/", "2026-11-23"),
    "yahoo_garza": src("MMA Junkie (via Yahoo)", "John Garza gets homecoming for second UFC bout",
                       "https://sports.yahoo.com/articles/john-garza-gets-homecoming-second-135026056.html", "2026-11-15"),
    "mania_green_gordon": src("MMA Mania", "Grudge match! UFC 335 adds King Green vs. Jared Gordon 2 in last-second addition",
                              "https://www.mmamania.com/latest-news/489918/grudge-match-ufc-335-adds-king-green-vs-jared-gordon-2-in-last-second-addition", "2026-12-04"),
    "sherdog_green_crash": src("Sherdog", "King Green involved in car crash caught on livestream",
                               "https://www.sherdog.com/news/news/King-Green-involved-in-car-crash-caught-on-livestream-203359", "2026-10-27"),
    "sherdog_wellmaker": src("Sherdog", "Malcolm Wellmaker says UFC loss 'hurts' after American Top Team move",
                             "https://www.sherdog.com/news/news/Malcolm-Wellmaker-says-UFC-loss-hurts-after-American-Top-Team-move-203385", "2026-10-28"),
}


def slug(name):
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


R = {}


def n(date, text, key):
    return {"date": date, "text": text, "source": SRC[key]["url"]}


def report(name, event, summary, s, g, d, p, iq, patterns, concerns, keys, news, sources, depth):
    R[name] = {"name": name, "updated": UPDATED, "event": event, "summary": summary,
               "how_they_fight": {"Striking": s, "Grappling": g, "Defense": d, "Pace & cardio": p, "Fight IQ": iq},
               "patterns": patterns, "concerns": concerns, "keys_to_beat": keys, "news": news,
               "sources": [SRC[k] for k in sources], "depth": depth}


BOOKED = "2026-11-15"

# ---- Main event
report("Yair Rodriguez", DALLAS,
       "The former interim featherweight champion (age 34), back after about 21 months out: his last fight was a decision "
       "over Patricio Freire in April 2025. 11-5 in the UFC, with losses to Holloway, Volkanovski (R3 TKO) and Ortega (R3 "
       "submission). Says the layoff was 'rough', including financially.",
       "Kicks from every angle, spinning attacks and a knockdown rate of about 1.4 per 15 minutes; dangerous early "
       "(knockouts of Ortega in R1, Korean Zombie in R5).",
       "Active guard and triangles (submissions in R1, R2 and R3); stops 75% of takedowns.",
       "Hard to hit cleanly (absorbs about 2.2 a minute) but finished in three of his five losses.",
       "Can go five rounds; dangerous all fight.",
       "Creative and opportunistic; can be outworked by steady pressure.",
       ["Finishes in any round, including late", "Submissions off his back"],
       ["21-month layoff", "Finished in three of five losses"],
       ["Pressure and volume; keep him on the fence", "Make him wrestle"],
       [n("2026-11-15", "Headlines UFC Dallas against Steve Garcia.", "mmaf_main"),
        n("2026-12-02", "Says the 21-month layoff was 'rough', including financially.", "mania_yair"),
        n("2026-12-03", "Still wants a grudge match with Diego Lopes.", "sherdog_yair_lopes")],
       ["mmaf_main", "mania_yair", "sherdog_yair_lopes", "data"], "moderate")

report("Steve Garcia", DALLAS,
       "A Jackson-Wink featherweight knockout artist (age 34), 8-3 in the UFC, whose five-fight run (Costa, Choi, Nelson, "
       "Kattar, Onama: four knockouts) ended with a R2 knockout loss to Diego Lopes in June. His second UFC main event.",
       "High-volume pressure puncher (about 6.4 significant strikes a minute) with 16 knockouts, nine in R1.",
       "Rarely wrestles; submitted twice in R1 earlier in his career.",
       "Absorbs a lot (4.8 a minute) and was stopped by Lopes.",
       "Most fights end early; went 15 minutes once in the UFC (Kattar).",
       "Aggressive; trades to land.",
       ["R1-R2 knockouts", "Overwhelming volume"],
       ["Absorbs heavy volume", "Knocked out by Lopes in his last fight"],
       ["Counter him as he comes in", "Take him down"],
       [n("2026-11-15", "Faces Yair Rodriguez in the UFC Dallas main event.", "mmaf_main"),
        n("2026-11-20", "Says he has no B-side mentality for his second main event.", "yahoo_garcia")],
       ["mmaf_main", "yahoo_garcia", "data"], "moderate")

# ---- Main card / prelims
report("Daniel Rodriguez", DALLAS,
       "A 10th Planet welterweight (age 39), 10-5 in the UFC; won three straight in 2024-25 (Morono, Ponzinibbio by R3 TKO, "
       "Holland), then was knocked out in R1 by Uros Medic in August.",
       "Southpaw boxer with volume (about 4.9 a minute); twelve knockouts across R1-R3.",
       "10th Planet black belt; occasional submissions; stops 79% of takedowns.",
       "Knocked out in R1 by Garry and Medic; absorbs as much as he lands.",
       "Strong over three rounds; five decision wins.",
       "Experienced, durable in decisions.",
       ["Decisions on volume", "Late finishes"],
       ["Age 39; knocked out in R1 twice recently"],
       ["Power early; he can be caught"],
       [n("2026-11-09", "Booked against Roberto Soldic at UFC Dallas.", "mmaf_soldic")],
       ["mmaf_soldic", "data"], "moderate")

report("Geoff Neal", DALLAS,
       "A Fortis MMA welterweight (age 36), 8-6 in the UFC, on a run of three losses in four: Garry (split), then R1 "
       "knockouts by Carlos Prates (August 2025) and Uros Medic (February).",
       "Southpaw counter puncher; nine knockouts in R1-R2, including Luque (R3) and dos Anjos (R1).",
       "Wrestles little (0.2 takedowns per 15); submitted twice in R3 (Rakhmonov).",
       "Knocked out in R1 in his last two fights.",
       "Absorbs about 5 a minute; fades in volume fights.",
       "Patient counter-striker.",
       ["R1-R2 counter knockouts"],
       ["Knocked out in his last two fights", "Age 36"],
       ["Pressure and volume; wrestle late"],
       [n("2026-11-19", "Faces Chris Curtis at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Chris Curtis", DALLAS,
       "A Xtreme Couture veteran (age 39), 6-6 in the UFC with one no contest, now at welterweight: split win over Max "
       "Griffin (2025), then a decision loss to Myktybek Orolbai in March.",
       "Pressure boxer with volume (about 5.5 a minute); 17 knockouts in his career, spread across all rounds.",
       "Little wrestling; stops 73% of takedowns.",
       "Hard to finish: stopped twice in 46 fights (Kopylov R3).",
       "Goes the distance often; 11 decision wins.",
       "Veteran grinder.",
       ["Decisions and late knockouts"],
       ["Age 39", "Two losses in three"],
       ["Outwork him early; he starts slowly"],
       [n("2026-11-19", "Faces Geoff Neal at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Chidi Njokuani", DALLAS,
       "A rangy welterweight kickboxer (age 37), 6-5 in the UFC, who beat Joel Alvarez by decision in August after losses "
       "to Jake Matthews (R1 submission) and Carlos Leal.",
       "Long kicks, knees and straight punches; nine R1 knockouts in his career.",
       "Submitted four times, three in R1; wrestles little.",
       "Knocked out four times in R1.",
       "Fine over three rounds.",
       "Range striker.",
       ["R1 knockouts at range", "Decisions"],
       ["Submitted early (Matthews)", "Age 37"],
       ["Close the distance and grapple"],
       [n("2026-11-19", "Faces Ignacio Bahamondes at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Ignacio Bahamondes", DALLAS,
       "A tall Chilean lightweight-welterweight (age 29), 7-4 in the UFC: R1 finishes of Giagos, Torres and Jalin Turner, "
       "decision losses to Fiziev and Tofiq Musayev, and a decision over Muslim Salikhov in September.",
       "Long-range striker: spinning kicks and straight punches; eight R1 knockouts.",
       "Submission threat (1.45 attempts per 15) and willing to wrestle.",
       "Hittable (absorbs 4.6 a minute; 45% striking defence); never knocked out.",
       "Three-round decisions in his losses.",
       "Dangerous when hurt opponents open up.",
       ["R1 finishes"],
       ["Out-pointed by pressure (Fiziev, Musayev)"],
       ["Pressure and volume over three rounds"],
       [n("2026-11-19", "Faces Chidi Njokuani at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Ryan Spann", DALLAS,
       "A Fortis MMA light heavyweight-turned-heavyweight (age 35), 10-7 in the UFC, alternating wins and losses: knocked "
       "out in R2 by Guskov, Cortes-Acosta and Mario Pinto (September), with submission wins over St. Preux and Brzeski.",
       "Long but limited striker (about 2.2 a minute).",
       "Guillotine and front-headlock specialist: 14 career submissions, 12 in R1; three takedowns per 15.",
       "Knocked out six times, all in R1-R2.",
       "Most fights end early.",
       "Hunts the neck from the first exchange.",
       ["R1 guillotines"],
       ["Knocked out in R2 three times since 2024"],
       ["Stay out of the front headlock; land power early"],
       [n("2026-11-19", "Faces Louie Sutherland at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Louie Sutherland", DALLAS,
       "A Scottish heavyweight from Great Britain Top Team (age 32), 1-3 in the UFC: a decision over Tai Tuivasa (May) "
       "between R1 submission losses to Valter Walker and Jose Luiz and a R1 knockout by Brando Pericic.",
       "Seven R1 knockouts on the regional scene; trades openly.",
       "Submitted twice in R1 in the UFC.",
       "Absorbs as much as he lands (4.8 a minute).",
       "Can go three rounds (Tuivasa).",
       "Brawler.",
       ["R1 knockouts regionally"],
       ["Submitted twice in R1 in the UFC", "Two losses in a row"],
       ["Take him down; front headlock"],
       [n("2026-11-19", "Faces Ryan Spann at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Kennedy Nzechukwu", DALLAS,
       "A Fortis MMA heavyweight (age 34), 8-8 in the UFC, winless in his last three: a submission loss to Valter Walker, a "
       "draw with Marcus Almeida and a R1 knockout by Shamil Gaziev in August.",
       "Long, powerful but hittable; eight knockouts in R1-R2.",
       "Some wrestling (about one takedown per 15); submitted twice.",
       "Absorbs 6.5 strikes a minute, the most on the card; knocked out three times in R1.",
       "Fades when fights go long.",
       "Inconsistent.",
       ["Early knockouts"],
       ["Durability", "Winless in three"],
       ["Pressure him; he absorbs a lot"],
       [n("2026-11-19", "Faces Elisha Ellison at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "moderate")

report("Elisha Ellison", DALLAS,
       "A heavyweight (age 29) from Combat Sport & Fitness, 0-2 in the UFC, both R1 knockout losses (Brando Pericic, Gable "
       "Steveson in July). Five regional wins, all in R1.",
       "Heavy puncher (all five wins in R1).",
       "One R1 submission win; submitted once.",
       "Knocked out in R1 in both UFC fights.",
       "Has never fought past R1 in our records.",
       "Raw.",
       ["R1 or nothing"],
       ["0-2 in the UFC, both R1 knockouts"],
       ["Survive the first two minutes"],
       [n("2026-11-19", "Faces Kennedy Nzechukwu at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "thin")

report("Gilbert Urbina", DALLAS,
       "A BMF Ranch middleweight (age 30), 2-3 in the UFC: knocked out in R1 by Radtke and Medic, then a R1 knockout of "
       "Vlastislav Cepo in August.",
       "Limited volume (2.5 a minute); three knockouts.",
       "Grappler: 1.75 submission attempts per 15 and a fifth of fight time in control.",
       "Knocked out twice in R1.",
       "Three decision wins.",
       "Grinder.",
       ["Grappling control"],
       ["Knocked out twice in R1"],
       ["Strike early; keep it standing"],
       [n("2026-11-23", "Faces Robert Valentin at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Robert Valentin", DALLAS,
       "A Swiss middleweight from Fight Move Academy (age 31), 2-3 in the UFC, on two straight R1 submissions (Julien Leblanc "
       "in April, Dusko Todorovic in August) after three losses.",
       "Some power (three knockouts); not a volume striker.",
       "Submission hunter: eight of his twelve wins by submission, six in R1.",
       "Knocked out three times (Loder R2, Gautier R1).",
       "Fights end early either way.",
       "Opportunistic on the ground.",
       ["R1 submissions"],
       ["Knocked out by strikers"],
       ["Keep it standing and land first"],
       [n("2026-11-23", "Faces Gilbert Urbina at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Michael Aljarouj", DALLAS,
       "A Swiss-based flyweight from Old School Academy (age 29), 0-1 in the UFC after a decision loss to Fabia Sintes in "
       "September; a former Hexagone MMA fighter with five-round experience.",
       "Seven knockouts, four in R1.",
       "Three submissions; low takedown volume.",
       "Stopped twice in our records.",
       "Has gone five rounds twice.",
       "Patient.",
       ["Early knockouts regionally"],
       ["Out-pointed in his UFC debut"],
       ["Volume over three rounds"],
       [n("2026-11-23", "Faces Alden Coria at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Diego Ferreira", DALLAS,
       "A 41-year-old Fortis MMA lightweight, 11-7 in the UFC, who beat Billy Quarantillo by decision in August after losses "
       "to Grant Dawson and Alexander Hernandez (R2 knockout).",
       "Heavy, straight punches (about 5.2 a minute); five knockouts.",
       "BJJ black belt: seven submissions; stops 76% of takedowns.",
       "Knocked out five times, mostly in R1-R2.",
       "Can go three rounds.",
       "Veteran.",
       ["Decisions and mid-fight submissions"],
       ["Age 41", "Knocked out in R2 three times"],
       ["Pace and volume; power early"],
       [n("2026-11-23", "Faces MarQuel Mederos at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "moderate")

report("MarQuel Mederos", DALLAS,
       "An MMA Lab lightweight (age 30), 4-0-1 in the UFC after his Contender Series win: decisions over Quinones, Hubbard "
       "and Choinski, a draw with Chris Padilla in April and a R2 knockout of Mason Jones in August.",
       "Very high volume (about 8 significant strikes a minute); seven knockouts.",
       "Wrestles too (1.8 takedowns per 15); stops 75%.",
       "Never stopped.",
       "Pushes the pace for three rounds.",
       "Relentless.",
       ["Volume decisions", "Late finishes"],
       ["Has not faced a submission specialist of Ferreira's level"],
       ["Counter his volume; submission threats"],
       [n("2026-11-23", "Faces Diego Ferreira at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "moderate")

report("Magomed Zaynukov", DALLAS,
       "An unbeaten Dagestani lightweight (9-0 in our records, age 31) from the Abdulmanap Nurmagomedov school, nicknamed "
       "'John Pork'; Contender Series decision in 2025 and a decision over Damian Rzepecki in July. Was due at UFC Qatar but "
       "missed it and was rebooked.",
       "Five knockouts, four in R1.",
       "Wrestling base (1.4 takedowns per 15).",
       "Never beaten.",
       "Four straight decisions.",
       "Controlled.",
       ["Decisions on wrestling"],
       ["Missed his UFC Qatar booking"],
       ["Stuff takedowns and pressure"],
       [n("2026-11-19", "Rebooked for UFC Dallas against Piero Guaylupo after missing UFC Qatar.", "be_zaynukov")],
       ["be_zaynukov", "sherdog_six", "data"], "thin")

report("Piero Guaylupo", DALLAS,
       "An unbeaten Peruvian lightweight (13-0, age 22) from Los Perros Sarnosos, signed after a Contender Series decision "
       "over Callum Connor in September; a prospect on our list. Eleven knockouts, including R4 finishes in five-rounders.",
       "Heavy hands: six R1 knockouts and finishes in R2-R4.",
       "Stops 80% of takedowns.",
       "Hittable (46% defence) but never stopped.",
       "Finishes late as well as early.",
       "Young, aggressive.",
       ["Knockouts in any round"],
       ["UFC debut; untested against a wrestler"],
       ["Wrestle him; avoid his power"],
       [n("2026-11-19", "Makes his UFC debut against Magomed Zaynukov at UFC Dallas.", "sherdog_six")],
       ["sherdog_six", "data"], "thin")

report("John Garza", DALLAS,
       "A Texas bantamweight (age 24) from AzTex MMA, 0-1 in the UFC after a decision loss to Farid Basharat in July; five "
       "straight Fury FC wins before that. A homecoming fight in Dallas.",
       "Three knockouts.",
       "Takedowns (1.8 per 15) and a submission.",
       "Hittable (38% defence).",
       "Two decision wins.",
       "Developing.",
       ["Grinding decisions"],
       ["Absorbs a lot"],
       ["Volume and power early"],
       [n("2026-11-15", "Gets a homecoming fight for his second UFC bout.", "yahoo_garza")],
       ["yahoo_garza", "data"], "thin")

report("Toshiomi Kazama", DALLAS,
       "A Japanese bantamweight (age 29), 2-3 in the UFC: knocked out in R1 by Rinya Nakamura, Garrett Armfield and Elijah "
       "Smith (August 2025), with a R2 submission of Grigoriou in between.",
       "High volume (7 a minute) and power (1.2 knockdowns per 15).",
       "Six submissions, five in R1; stops 85% of takedowns.",
       "Knocked out three times in R1 in the UFC.",
       "Fights end early.",
       "Aggressive.",
       ["R1 submissions", "Early exchanges"],
       ["Chin: three R1 knockout losses", "Out since August 2025"],
       ["Land first; he gets hit"],
       [n("2026-11-23", "Faces John Garza at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Steven Asplund", DALLAS,
       "A heavyweight (age 28) from McCune's Martial Arts, 2-1 in the UFC: a R2 knockout of Sean Sharaf, a decision loss to "
       "Vitor Petrino and a decision over Guilherme Pat in August.",
       "Six knockouts across R1-R3.",
       "Some wrestling.",
       "Submitted once (R2).",
       "Can go three rounds.",
       "Steady.",
       ["Knockouts in any round"],
       ["Out-wrestled by Petrino"],
       ["Wrestle him"],
       [n("2026-11-23", "Faces Gokhan Saricam at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Gokhan Saricam", DALLAS,
       "A Dutch-Turkish heavyweight (age 35) from MMA Vlaardingen, ex-Bellator, 1-0 in the UFC after a R2 knockout of Tanner "
       "Boser in April.",
       "Eight knockouts, seven in R1.",
       "Wrestles some (1.3 takedowns per 15).",
       "Never knocked out.",
       "Three decision wins.",
       "Experienced.",
       ["R1 knockouts"],
       ["Age 35; out since April"],
       ["Out-work him"],
       [n("2026-11-23", "Faces Steven Asplund at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Sam Hughes", DALLAS,
       "A Fortis MMA strawweight (age 34), 6-6 in the UFC: a R2 submission of Shauna Bannon (2025) and a decision loss to "
       "Piera Rodriguez in March.",
       "Volume striker (about 4.9 a minute) who absorbs as much.",
       "Four submissions.",
       "Mostly decision losses; stopped twice.",
       "Goes the distance.",
       "Gritty.",
       ["Close decisions"],
       ["Absorbs 5.4 a minute"],
       ["Wrestle her"],
       [n("2026-11-23", "Faces Karolina Kowalkiewicz at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "thin")

report("Karolina Kowalkiewicz", DALLAS,
       "A 41-year-old former title challenger from American Top Team, 9-10 in the UFC, on three straight losses (Lucindo, "
       "Gomes, and a R3 knockout by Julia Polastri in October 2025).",
       "Volume boxing and clinch knees.",
       "Wrestles (2.2 takedowns per 15) and holds a quarter of fight time in control.",
       "Hard to hit (2.3 a minute absorbed) but slowing.",
       "Decisions: eleven of her 16 wins.",
       "Veteran.",
       ["Decisions"],
       ["Age 41", "Three straight losses", "Out since October 2025"],
       ["Volume and movement"],
       [n("2026-11-23", "Faces Sam Hughes at UFC Dallas.", "be_complete")],
       ["be_complete", "data"], "moderate")

# UFC 335 gap
report("John Yannis", U335,
       "A bantamweight from Ambush Muay Thai (age 32), 1-2 in the UFC: submitted by Austin Bashi in R1 (2025), a R1 "
       "knockout of Jamie Siraj in April and a decision loss to Marcus McGhee in June. Former Fury FC fighter.",
       "Muay Thai striker; six knockouts, three in R2 and one in a fourth round.",
       "Submitted twice (R1, R2).",
       "Never knocked out.",
       "Goes the distance often.",
       "Patient.",
       ["Mid-fight knockouts"],
       ["Submitted early by grapplers"],
       ["Take him down early"],
       [], ["data"], "thin")

for name in R:
    (ROOT / "reports" / f"{slug(name)}.json").write_text(json.dumps(R[name], indent=1, ensure_ascii=False) + "\n")

APPEND = {
    "king-green": ([n("2026-10-27", "Unhurt in a car crash he caught on livestream.", "sherdog_green_crash"),
                    n("2026-12-04", "Rematches Jared Gordon at UFC 335 (their 2023 fight ended in a no contest in R1).", "mania_green_gordon")], U335,
                   "A 40-year-old Philly-shell counter boxer (17-15 UFC) who won four straight in 2025-26 (three finishes), "
                   "then was knocked out in R1 by Esteban Ribovics in October. Rematches Jared Gordon at UFC 335."),
    "jared-gordon": ([n("2026-12-04", "Rematches King Green at UFC 335, added late to the card.", "mania_green_gordon")], U335, None),
    "malcolm-wellmaker": ([n("2026-10-28", "Says the third straight loss 'hurts'; has moved to American Top Team.", "sherdog_wellmaker")],
                          U335,
                          "A bantamweight knockout puncher (2-3 UFC; three straight R1 knockouts to start) now on three straight "
                          "losses: Ewing (decision), Juan Diaz (R2 submission) and Otari Tanzilovi (R2 knockout, October). Newly at "
                          "American Top Team; faces John Yannis at UFC 335."),
    "roberto-soldic": ([n("2026-11-09", "Faces Daniel Rodriguez at UFC Dallas.", "mmaf_soldic")], DALLAS,
                       "Former two-division KSW champion (age 31) and a knockout artist (18 knockouts), 1-0 in the UFC after a "
                       "decision over Kalinn Williams at UFC 332. Faces Daniel Rodriguez at UFC Dallas."),
    "alden-coria": ([n("2026-11-23", "Faces Michael Aljarouj at UFC Dallas after his first UFC loss (R1 knockout by Imanol "
                                     "Rodriguez).", "be_complete")], DALLAS, None),
}
for s, (items, event, summary) in APPEND.items():
    f = ROOT / "reports" / f"{s}.json"
    raw = f.read_text()
    rep = json.loads(raw)
    have = {(x.get("date"), x.get("text")) for x in rep.get("news", [])}
    rep["news"] = rep.get("news", []) + [x for x in items if (x["date"], x["text"]) not in have]
    rep["event"] = event
    if summary:
        rep["summary"] = summary
    rep["updated"] = UPDATED
    f.write_text(json.dumps(rep, indent=1, ensure_ascii=raw.isascii()) + "\n")
print(len(R), "reports;", len(APPEND), "updated")
