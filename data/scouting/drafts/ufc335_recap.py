"""Card review for UFC 335: Oliveira vs. Lopes (T-Mobile Arena, Las Vegas, 2026-12-12).

What happened in every bout (our own words, from Sherdog's play-by-play and round scoring and the recaps the sweep
collected: MMA Mania's play-by-play and recaps, MMA Fighting, LowKick MMA, Cageside Press, MMA Junkie through Yahoo),
the pre-fight claims checked against the fights, judged performances for data/scouting/fight_notes.json where two
outlets agree, and a dated note in both fighters' scouting reports. Written Sunday 2026-12-13. No owner's notes for
this card.

Eleven bouts are in the recap. Two more are not: Chase Hooper vs. Chris Padilla was a no contest (an accidental groin
strike at 1:28 of round 1), and Ethyn Ewing beat Kyler Phillips by unanimous decision (29-28, 29-28, 30-27), a bout
Sherdog's fighter pages don't list yet, so it is not in the verified data and its pick stays ungraded until they do.
Both get a report note here from MMA Mania's results and Sherdog's play-by-play.

The pick'em pre-fight record for Conceicao-Rojas did not attach in the packet (name spelling "Roque Conceicao Moreira
Junior"); the pick was Conceicao by submission in round 1 (a method override; the model had a knockout) and it is
checked from the locked picks file.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "2026-12-12-ufc-335-oliveira-vs-lopes"
EVENT, DATE, WRITTEN = "UFC 335 - Oliveira vs. Lopes", "2026-12-12", "2026-12-13"
UPDATED = "2026-12-13T19:00:00+00:00"
SHERDOG = "https://www.sherdog.com/news/news/UFC-335-Oliveira-vs-Lopes-playbyplay-results-round-scoring-203971"
MANIA = "https://www.mmamania.com/ufc-results/490034/ufc-335-live-results-highlights-play-by-play-oliveira-vs-lopes"


def chk(by, claim, tag, favoured, verdict, note):
    return {"by": by, "claim": claim, "tag": tag, "favoured": favoured, "verdict": verdict, "note": note}


LOPES, OLIV = "Diego Lopes", "Charles Oliveira"
PEREIRA, PAV = "Alex Pereira", "Sergei Pavlovich"
MORENO, CJ = "Brandon Moreno", "Charles Johnson"
GORDON, GREEN = "Jared Gordon", "King Green"
PINAS, EWERT = "Damian Pinas", "Christopher Ewert"
HADDON, GUTI = "Cody Haddon", "Chris Gutierrez"
TAFA, PASLEY = "Junior Tafa", "Quentin Pasley"
MONT, CAVA = "Michelle Montague", "Jacqueline Cavalcanti"
YANNIS, WELL = "John Yannis", "Malcolm Wellmaker"
HILL, DYER = "Angela Hill", "Shanelle Dyer"
ROQUE, ROJAS = "Roque Conceicao Moreira Junior", "Nilson Rojas"

STORIES = {
    "diego-lopes-charles-oliveira": dict(
        summary="Oliveira came forward with kicks to the body and calf and stood square in front of Lopes. Lopes answered "
                "with his first real combination and a left hook that dropped Oliveira flat; two hammerfists followed and "
                "it was over at 0:58 of round 1. Lopes takes the BMF title.",
        turning_point="The left hook as Oliveira walked forward into range.",
        verdict="right, for our reasons",
        checks=[
            chk("pick", "Oliveira finished 13 times, seven in R1; Lopes finishes early", "durability", LOPES, "held",
                "Knocked out inside a minute."),
            chk("read", "Oliveira's submission game", "grappling", OLIV, "untested", "Never got near a takedown."),
            chk("read", "Oliveira's age and knockout losses (against)", "durability", LOPES, "held",
                "Same pattern as the Topuria loss: walked forward and was flattened."),
            chk("read", "Cut above his eyebrow in camp (against)", "injury", LOPES, "untested", "Over before it mattered."),
            chk("model", "Fresher body", "wear_and_tear", LOPES, "held", "The older, more worn fighter went out from one shot."),
            chk("model", "Power vs chin", "power_vs_chin", LOPES, "held", "One clean hook."),
            chk("model", "Fight Matrix rating", "outside_rating", OLIV, "failed", "The higher-rated fighter lost in 58 seconds."),
            chk("model", "Striking rating", "striking_rating", LOPES, "held", "Landed first and cleanest."),
            chk("model", "Age", "age_curve", LOPES, "held", "The 37-year-old's chin went."),
        ]),
    "alex-pereira-sergei-pavlovich": dict(
        summary="Pereira won round 1 on all three Sherdog cards with calf kicks and jabs from range. In round 2 Pavlovich "
                "landed an overhand right that left Pereira on wobbly legs and pinned him on the fence, but when they "
                "separated Pereira froze him with a right hand and knocked him out cold with a left hook at 2:28.",
        turning_point="Pereira surviving the overhand right and landing the counter left hook on the separation.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Pavlovich's size; his finishes all come in R1", "size", PAV, "failed",
                "Pavlovich never hurt him in R1 and was knocked out in R2."),
            chk("read", "Pavlovich's size and power", "power", PAV, "mixed", "Hurt Pereira badly in R2 but could not finish."),
            chk("read", "Pereira's power (against)", "power", PEREIRA, "held", "Two punches ended it."),
            chk("model", "Size gap", "size_gap", PAV, "failed", "The bigger man gained nothing from his size."),
            chk("model", "Age", "age_curve", PAV, "failed", "The 39-year-old won."),
            chk("model", "Fresher body", "wear_and_tear", PAV, "mixed", "Pereira's chin wobbled but held."),
            chk("model", "Wrestling rating", "wrestling_rating", PEREIRA, "untested", "No takedowns."),
            chk("model", "Overall rating", "overall", PEREIRA, "held", "The better fighter won."),
        ]),
    "brandon-moreno-charles-johnson": dict(
        summary="Johnson won round 1 on Sherdog's cards by scrambling up from two Moreno takedowns and scoring from his "
                "back. Moreno then took over on the feet with speed and combinations, won round 2 and dropped and "
                "wobbled Johnson several times in round 3 for a 29-28 x3 decision.",
        turning_point="Moreno switching from takedowns to boxing in round 2.",
        verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Moreno's volume and grappling over three rounds; Johnson only stopped twice", "durability", MORENO,
                "mixed", "Volume won it; the grappling did not (Johnson scrambled up every time). Johnson survived."),
            chk("read", "Moreno's experience", "experience", MORENO, "held", "Adjusted after losing R1."),
            chk("model", "Wrestling rating", "wrestling_rating", MORENO, "mixed", "Took him down but couldn't keep him there."),
            chk("model", "Overall rating", "overall", MORENO, "held", "Clearly the better fighter over 15 minutes."),
        ]),
    "jared-gordon-king-green": dict(
        summary="Green was docked a point for an eye poke that stopped the fight for close to five minutes in round 1, "
                "which Sherdog's scorers then had 9-9 after Green's takedown and knees. Gordon took the next two rounds "
                "with a sweep, back takes and a long top-control spell in round 3, and won 29-27 on all three cards.",
        turning_point="The point deduction for the eye poke, which turned a level round 1 into a deficit for Green.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Green's counters win rounds; Gordon durable over three", "style", GREEN, "failed",
                "Gordon took the fight to the mat and Green's counters barely showed."),
            chk("read", "Green's counters", "striking", GREEN, "failed", "Little landed after R1."),
            chk("read", "Green knocked out in R1 last time (against)", "durability", GORDON, "untested", "Not hurt."),
            chk("model", "Fresher body", "wear_and_tear", GORDON, "held", "The 40-year-old had nothing late; Gordon controlled R3."),
            chk("model", "Overall rating", "overall", GREEN, "failed", "Lost every scored round after R1."),
            chk("model", "Striking exchange", "striking_exchange", GREEN, "mixed", "Even on the feet; the fight was won on the mat."),
            chk("model", "Fight Matrix rating", "outside_rating", GREEN, "failed", "Lost clearly."),
            chk("model", "Age", "age_curve", GORDON, "held", "The younger man won the later rounds."),
        ]),
    "damian-pinas-christopher-ewert": dict(
        summary="Ewert, on 12 days' notice, came forward and landed leg kicks and jabs early. Pinas warmed up with body "
                "work and knees from the collar tie, then landed a right hand that dropped Ewert, who crumpled backward "
                "and took one more shot before the stoppage at 2:31 of round 1.",
        turning_point="The right hand over the top after two knees to the body.",
        verdict="right, for our reasons",
        checks=[
            chk("pick", "Pinas's power (nine R1 finishes) against a short-notice fighter knocked out in R1 before",
                "power", PINAS, "held", "R1 knockout."),
            chk("read", "Pinas's power", "power", PINAS, "held", "One right hand."),
            chk("read", "Ewert's short notice", "short_notice", PINAS, "mixed", "Ewert was competitive until the punch."),
            chk("model", "Overall rating", "overall", PINAS, "held", "Clear winner."),
            chk("model", "Power vs chin", "power_vs_chin", PINAS, "held", "R1 knockout."),
            chk("model", "Wrestling rating", "wrestling_rating", PINAS, "untested", "Stayed standing."),
            chk("model", "Striking rating", "striking_rating", PINAS, "held", "The cleaner, heavier strikes."),
        ]),
    "cody-haddon-chris-gutierrez": dict(
        summary="Haddon took Gutierrez down repeatedly in round 1, shed a guillotine, and finished the round on his back "
                "with hooks in (10-9 on all three Sherdog cards). Early in round 2 he took him down again, hurt him with "
                "punches and elbows from behind and finished with a rear-naked choke at 1:36.",
        turning_point="The round 2 takedown that led straight to the back.",
        verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Gutierrez 35, off 14 months and on short notice; Haddon's pace; Gutierrez finished only once",
                "short_notice", HADDON, "mixed", "Haddon's pace and wrestling won it, but he finished a man finished only once before."),
            chk("read", "Gutierrez on short notice after 14 months out", "short_notice", HADDON, "held",
                "Never solved the takedowns."),
            chk("read", "Gutierrez's experience (against)", "experience", GUTI, "failed", "No answer to the wrestling."),
            chk("model", "Fresher body", "wear_and_tear", HADDON, "held", "Gutierrez faded under control."),
            chk("model", "Experience", "experience", GUTI, "failed", "Didn't show."),
            chk("model", "Wrestling edge", "wrestling_edge", HADDON, "held", "Took him down at will."),
            chk("model", "Striking exchange", "striking_exchange", HADDON, "untested", "Decided on the mat."),
        ]),
    "junior-tafa-quentin-pasley": dict(
        summary="The unbeaten Pasley took Tafa down twice early and hurt his lead leg with kicks, but couldn't keep him "
                "down. Tafa, who had missed weight, came over the top with a right, followed with a "
                "left hook that floored Pasley and finished him with punches at 3:54 of round 1.",
        turning_point="The left hook behind the missed overhand right.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Pasley's finishes are all R1; Tafa stopped five times", "durability", PASLEY, "failed",
                "Tafa took Pasley's best and finished him."),
            chk("read", "Pasley's form", "form", PASLEY, "failed", "First loss, in his UFC debut."),
            chk("model", "Submission threat", "submission_threat", PASLEY, "untested", "Never held Tafa down."),
            chk("model", "Experience", "experience", TAFA, "held", "The UFC veteran handled the debut nerves better."),
            chk("model", "Fresher body", "wear_and_tear", PASLEY, "untested", "Ended in R1."),
            chk("model", "Wrestling rating", "wrestling_rating", PASLEY, "mixed", "Got takedowns, couldn't keep them."),
        ]),
    "michelle-montague-jacqueline-cavalcanti": dict(
        summary="Cavalcanti outstruck Montague at range through round 1 (10-9 on all three Sherdog cards) and into round "
                "2. When Cavalcanti slipped, Montague closed into the clinch, isolated an arm and rolled through a "
                "kimura that broke Cavalcanti's arm at 2:20 of round 2.",
        turning_point="Cavalcanti's slip, which let Montague into the clinch.",
        verdict="right, other reasons",
        checks=[
            chk("pick", "Close fight; Cavalcanti never stopped, so a decision", "durability", MONT, "failed",
                "Finished by kimura in R2."),
            chk("read", "Montague's pace", "pace", MONT, "failed", "Losing the striking until the slip."),
            chk("model", "Striking exchange", "striking_exchange", CAVA, "held", "Cavalcanti won the stand-up clearly."),
            chk("model", "Wrestling rating", "wrestling_rating", MONT, "held", "The clinch won it."),
            chk("model", "Wrestling edge", "wrestling_edge", MONT, "held", "Once in the clinch she finished it."),
            chk("model", "Striking rating", "striking_rating", CAVA, "held", "Better on the feet."),
        ]),
    "john-yannis-malcolm-wellmaker": dict(
        summary="Wellmaker won a slow first round on kicks and feints. In round 2 Yannis dropped him twice with left hands "
                "over the top and won the round despite a late right hook that rocked him; in round 3 Wellmaker tired and "
                "Yannis kept swinging. Split decision for Yannis, though all three Sherdog scorers had him 29-28. Fight "
                "of the Night.",
        turning_point="The two knockdowns in round 2.",
        verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Wellmaker has lost three straight, stopped in R2 twice; Yannis's knockouts come in R2",
                "durability", YANNIS, "mixed", "Two R2 knockdowns, but Wellmaker survived and rallied."),
            chk("read", "Wellmaker's power", "power", WELL, "mixed", "Rocked Yannis late in R2, nothing more."),
            chk("read", "Wellmaker's three straight losses (against)", "form", YANNIS, "held", "Now four."),
            chk("read", "Yannis submitted twice (against)", "grappling", WELL, "untested", "Stayed standing."),
        ]),
    "angela-hill-shanelle-dyer": dict(
        summary="Dyer landed more from range, but Hill walked through it and won the first two rounds with right hands "
                "over the top and work in the clinch, dropping Dyer in round 2. Dyer took round 3 with front kicks and "
                "combinations, not enough: 29-28 Hill on all three official cards and all three of Sherdog's.",
        turning_point="Hill's right hands that dropped Dyer in round 2.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Model and market agree on Dyer; Hill goes the distance", "youth", DYER, "failed",
                "Went the distance, but the 41-year-old won it."),
            chk("read", "Dyer's youth", "age", DYER, "failed", "Hill had the better first two rounds."),
            chk("model", "Fresher body", "wear_and_tear", DYER, "failed", "Hill outlasted her in the exchanges that mattered."),
            chk("model", "Age", "age_curve", DYER, "failed", "Hill, 41, won."),
            chk("model", "Experience", "experience", HILL, "held", "Clinch craft and the counter right won rounds."),
        ]),
    "roque-conceicao-moreira-junior-nilson-rojas": dict(
        summary="Rojas dropped Conceicao with a left hook in round 1 and outworked him for the round, though Conceicao "
                "dropped him back with a knee late. Conceicao decked him with a left hook early in round 2 and controlled "
                "the rest of the fight from top position with ground and pound, winning 30-27, 29-27, 29-27.",
        turning_point="The round 2 knockdown that put Conceicao on top for good.",
        verdict="right, other reasons",
        checks=[
            chk("pick", "Conceicao's submissions (a method override; the model had a knockout)", "grappling", ROQUE,
                "mixed", "Won on top position and ground and pound, not a submission."),
            chk("model", "Overall rating", "overall", ROQUE, "held", "Won rounds 2 and 3 clearly."),
            chk("model", "Wrestling rating", "wrestling_rating", ROQUE, "held", "Took and held top position in R2-R3."),
        ]),
}

NOTES = [
    ("diego-lopes-charles-oliveira", LOPES, OLIV, "striking", 2.0, ["power", "counter", "finishing"],
     "Knocked Oliveira out with his first real combination at 0:58 of R1."),
    ("alex-pereira-sergei-pavlovich", PEREIRA, PAV, "striking", 1.5, ["calf_kick", "counter", "power", "chin"],
     "Won R1 with calf kicks and jabs, survived being hurt in R2, then knocked Pavlovich out with a counter left hook."),
    ("brandon-moreno-charles-johnson", MORENO, CJ, "striking", 1.5, ["speed", "combinations", "pressure"],
     "Took over on the feet from R2 and dropped or wobbled Johnson several times in R3."),
    ("brandon-moreno-charles-johnson", CJ, MORENO, "grappling", 1.0, ["scramble", "get_up", "guard_offense"],
     "Got up from every Moreno takedown in R1 and scored from his back with upkicks and elbows."),
    ("jared-gordon-king-green", GORDON, GREEN, "wrestling", 1.0, ["td", "back_take", "control"],
     "Won R2-R3 with a sweep, back takes and long top control."),
    ("damian-pinas-christopher-ewert", PINAS, EWERT, "striking", 1.5, ["power", "knees", "body"],
     "Body work and knees from the collar tie set up the right hand that ended it at 2:31 of R1."),
    ("cody-haddon-chris-gutierrez", HADDON, GUTI, "wrestling", 2.0, ["td", "chain_wrestling", "back_take"],
     "Took Gutierrez down at will across two rounds."),
    ("cody-haddon-chris-gutierrez", HADDON, GUTI, "grappling", 1.5, ["back_take", "gnp", "rnc"],
     "Hurt him from behind with punches and elbows, then finished with a rear-naked choke in R2."),
    ("junior-tafa-quentin-pasley", TAFA, PASLEY, "striking", 1.0, ["power", "counter"],
     "Absorbed Pasley's early takedowns and leg kicks and knocked him out with a left hook in R1."),
    ("michelle-montague-jacqueline-cavalcanti", CAVA, MONT, "striking", 1.0, ["jab", "range", "combinations"],
     "Outstruck Montague at range through R1 and early R2."),
    ("michelle-montague-jacqueline-cavalcanti", MONT, CAVA, "grappling", 2.0, ["clinch", "kimura"],
     "Broke Cavalcanti's arm with a kimura from the clinch in R2."),
    ("john-yannis-malcolm-wellmaker", YANNIS, WELL, "striking", 1.0, ["overhand", "power", "pressure"],
     "Dropped Wellmaker twice in R2 with lefts over the top and outworked him in R3."),
    ("angela-hill-shanelle-dyer", HILL, DYER, "striking", 1.0, ["overhand", "clinch", "power"],
     "Walked through Dyer's range work and won R1-R2 with right hands and clinch work, dropping her in R2."),
    ("roque-conceicao-moreira-junior-nilson-rojas", ROQUE, ROJAS, "wrestling", 1.0, ["td", "control", "gnp"],
     "Controlled R2-R3 from top position after a knockdown, with ground and pound."),
]

REPORTS = {
    "diego-lopes": dict(src=SHERDOG,
        text="Knocked out Charles Oliveira at 0:58 of R1 with a left hook to win the BMF title. Second straight win.",
        add_patterns=["Explodes forward with a 2-3 on an opponent who walks into range"]),
    "charles-oliveira": dict(src=SHERDOG,
        text="Knocked out by Diego Lopes at 0:58 of R1, walking forward square into the same combination that "
             "finished him against Topuria. Taken to hospital for precautionary checks.",
        add_concerns=["Walks straight forward into power punchers; knocked out cold again"]),
    "alex-pereira": dict(src=SHERDOG,
        text="Knocked out Sergei Pavlovich at 2:28 of R2 with a right hand and left hook after being hurt by an "
             "overhand right; won R1 with calf kicks. First heavyweight win.",
        add_patterns=["Calf kicks and jab from range at heavyweight; counter left hook off the break"],
        add_concerns=["Badly hurt by Pavlovich's overhand right in R2"]),
    "sergei-pavlovich": dict(src=SHERDOG,
        text="Knocked out by Alex Pereira at 2:28 of R2 after hurting him with an overhand right; lost R1 to calf "
             "kicks. Taken to hospital for precautionary checks.",
        add_concerns=["Knocked out cold by a counter on the separation after hurting his opponent"]),
    "brandon-moreno": dict(src=SHERDOG,
        text="Beat Charles Johnson 29-28 x3: lost R1 when Johnson scrambled out of his takedowns, then won R2-R3 on "
             "speed and combinations, dropping him in R3.",
        add_patterns=["Switches to boxing when takedowns don't stick; hand speed and pace late"]),
    "charles-johnson": dict(src=SHERDOG,
        text="Lost 29-28 x3 to Brandon Moreno; won R1 by getting up from every takedown and scoring off his back, then "
             "was outstruck and dropped in R2-R3.",
        add_patterns=["Hyperactive get-ups and upkicks/elbows from his back"],
        add_concerns=["Outpaced and dropped on the feet in R3"]),
    "jared-gordon": dict(src=SHERDOG,
        text="Beat King Green 29-27 x3 in their rematch after a round 1 eye poke (Green lost a point); won R2-R3 with a "
             "sweep, back takes and top control.",
        add_patterns=["Grinds out rounds with takedowns and top control against strikers"]),
    "king-green": dict(src=SHERDOG,
        text="Lost 29-27 x3 to Jared Gordon after a point deduction for an eye poke in R1; held down for much of R3. "
             "Second straight loss.",
        add_concerns=["Point deduction for an eye poke (hands-down, open-hand style)", "Held down by Gordon for most of R3"]),
    "damian-pinas": dict(src=SHERDOG,
        text="Knocked out the short-notice Christopher Ewert at 2:31 of R1 with a right hand after body work and knees. "
             "4-0 in the UFC.",
        add_patterns=["Patient start, body shots and knees from the collar tie before the right hand"]),
    "christopher-ewert": dict(src=SHERDOG,
        text="Knocked out by Damian Pinas at 2:31 of R1 in his short-notice UFC debut at light heavyweight after a "
             "competitive start.",
        add_concerns=["Knocked out in R1 again"]),
    "cody-haddon": dict(src=SHERDOG,
        text="Submitted Chris Gutierrez with a rear-naked choke at 1:36 of R2 after taking him down at will and hurting "
             "him with elbows. 3-0 in the UFC.",
        add_patterns=["Chains takedowns, takes the back and finishes with ground strikes and the choke"]),
    "chris-gutierrez": dict(src=SHERDOG,
        text="Submitted by Cody Haddon's rear-naked choke at 1:36 of R2 on short notice after 14 months out; taken down "
             "repeatedly.",
        add_concerns=["No answer to chain wrestling; gave up his back"]),
    "junior-tafa": dict(src=SHERDOG,
        text="Missed weight, then knocked out the unbeaten Quentin Pasley with a left hook and "
             "ground strikes at 3:54 of R1.",
        add_patterns=["Overhand right to left hook combination"],
        add_concerns=["Missed weight for a light heavyweight bout (fought at a 222-lb catchweight)"]),
    "quentin-pasley": dict(src=SHERDOG,
        text="Knocked out by Junior Tafa at 3:54 of R1 in his UFC debut after two early takedowns that he couldn't hold. "
             "First loss (4-1).",
        add_concerns=["Couldn't keep a bigger opponent down; caught by a left hook behind the overhand"]),
    "michelle-montague": dict(src=SHERDOG,
        text="Broke Jacqueline Cavalcanti's arm with a kimura from the clinch at 2:20 of R2 after losing R1 on the feet. "
             "9-0.",
        add_patterns=["Kimura from the clinch; dangerous the moment the fight closes up"],
        add_concerns=["Outstruck at range for a round and a half"]),
    "jacqueline-cavalcanti": dict(src=SHERDOG,
        text="Lost to Michelle Montague by kimura (arm broken) at 2:20 of R2 after winning R1 at range; slipped and was "
             "caught in the clinch.",
        add_patterns=["Sharp jab and combinations at range"],
        add_concerns=["Kimura from the clinch broke her arm"]),
    "john-yannis": dict(src=SHERDOG,
        text="Beat Malcolm Wellmaker by split decision (all three Sherdog scorers 29-28 Yannis), dropping him twice in "
             "R2. Fight of the Night.",
        add_patterns=["Left hand over the top; keeps swinging in R3"],
        add_concerns=["Rocked by a right hook late in R2; cut by his left eye"]),
    "malcolm-wellmaker": dict(src=SHERDOG,
        text="Lost a split decision to John Yannis after winning R1; dropped twice in R2 and tired in R3. Fourth "
             "straight loss.",
        add_concerns=["Hands low; dropped twice by lefts over the top", "Faded in R3"]),
    "angela-hill": dict(src=SHERDOG,
        text="Beat Shanelle Dyer 29-28 x3, winning R1-R2 with overhand rights and clinch work and dropping her in R2.",
        add_patterns=["Walks through range strikers and wins the clinch exchanges"]),
    "shanelle-dyer": dict(src=SHERDOG,
        text="Lost 29-28 x3 to Angela Hill; outlanded her from range but was dropped in R2 and lost the clinch. First "
             "UFC loss.",
        add_concerns=["Dropped by overhand rights; lost the clinch exchanges"]),
    "roque-conceicao-jr": dict(src=SHERDOG,
        text="Beat Nilson Rojas 30-27, 29-27, 29-27 in his UFC debut: dropped in R1, dropped Rojas twice (a knee late in "
             "R1, a left hook in R2) and controlled R2-R3 from top.",
        add_patterns=["Top control and ground and pound after a knockdown"],
        add_concerns=["Dropped by a left hook in R1"]),
    "nilson-rojas": dict(src=SHERDOG,
        text="Lost 30-27, 29-27, 29-27 to Roque Conceicao; won R1 with a knockdown and body-head punching, then was "
             "dropped and held down for two rounds. 0-2 in the UFC.",
        add_patterns=["Body-head punching combinations and left hook"],
        add_concerns=["Held down for two rounds after a knockdown"]),
    "ethyn-ewing": dict(src=MANIA,
        text="Beat Kyler Phillips 29-28, 29-28, 30-27, timing him better each round and bloodying him with combinations "
             "and front kicks in R3.",
        add_patterns=["Finds his range and timing as the fight goes on; front kicks and combinations"]),
    "kyler-phillips": dict(src=MANIA,
        text="Lost 29-28, 29-28, 30-27 to Ethyn Ewing; competitive at range in R1, then outworked and bloodied.",
        add_concerns=["Outpaced on the feet over three rounds"]),
    "chase-hooper": dict(src=MANIA,
        text="No contest against Chris Padilla: his knee to the groin at 1:28 of R1 left Padilla unable to continue.",
        add_concerns=[]),
    "chris-padilla": dict(src=MANIA,
        text="No contest against Chase Hooper after an accidental knee to the groin at 1:28 of R1; taken to hospital "
             "for precautionary checks.",
        add_concerns=[]),
}

REVIEW = """A poor card for everyone. On the 11 bouts that count, the model picked 6 winners at a log loss of 0.746, the market 5 at 0.744 and the blend 5 at 0.765. Over the season the market still leads clearly: 0.590 on 503 priced bouts against the model's 0.641 on the same bouts. AI Picks scored 20 points to the model's 20 on the 11 graded bouts, the same winners throughout (Ewing-Phillips is still waiting on Sherdog, and Hooper-Padilla was a no contest). The season stands at 257 to 241. AI Bets passed, so the bankroll stays $87.34.

The main event went the way the numbers said and the market didn't: Lopes knocked Oliveira out in 58 seconds, as the model had it (69%, against the market's 43%). Fresher body, power against a chin that has gone, and Oliveira walking forward into the same combination that finished him against Topuria. That was the card's one real win for the model's reasons.

The misses were the market's favourites, and the reasons failed, not the judging. Pereira took round 1 with calf kicks, survived Pavlovich's overhand right in round 2 and knocked him out on the break; the size gap never told. Tafa knocked out the unbeaten Pasley after missing weight, Hill beat Dyer with right hands and clinch work at 41, and Gordon beat Green after a point deduction for an eye poke and two rounds of top control. All of these were clear results (no `disputed` or close split here: Yannis-Wellmaker was a split, but all three Sherdog scorers had Yannis). Two of the misses (Pereira, Hill) went against the model's age and wear-and-tear drivers, which favoured the younger fighter who lost; worth watching in the factor tally, though one card proves nothing.

Picking the round helped and hurt in equal measure: the R1 knockout picks on Lopes and Pinas landed exactly, the ones on Pavlovich and Pasley lost everything, and two decision picks (Haddon, Montague) ended in submissions. The KO/TKO re-weight came down again (1.137 to 1.109), and Montague's kimura is the reminder that a clinch wrestler against a range striker can end it in one exchange.

No owner's notes for this card."""


def main():
    f = ROOT / "recaps" / f"{ID}.json"
    doc = json.loads(f.read_text())
    cov = doc["coverage"]
    assert set(STORIES) == set(cov), set(cov) ^ set(STORIES)
    for k, s in STORIES.items():
        c = cov[k]
        srcs = [{"outlet": o["outlet"], "url": o["url"], **({"round_scores": c["round_scores"]} if o["outlet"] == "Sherdog" and c.get("round_scores") else {})}
                for o in c["outlets"]]
        st = {"summary": s["summary"], **({"turning_point": s["turning_point"]} if s.get("turning_point") else {}), "sources": srcs,
              "written": WRITTEN, "verdict": s["verdict"], "checks": s["checks"]}
        if s.get("single_source"):
            st["single_source"] = True
        doc["stories"][k] = st
    assert len(doc["stories"]) == len(cov), (len(doc["stories"]), len(cov))
    f.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")

    fn = ROOT / "fight_notes.json"
    notes = [n for n in json.loads(fn.read_text()) if n.get("date") != DATE]
    for k, a, b, cat, r, sk, nt in NOTES:
        src = "; ".join(dict.fromkeys(o["url"] for o in cov[k]["outlets"]))
        notes.append({"date": DATE, "fighter": a, "opponent": b, "category": cat, "rating": r, "skills": sk, "note": nt, "source": src})
    fn.write_text(json.dumps(notes, ensure_ascii=False, indent=1) + "\n")

    for slug, r in REPORTS.items():
        rf = ROOT / "reports" / f"{slug}.json"
        if not rf.exists():
            print("no report:", slug)
            continue
        raw = rf.read_text()
        rep = json.loads(raw)
        src = r["src"]
        rep["news"] = [n for n in rep.get("news", []) if n.get("date") != DATE] + [{"date": DATE, "text": r["text"], "source": src}]
        for field in ("patterns", "concerns"):
            lines = list(rep.get(field, []))
            lines += [x for x in r.get(f"add_{field}", []) if x not in lines]
            rep[field] = lines
        rep["updated"] = UPDATED
        rf.write_text(json.dumps(rep, ensure_ascii=raw.isascii(), indent=1) + "\n")

    out = Path(__file__).resolve().parents[3] / ".cache" / "recap_review.json"
    out.write_text(json.dumps({"event": EVENT, "date": DATE, "review": REVIEW, "notes_used": False, "written": WRITTEN,
                               "stories": doc["stories"]}, ensure_ascii=False))
    print(len(doc["stories"]), "stories;", len(NOTES), "fight notes;", len(REPORTS), "reports; review ->", out)


if __name__ == "__main__":
    main()
