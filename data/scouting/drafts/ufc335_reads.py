"""Draft scouting reads for UFC 335: Oliveira vs. Lopes (2026-12-12), Tuesday 2026-12-08.

logit: how far (log-odds, 0..0.8) the read moves the model toward `favours`, for what the model can't see. The model's
number (stats only) and FanDuel's no-vig number toward a are from the picks sheet of 2026-12-08 ~17:10 UTC. Finalized Friday
2026-12-11: no lean changed; Jesse Holland's (SB Nation) main-card picks recorded. Weigh-in results were not yet readable.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[1]))
from mma_predictor.reads import Pundits, check_read  # noqa: E402

EVENT, DATE = "UFC 335: Oliveira vs. Lopes", "2026-12-12"
RESULTS = "https://en.wikipedia.org/wiki/UFC_335"
CREATED = "2026-12-08T18:00:00+00:00"

P = {
    ("Charles Oliveira", "Diego Lopes"): (0.31, 0.572),
    ("Alex Pereira", "Sergei Pavlovich"): (0.35, 0.36),
    ("Brandon Moreno", "Charles Johnson"): (0.67, 0.674),
    ("Jared Gordon", "King Green"): (0.44, 0.315),
    ("Chris Ewert", "Damian Pinas"): (0.17, 0.143),
    ("Ethyn Ewing", "Kyler Phillips"): (0.65, 0.701),
    ("Chase Hooper", "Chris Padilla"): (0.32, 0.373),
    ("Chris Gutierrez", "Cody Haddon"): (0.46, 0.277),
    ("Junior Tafa", "Quentin Pasley"): (0.38, 0.248),
    ("Jacqueline Cavalcanti", "Michelle Montague"): (0.46, 0.422),
    ("John Yannis", "Malcolm Wellmaker"): (0.56, 0.396),
    ("Angela Hill", "Shanelle Dyer"): (0.28, 0.315),
    ("Nilson Rojas", "Roque Conceicao"): (0.41, 0.337),
}

READS = [
    dict(a='Charles Oliveira', b='Diego Lopes', favours='Charles Oliveira', logit=0.0, confidence="low",
         reasoning="The model has Lopes at 69% on Oliveira's age and recent knockout losses; the market has Oliveira at 57%. Oliveira showed a cut above his eyebrow two weeks out. No lean until fight week.",
         factors=["Oliveira's submission game", "Oliveira's age and knockout losses (against)", 'Cut above his eyebrow in camp (against)']),
    dict(a='Alex Pereira', b='Sergei Pavlovich', favours='Sergei Pavlovich', logit=0.0, confidence="low",
         reasoning='Pereira at heavyweight against a natural heavyweight with heavy hands. Model and market both favour Pavlovich.',
         factors=["Pavlovich's size and power", "Pereira's power (against)"]),
    dict(a='Brandon Moreno', b='Charles Johnson', favours='Brandon Moreno', logit=0.0, confidence="low",
         reasoning='Model and market agree on Moreno.',
         factors=["Moreno's experience"]),
    dict(a='Jared Gordon', b='King Green', favours='King Green', logit=0.0, confidence="low",
         reasoning='A rematch of a 2023 no contest. The market has Green at 69%, the model a closer fight; Green, at 40, was knocked out in R1 in October. No lean.',
         factors=["Green's counters", 'Green knocked out in R1 last time (against)']),
    dict(a='Chris Ewert', b='Damian Pinas', favours='Damian Pinas', logit=0.0, confidence="low",
         reasoning="Ewert, on 12 days' notice and up at light heavyweight, has been knocked out in R1 before. Model and market agree on Pinas.",
         factors=["Pinas's power", "Ewert's short notice"]),
    dict(a='Ethyn Ewing', b='Kyler Phillips', favours='Ethyn Ewing', logit=0.0, confidence="low",
         reasoning='Model and market agree on Ewing.',
         factors=["Ewing's form"]),
    dict(a='Chase Hooper', b='Chris Padilla', favours='Chris Padilla', logit=0.0, confidence="low",
         reasoning="Model and market agree on Padilla; Hooper's submissions are the danger.",
         factors=["Padilla's pressure", "Hooper's submissions (against)"]),
    dict(a='Chris Gutierrez', b='Cody Haddon', favours='Cody Haddon', logit=0.1, confidence="low",
         reasoning="Gutierrez is 35, out 14 months and on short notice; the model can't see the notice. A small lean to Haddon, whom the market already favours.",
         factors=['Gutierrez on short notice after 14 months out', "Gutierrez's experience (against)"]),
    dict(a='Junior Tafa', b='Quentin Pasley', favours='Quentin Pasley', logit=0.0, confidence="low",
         reasoning='Model and market agree on Pasley, a prospect on our list.',
         factors=["Pasley's form"]),
    dict(a='Jacqueline Cavalcanti', b='Michelle Montague', favours='Michelle Montague', logit=0.0, confidence="low",
         reasoning='A close fight on both numbers.',
         factors=["Montague's pace"]),
    dict(a='John Yannis', b='Malcolm Wellmaker', favours='Malcolm Wellmaker', logit=0.0, confidence="low",
         reasoning="The model has Yannis at 56% on Wellmaker's three straight losses; the market has Wellmaker at 60%. Wellmaker's new camp (ATT) is unpriced by the model. No lean.",
         factors=["Wellmaker's power", "Wellmaker's three straight losses (against)", 'Yannis submitted twice (against)']),
    dict(a='Angela Hill', b='Shanelle Dyer', favours='Shanelle Dyer', logit=0.0, confidence="low",
         reasoning='Model and market agree on Dyer.',
         factors=["Dyer's youth"]),
    dict(a='Nilson Rojas', b='Roque Conceicao', favours='Roque Conceicao', logit=0.0, confidence="low",
         reasoning='Model and market agree on Conceicao.',
         factors=["Conceicao's power"]),
]
HOL = "https://sports.yahoo.com/mma/articles/ufc-335-predictions-preview-analysis-150500073.html"
PUNDIT_PICKS = [
    ("Charles Oliveira", "Diego Lopes", "SB Nation (via Yahoo)", "Jesse Holland", "Charles Oliveira", "DEC", HOL),
    ("Alex Pereira", "Sergei Pavlovich", "SB Nation (via Yahoo)", "Jesse Holland", "Alex Pereira", "KO/TKO", HOL),
    ("Brandon Moreno", "Charles Johnson", "SB Nation (via Yahoo)", "Jesse Holland", "Brandon Moreno", "DEC", HOL),
    ("Jared Gordon", "King Green", "SB Nation (via Yahoo)", "Jesse Holland", "King Green", "SUB", HOL),
    ("Chris Ewert", "Damian Pinas", "SB Nation (via Yahoo)", "Jesse Holland", "Damian Pinas", "KO/TKO", HOL),
]


bouts = []
for r in READS:
    pm, pf = P[(r["a"], r["b"])]
    r.update(event=EVENT, date=DATE, p_model=pm, p_market=pf, created=CREATED,
             pundits=[{"outlet": o, "author": au, "pick": pk, "method": m, "url": u}
                      for a, b, o, au, pk, m, u in PUNDIT_PICKS if {a, b} == {r["a"], r["b"]}])
    check_read(r)
    bouts.append(r)
(ROOT / "reads" / "2026-12-12-ufc-335-oliveira-vs-lopes.json").write_text(
    json.dumps({"event": EVENT, "date": DATE, "results_url": RESULTS, "bouts": bouts}, indent=1, ensure_ascii=False) + "\n")
if PUNDIT_PICKS:
    pun = Pundits(ROOT / "pundits.jsonl")
    for a, b, o, au, pk, m, u in PUNDIT_PICKS:
        pm, pf = P[(a, b)]
        p_pick = None if pf is None else (pf if pk == a else 1 - pf)
        pun.add({"event": EVENT, "date": DATE, "a": a, "b": b, "outlet": o, "author": au, "pick": pk, "method": m,
                 "url": u, "p_market_pick": p_pick})
    pun.save()
print(len(bouts), "reads;", len(PUNDIT_PICKS), "pundit picks")
