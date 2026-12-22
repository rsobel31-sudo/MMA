"""Draft scouting reads for UFC Fight Night: Rodriguez vs. Garcia (Dallas, 2027-01-16), Tuesday 2026-12-15.

logit: how far (log-odds, 0..0.8) the read moves the model toward `favours`, for what the model can't see. The model's
number (stats only, toward a) is from `card-picks draft` of 2026-12-15 (McVey-da Lapa, added later, from 2026-12-22). BestFightOdds has no FanDuel lines for the card
yet, so there is no market number; no outlet has published picks. Every read is 0 until fight week; the factors come
from the scouting reports of 2026-12-08.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[1]))
from mma_predictor.reads import check_read  # noqa: E402

EVENT, DATE = "UFC Fight Night: Rodríguez vs. Garcia", "2027-01-16"
RESULTS = "https://en.wikipedia.org/wiki/UFC_Fight_Night:_Rodr%C3%ADguez_vs._Garcia"
CREATED = "2026-12-15T21:00:00+00:00"


def rd(a, b, pm, favours, reasoning, factors):
    return dict(a=a, b=b, favours=favours, logit=0.0, confidence="low", reasoning=reasoning, factors=factors,
                p_model=pm, p_market=None)


READS = [
    rd("Yair Rodriguez", "Steve Garcia", 0.50, "Yair Rodriguez",
       "The model has it even. Rodriguez returns from about 21 months out; Garcia was knocked out by Lopes in June. No lean.",
       ["Rodriguez's 21-month layoff (against)", "Garcia knocked out in his last fight (against)", "Garcia's early power"]),
    rd("Daniel Rodriguez", "Roberto Soldic", 0.22, "Roberto Soldic",
       "The model favours Soldic at 78%. Rodriguez is 39 and was knocked out in R1 by Medic in August.",
       ["Soldic's power", "Rodriguez's age and recent knockout (against)", "Soldic looked hittable at UFC 332 (owner's note)"]),
    rd("Geoff Neal", "Chris Curtis", 0.60, "Geoff Neal",
       "Two veterans in decline: Neal knocked out in his last two, Curtis 39 with two losses in three. No lean.",
       ["Neal knocked out twice in a row (against)", "Curtis's age (against)"]),
    rd("Chidi Njokuani", "Ignacio Bahamondes", 0.36, "Ignacio Bahamondes",
       "The model favours the younger, taller Bahamondes.",
       ["Bahamondes's R1 finishing", "Njokuani's age (against)"]),
    rd("Ryan Spann", "Louie Sutherland", 0.67, "Ryan Spann",
       "Spann's submissions against a fighter submitted twice in R1 in the UFC; Spann has been knocked out in R2 three "
       "times since 2024.",
       ["Spann's submissions", "Sutherland submitted twice in R1 (against)", "Spann's durability (against)"]),
    rd("Kennedy Nzechukwu", "Elisha Ellison", 0.86, "Kennedy Nzechukwu",
       "The model has Nzechukwu at 86%; Ellison is 0-2 in the UFC, both R1 knockouts.",
       ["Ellison knocked out in R1 twice in the UFC (against)", "Nzechukwu winless in three (against)"]),
    rd("Gilbert Urbina", "Robert Valentin", 0.56, "Gilbert Urbina",
       "Close on the model. Urbina has been knocked out twice in R1; Valentin is on two straight R1 submissions.",
       ["Urbina's power", "Valentin's submissions", "Urbina knocked out twice in R1 (against)"]),
    rd("Alden Coria", "Michael Aljarouj", 0.73, "Alden Coria",
       "Coria's counter-striking against a fighter out-pointed in his debut; Coria's first UFC loss was a R1 knockout in "
       "October.",
       ["Coria's accuracy", "Coria knocked out last time (against)"]),
    rd("Diego Ferreira", "MarQuel Mederos", 0.25, "MarQuel Mederos",
       "Ferreira is 41 and has been knocked out in R2 three times; Mederos is unbeaten in the UFC.",
       ["Ferreira's age (against)", "Ferreira's submissions", "Mederos unbeaten in five UFC fights"]),
    rd("Magomed Zaynukov", "Piero Guaylupo", 0.64, "Magomed Zaynukov",
       "Two unbeaten fighters: Zaynukov's wrestling against Guaylupo, a 22-year-old knockout puncher on our prospect list "
       "making his UFC debut.",
       ["Zaynukov's wrestling", "Guaylupo's power", "Guaylupo's debut against a wrestler (against)"]),
    rd("John Garza", "Toshiomi Kazama", 0.71, "John Garza",
       "Kazama has been knocked out in R1 three times and is out since August 2025; Garza fights at home in Dallas.",
       ["Kazama's chin (against)", "Kazama's layoff (against)", "Garza absorbs a lot (against)"]),
    rd("Steven Asplund", "Gokhan Saricam", 0.47, "Gokhan Saricam",
       "Close on the model; Saricam knocked out Boser in his debut, Asplund was out-wrestled by Petrino.",
       ["Saricam's power", "Saricam's age (against)"]),
    rd("Jackson McVey", "Douglas da Lapa", 0.42, "Douglas da Lapa",
       "Added 2026-12-22. The model has the unbeaten debutant at 58%. McVey's fights all end inside two rounds, and he "
       "has been submitted twice; da Lapa has six knockouts and no submission threat. No lean until fight week.",
       ["Da Lapa's power", "McVey's porous defense (against)", "McVey's R1 finishing", "Da Lapa's UFC debut (against)"]),
    rd("Sam Hughes", "Karolina Kowalkiewicz", 0.79, "Sam Hughes",
       "Kowalkiewicz is 41 on three straight losses and out since October 2025.",
       ["Kowalkiewicz's age and form (against)", "Hughes absorbs a lot (against)"]),
]

for r in READS:
    r.update(event=EVENT, date=DATE, created=CREATED, pundits=[])
    check_read(r)
(ROOT / "reads" / "2027-01-16-ufc-fight-night-rodriguez-vs-garcia.json").write_text(
    json.dumps({"event": EVENT, "date": DATE, "results_url": RESULTS, "bouts": READS}, indent=1, ensure_ascii=False) + "\n")
print(len(READS), "reads")
