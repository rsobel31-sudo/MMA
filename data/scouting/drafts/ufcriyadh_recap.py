"""Card review for UFC Fight Night 295: Adesanya vs. Kopylov (The Venue, Riyadh, 2026-12-05).

What happened in every bout (our own words, from Sherdog's play-by-play and round scoring and the recaps the sweep
collected: MMA Mania, MMA Fighting, LowKick MMA, BJPenn.com, Cageside Press, MMA Junkie through Yahoo), the pre-fight
claims checked against the fights, judged performances for data/scouting/fight_notes.json where two outlets agree, and a
dated note in both fighters' scouting reports. Written Sunday 2026-12-06. No owner's notes for this card; the owner's
September note on Osmanli ("not a real loss") is worked into the review.

Tuchalov-Cutelaba is `disputed`: all three Sherdog scorers had Cutelaba 29-28. Park-Tulio was a split decision that
Sherdog's scorers all had 30-27 Park. The pick'em pre-fight record for Park-Tulio did not attach in the packet (name
spelling "Jun Yong Park"); the pick was Park by decision and it is checked from the locked picks file.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = "2026-12-05-ufc-fight-night-295-adesanya-vs-kopylov"
EVENT, DATE, WRITTEN = "UFC Fight Night 295 - Adesanya vs. Kopylov", "2026-12-05", "2026-12-06"
UPDATED = "2026-12-06T19:30:00+00:00"
SHERDOG = "https://www.sherdog.com/news/news/UFC-Saudi-Arabia-Adesanya-vs-Kopylov-playbyplay-results-round-scoring-203863"
MANIA_IZZY = "https://www.mmamania.com/ufc-results/490369/disheartened-israel-adesanya-reveals-foot-injury-after-ufc-saudi-arabia-loss-i-kept-throwing-it"


def chk(by, claim, tag, favoured, verdict, note):
    return {"by": by, "claim": claim, "tag": tag, "favoured": favoured, "verdict": verdict, "note": note}


KOP, IZZY = "Roman Kopylov", "Israel Adesanya"
GARRY, AMOSOV = "Ian Garry", "Yaroslav Amosov"
RILEY, GSANTOS = "Luke Riley", "Gabriel Santos"
CHOK, DULATOV = "Levan Chokheli", "Islam Dulatov"
MAIRON, AKBAR = "Mairon Santos", "Akbar Abdullaev"
TUCH, CUTE = "Magomed Tuchalov", "Ion Cutelaba"
URAN, GNIZ = "Uran Satybaldiev", "Ivan Gnizditskiy"
HUSS, SOSA = "Abdul Hussein", "Hecher Sosa"
BRENER, REBECKI = "Elves Brener", "Mateusz Rebecki"
DUCLOS, MODE = "Matthieu Letho Duclos", "Modestino Rodrigues"
JAFEL, BRUNO = "Jafel Filho", "Bruno Silva"
ANDRUSCA, OSMANLI = "Pavel Andrusca", "Mehemmedali Osmanli"
PARK, TULIO = "Jun Yong Park", "Marco Tulio"
DANI, BRYCZEK = "Anvarbek Daniyalbekov", "Robert Bryczek"

STORIES = {
    "roman-kopylov-israel-adesanya": dict(
        summary="Adesanya won a quiet first round with inside leg kicks and his jab, but Kopylov wobbled him with a looping "
                "overhand right late in round 2 and finished the round on top with ground and pound. From there Kopylov "
                "walked him down, hurting him repeatedly (one Sherdog scorer had round 4 10-8), and took every round after "
                "the first on all three Sherdog cards. Adesanya said afterwards he broke his foot in round 1 or 2.",
        turning_point="The overhand right that wobbled Adesanya late in round 2.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Kopylov on three days' notice tires over five rounds; Adesanya wins on range", "short_notice", IZZY,
                "failed", "Kopylov was the stronger fighter in rounds 4 and 5; the notice never showed."),
            chk("read", "First five-rounder for Kopylov", "cardio", IZZY, "failed", "He won the championship rounds clearly."),
            chk("read", "Adesanya stopped in his last three losses (against)", "durability", KOP, "mixed",
                "Hurt several times but survived 25 minutes, with a broken foot by his own account."),
            chk("read", "Kopylov's form (against)", "form", KOP, "held", "Third straight win."),
            chk("model", "Fresher body", "wear_and_tear", KOP, "held", "Adesanya slowed and absorbed; Kopylov did not."),
            chk("model", "Power vs chin", "power_vs_chin", KOP, "held", "Kopylov hurt him repeatedly, though no finish."),
            chk("model", "Height", "height", IZZY, "failed", "Range helped only in round 1."),
            chk("model", "Age", "age_curve", KOP, "held", "The 37-year-old faded."),
            chk("model", "Reach", "reach", IZZY, "failed", "Kopylov closed the distance at will from round 2."),
        ]),
    "ian-garry-yaroslav-amosov": dict(
        summary="Amosov took Garry down and rode him through the first two rounds, all three Sherdog scorers giving him both, "
                "but never advanced or threatened a submission. Garry started landing body kicks and knees off the breaks in "
                "round 3, and in round 4 a front kick to the liver folded Amosov; Garry chased him with punches, denied a "
                "takedown and finished him at 3:48.",
        turning_point="The front kick to the liver in round 4.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Amosov's wrestling and control over three rounds; never stopped", "wrestling", AMOSOV, "mixed",
                "He won rounds 1 and 2 with it, then faded and was stopped for the first time."),
            chk("read", "Amosov's wrestling (against)", "wrestling", AMOSOV, "mixed", "Won two rounds, did no damage."),
            chk("read", "Garry's volume at range", "volume", GARRY, "held", "Body kicks and knees broke Amosov down."),
            chk("read", "Amosov's activity", "inactivity", GARRY, "held", "Faded badly after 10 minutes."),
            chk("model", "Wrestling edge", "wrestling_edge", AMOSOV, "mixed", "Takedowns came, control without damage."),
            chk("model", "Height", "height", GARRY, "held", "Kicks from range set up the finish."),
        ]),
    "luke-riley-gabriel-santos": dict(
        summary="Riley out-boxed Santos at range in round 1, but Santos took him down twice in round 2, took his back and "
                "rocked him with a late spinning backfist to win the round. Riley kept it standing in round 3 with a low stance "
                "and stayed busy behind the jab for a 29-28 sweep, then lashed out at the booing crowd.",
        turning_point=None, verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Riley finishes early; Santos's rust shows", "inactivity", RILEY, "failed",
                "Santos had no visible rust: he won round 2 and took Riley down repeatedly."),
            chk("read", "Santos's 22-month layoff", "inactivity", RILEY, "failed", "Santos was sharp and competitive."),
            chk("read", "Riley on short notice (against)", "short_notice", GSANTOS, "untested", "No sign either way."),
            chk("read", "Santos's submissions (against)", "grappling", GSANTOS, "mixed", "He took the back but got nothing."),
            chk("model", "Wrestling edge", "wrestling_edge", GSANTOS, "held", "Santos landed several takedowns."),
            chk("model", "Striking rating", "striking_rating", RILEY, "held", "Riley won the standing exchanges."),
            chk("model", "Overall rating", "overall", RILEY, "held", "Won on the cards."),
            chk("model", "Power vs chin", "power_vs_chin", RILEY, "failed", "No knockdowns; Riley was the one rocked."),
            chk("model", "Wrestling rating", "wrestling_rating", RILEY, "mixed", "Defended late, was taken down early."),
        ]),
    "levan-chokheli-islam-dulatov": dict(
        summary="Chokheli won round 1 and kept chopping at Dulatov's lead leg; Dulatov rallied in round 2, but by round 3 he "
                "was hobbling and switching stances. Chokheli finished on top with elbows after escaping a guillotine and took "
                "a split decision that all three Sherdog scorers gave him 29-28.",
        turning_point="The low kicks that left Dulatov hobbling in round 3.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Dulatov finishes early; Chokheli's stoppage losses came in R1", "power", DULATOV, "failed",
                "Chokheli was never hurt badly and won on leg kicks."),
            chk("read", "Dulatov's power", "power", DULATOV, "failed", "No knockdowns."),
            chk("model", "Power vs chin", "power_vs_chin", DULATOV, "failed", "Chokheli absorbed it."),
        ]),
    "mairon-santos-akbar-abdullaev": dict(
        summary="Abdullaev, in his UFC debut, won round 1 clearly: a knee to the body, a right hand that stunned Santos and "
                "punches on all fours at the bell. Forty-four seconds into round 2, as Abdullaev ducked in behind punches, "
                "Santos caught him with a head kick that knocked him out cold.",
        turning_point="The head kick at 0:44 of round 2.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Abdullaev's early knockouts; Santos rarely stopped", "power", AKBAR, "mixed",
                "Abdullaev nearly finished him in round 1, then was knocked out."),
            chk("read", "Abdullaev's debut", "debut", AKBAR, "mixed", "Dominant for a round, then caught."),
            chk("model", "Striking rating", "striking_rating", AKBAR, "mixed", "Won the exchanges until one kick."),
            chk("model", "Overall rating", "overall", AKBAR, "failed", "Lost."),
            chk("model", "Outside rating", "outside_rating", AKBAR, "failed", "Knocked out at range."),
        ]),
    "magomed-tuchalov-ion-cutelaba": dict(
        summary="A tentative kickboxing match: Tuchalov circled away and landed elbows on the breaks, Cutelaba pressed forward "
                "with punches and kept coming despite a cut by his right eye, then won a late scramble in round 3 to finish on "
                "top. Two judges gave Tuchalov the split decision; all three Sherdog scorers had Cutelaba 29-28.",
        turning_point=None, verdict="right on the cards, wrong on the fight",
        checks=[
            chk("pick", "Cutelaba fades after R1; Tuchalov finishes him in R2", "cardio", TUCH, "failed",
                "Cutelaba was the busier man late and won round 3."),
            chk("read", "Cutelaba's cardio", "cardio", TUCH, "failed", "He did not fade."),
            chk("model", "Fresher body", "wear_and_tear", TUCH, "mixed", "Tuchalov won on two cards, not on the fight."),
            chk("model", "Experience", "experience", CUTE, "held", "Cutelaba managed the fight better on Sherdog's cards."),
            chk("model", "Height", "height", TUCH, "mixed", "Elbows on the break, little else."),
            chk("model", "Outside rating", "outside_rating", CUTE, "held", "Cutelaba out-pressured him."),
            chk("model", "Submission threat", "submission_threat", TUCH, "untested", "No submission attempts."),
        ]),
    "uran-satybaldiev-ivan-gnizditskiy": dict(
        summary="Satybaldiev took Gnizditskiy down and ground-and-pounded through round 1, but in round 2 Gnizditskiy reversed, "
                "mounted him and locked a tight arm-triangle. Satybaldiev escaped twice, came back on top and finished with "
                "elbows and punches at 4:03, some of them near the back of the head, which LowKick and fans criticised.",
        turning_point="Satybaldiev's escape from the arm-triangle in round 2.",
        verdict="right, other reasons",
        checks=[
            chk("pick", "Satybaldiev never stopped; wins over three rounds", "durability", URAN, "mixed",
                "He won, but by finish, after nearly being submitted."),
            chk("read", "Thin data on Gnizditskiy", "thin_data", GNIZ, "held",
                "He was competitive and nearly won, more than the model's 36% suggested."),
            chk("read", "Gnizditskiy's finishing record", "finishing", GNIZ, "mixed", "Came close with the arm-triangle."),
        ]),
    "abdul-hussein-hecher-sosa": dict(
        summary="Sosa won round 1 on the feet, but Hussein turned it with clinch work, elbows and knees and repeated takedowns "
                "in rounds 2 and 3, though he did little from top. A 29-28 sweep, matching all three Sherdog cards.",
        turning_point=None, verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Hussein's early finishes and grappling", "grappling", HUSS, "mixed",
                "Grappling won it; no submission threat."),
            chk("read", "Hussein's form", "form", HUSS, "held", "Won."),
            chk("model", "Overall rating", "overall", HUSS, "held", "Won two of three rounds."),
            chk("model", "Height", "height", SOSA, "held", "Sosa won the range round."),
        ]),
    "elves-brener-mateusz-rebecki": dict(
        summary="Rebecki edged a close first round and took Brener down early in round 2, but Brener scrambled up, took the "
                "back, climbed to mount and dropped elbows; Rebecki turned to all fours and the referee stopped it at 4:01.",
        turning_point="Brener's scramble to the back from under Rebecki's takedown in round 2.",
        verdict="wrong, claim failed",
        checks=[
            chk("pick", "Rebecki's pressure over three rounds; Brener's danger is early submissions", "grappling", REBECKI,
                "failed", "Brener won the scramble and finished with strikes from mount."),
            chk("read", "Rebecki's pressure", "pressure", REBECKI, "mixed", "Won round 1, lost the fight on the mat."),
            chk("read", "Brener's submissions (against)", "grappling", BRENER, "held", "His grappling won it."),
            chk("model", "Striking exchange", "striking_exchange", REBECKI, "untested", "Ended on the ground."),
            chk("model", "Overall rating", "overall", REBECKI, "failed", "Lost."),
            chk("model", "Fresher body", "wear_and_tear", BRENER, "held", "Brener was the stronger man late in round 2."),
        ]),
    "matthieu-letho-duclos-modestino-rodrigues": dict(
        summary="Rodrigues won round 1 with straight punches and a clubbing right hook. Duclos turned it by wrestling: top "
                "control and steady ground and pound in rounds 2 and 3, Rodrigues bleeding underneath and nearly catching a "
                "triangle armbar at the final bell. 29-28 on every card, Sherdog's included.",
        turning_point="Duclos's takedowns from round 2.",
        verdict="right, other reasons",
        checks=[
            chk("pick", "Duclos finishes early; Rodrigues's stoppage loss came in R1", "power", DUCLOS, "failed",
                "Rodrigues won round 1; Duclos won on top control."),
            chk("read", "Duclos's form", "form", DUCLOS, "held", "Won."),
            chk("model", "Overall rating", "overall", DUCLOS, "held", "Won."),
            chk("model", "Wrestling rating", "wrestling_rating", DUCLOS, "held", "Wrestling won rounds 2 and 3."),
            chk("model", "Fresher body", "wear_and_tear", MODE, "failed", "Rodrigues faded."),
            chk("model", "Striking rating", "striking_rating", DUCLOS, "failed", "Rodrigues won the striking."),
        ]),
    "jafel-filho-bruno-silva": dict(
        summary="Silva took Filho down after a few exchanges and pressed with short punches from top, but Filho snaked his legs "
                "into a triangle, briefly switched to an armbar and then finished the choke; Silva tapped at 3:23 of round 1.",
        turning_point=None, verdict="right, for our reasons",
        checks=[
            chk("pick", "Filho's R1 back-takes and submissions; Silva submitted in R1 in June", "grappling", JAFEL, "held",
                "Triangle choke at 3:23 of round 1."),
            chk("read", "Merged records in our data", "thin_data", BRUNO, "failed",
                "The read moved toward Silva; Filho finished him quickly."),
            chk("read", "Jafel Filho's grappling (against)", "grappling", JAFEL, "held", "Won it."),
            chk("model", "Submission threat", "submission_threat", JAFEL, "held", "Submission win."),
            chk("model", "Fresher body", "wear_and_tear", JAFEL, "held", "Won."),
            chk("model", "Overall rating", "overall", JAFEL, "held", "Won."),
            chk("model", "Wrestling rating", "wrestling_rating", JAFEL, "mixed", "Taken down, won from the bottom."),
            chk("model", "Experience", "experience", BRUNO, "failed", "Lost."),
        ]),
    "pavel-andrusca-mehemmedali-osmanli": dict(
        summary="Andrusca chained takedowns from the first minute, but Osmanli dropped him badly with a right hook late in "
                "round 1 and nearly caught an anaconda. Andrusca recovered and ground out rounds 2 and 3 with takedowns, "
                "elbows and clinch work against the fence for a split decision (29-28 Andrusca on all three Sherdog cards).",
        turning_point="Andrusca surviving the round 1 knockdown.",
        verdict="right, for our reasons",
        checks=[
            chk("pick", "Andrusca keeps it standing and wins on the cards", "style", ANDRUSCA, "mixed",
                "Won on the cards, by wrestling rather than standing."),
            chk("read", "Osmanli's thin data", "thin_data", OSMANLI, "held", "Osmanli was far more competitive than unknown."),
            chk("read", "Andrusca's win over Wood", "form", ANDRUSCA, "held", "Won again."),
            chk("model", "Overall rating", "overall", ANDRUSCA, "held", "Won."),
            chk("model", "Wrestling rating", "wrestling_rating", ANDRUSCA, "held", "Takedowns won rounds 2 and 3."),
            chk("model", "Striking rating", "striking_rating", ANDRUSCA, "failed", "Dropped by Osmanli."),
            chk("model", "Wrestling edge", "wrestling_edge", ANDRUSCA, "held", "Repeated takedowns."),
        ]),
    "jun-yong-park-marco-tulio": dict(
        summary="Park pressed Tulio to the fence, took his back for a rear-naked choke attempt in round 1 and controlled most "
                "of the fight; Tulio landed some hard hooks in round 2. In round 3 Park mounted him and rained elbows. One judge "
                "somehow gave it to Tulio; all three Sherdog scorers had Park 30-27.",
        turning_point=None, verdict="right, for our reasons",
        checks=[
            chk("pick", "Park's experience and pace over three rounds", "pace", PARK, "held",
                "Won every round on Sherdog's cards."),
            chk("model", "Overall rating", "overall", PARK, "held", "Won."),
            chk("model", "Wrestling rating", "wrestling_rating", PARK, "held", "Mounted and controlled."),
            chk("model", "Outside rating", "outside_rating", PARK, "mixed", "Won by wrestling, not at range."),
        ]),
    "anvarbek-daniyalbekov-robert-bryczek": dict(
        summary="A short-notice debut won on the ground: Daniyalbekov sprawled on Bryczek's takedown attempts, took his back "
                "and punched him on all fours for long stretches, adding knees, but could not finish. 30-27, 30-27, 30-26.",
        turning_point=None, verdict="right, partly for our reasons",
        checks=[
            chk("pick", "Daniyalbekov knocks him out early", "power", DANI, "failed", "Went the distance."),
            chk("read", "Daniyalbekov's short-notice debut", "short_notice", DANI, "held", "No sign of it hurting him."),
            chk("read", "Bryczek's recent decision losses", "form", DANI, "held", "A fourth decision loss."),
            chk("read", "Bryczek's power (against)", "power", BRYCZEK, "failed", "Never landed anything big."),
            chk("model", "Overall rating", "overall", DANI, "held", "Won every round on two Sherdog cards."),
            chk("model", "Fresher body", "wear_and_tear", DANI, "held", "Pushed the pace all fight."),
            chk("model", "Wrestling rating", "wrestling_rating", DANI, "held", "Won on the mat."),
            chk("model", "Striking rating", "striking_rating", DANI, "held", "Out-landed him."),
            chk("model", "Age", "age_curve", DANI, "held", "The 36-year-old faded."),
        ]),
}

# (bout key, fighter, opponent, category, rating, skills, note): where two outlets agree.
NOTES = [
    ("roman-kopylov-israel-adesanya", KOP, IZZY, "striking", 1.5, ["overhand", "pressure", "body"],
     "Walked Adesanya down from round 2, hurt him repeatedly and won four rounds on every Sherdog card."),
    ("ian-garry-yaroslav-amosov", GARRY, AMOSOV, "striking", 2.0, ["body_kick", "knees", "finishing"],
     "Body kicks and knees off the breaks, then a liver kick and punches for the finish in round 4."),
    ("ian-garry-yaroslav-amosov", AMOSOV, GARRY, "wrestling", 1.0, ["td", "control"],
     "Took Garry down repeatedly in rounds 1-2 but never advanced or did damage."),
    ("luke-riley-gabriel-santos", GSANTOS, RILEY, "wrestling", 1.0, ["td", "back_take"],
     "Took Riley down several times and took his back in round 2."),
    ("luke-riley-gabriel-santos", RILEY, GSANTOS, "striking", 1.0, ["jab", "body", "volume"],
     "Out-boxed him at range with the jab and body punches in rounds 1 and 3."),
    ("levan-chokheli-islam-dulatov", CHOK, DULATOV, "striking", 1.0, ["leg_kicks"],
     "Low kicks left Dulatov hobbling and switching stances by round 3."),
    ("mairon-santos-akbar-abdullaev", MAIRON, AKBAR, "striking", 1.5, ["head_kick", "finishing"],
     "Lost round 1 badly, then knocked Abdullaev out with a head kick 44 seconds into round 2."),
    ("uran-satybaldiev-ivan-gnizditskiy", URAN, GNIZ, "wrestling", 1.0, ["td", "gnp"],
     "Takedowns and ground and pound in both rounds; finished from top after escaping an arm-triangle."),
    ("elves-brener-mateusz-rebecki", BRENER, REBECKI, "grappling", 2.0, ["scramble", "back_take", "mount", "gnp"],
     "Scrambled from under a takedown to the back and mount and finished with strikes."),
    ("matthieu-letho-duclos-modestino-rodrigues", DUCLOS, MODE, "wrestling", 1.5, ["td", "top_control", "gnp"],
     "Took over with takedowns and ground and pound in rounds 2 and 3."),
    ("jafel-filho-bruno-silva", JAFEL, BRUNO, "grappling", 2.0, ["triangle", "guard", "finishing"],
     "Triangle choke from his back in round 1."),
    ("pavel-andrusca-mehemmedali-osmanli", ANDRUSCA, OSMANLI, "wrestling", 1.5, ["td", "chain_wrestling", "clinch"],
     "Chained takedowns all fight; won rounds 2 and 3 with them after being dropped in round 1."),
    ("jun-yong-park-marco-tulio", PARK, TULIO, "wrestling", 1.5, ["td", "back_take", "mount"],
     "Pressed, took the back and mounted Tulio; won every round on Sherdog's cards."),
    ("anvarbek-daniyalbekov-robert-bryczek", DANI, BRYCZEK, "grappling", 1.5, ["sprawl", "back_take", "gnp"],
     "Sprawled on takedowns and punched Bryczek on all fours from the back for long stretches."),
]

REPORTS = {
    "roman-kopylov": dict(src=SHERDOG,
        text="Beat Israel Adesanya by unanimous decision on three days' notice in his first five-rounder: wobbled him late in "
             "R2 and won every round after the first on Sherdog's cards. Third straight win.",
        add_patterns=["Looping overhand right and forward pressure; strong in rounds 4-5 even on short notice"]),
    "israel-adesanya": dict(src=MANIA_IZZY,
        text="Lost a clear unanimous decision to Roman Kopylov, his fifth straight loss; won R1 with leg kicks, then was hurt "
             "repeatedly. Said he broke his foot in R1 or R2.",
        add_concerns=["Five straight losses; hurt repeatedly by a short-notice replacement"]),
    "ian-garry": dict(src=SHERDOG,
        text="Stopped Yaroslav Amosov at 3:48 of R4 with a front kick to the liver and punches after losing R1-R2 to his "
             "wrestling; never let Amosov advance position.",
        add_patterns=["Survives takedowns without damage and breaks wrestlers down with body kicks late"]),
    "yaroslav-amosov": dict(src=SHERDOG,
        text="Stopped for the first time, by Ian Garry in R4, after winning R1-R2 with takedowns he couldn't keep or use.",
        add_concerns=["Faded after 10 minutes; takedowns without damage"]),
    "luke-riley": dict(src=SHERDOG,
        text="Beat Gabriel Santos 29-28 x3; won R1 and R3 boxing at range, lost R2 to takedowns and a spinning backfist.",
        add_concerns=["Taken down repeatedly and rocked by Santos in R2"]),
    "gabriel-santos": dict(src=SHERDOG,
        text="Lost 29-28 x3 to Luke Riley after 22 months out, winning R2 with takedowns, a back take and a spinning backfist.",
        add_patterns=["Takedowns and spinning strikes; showed no rust after a long layoff"]),
    "levan-chokheli": dict(src=SHERDOG,
        text="Beat Islam Dulatov by split decision (29-28 on all three Sherdog cards), chopping his lead leg until he hobbled.",
        add_patterns=["Low kicks that compromise the opponent's stance by R3"]),
    "islam-dulatov": dict(src=SHERDOG,
        text="Lost a split decision to Levan Chokheli; slowed by low kicks, hobbling by R3.",
        add_concerns=["Lead leg taken out by kicks; went three rounds without the early finish"]),
    "mairon-santos": dict(src=SHERDOG,
        text="Knocked out the debuting Akbar Abdullaev with a head kick at 0:44 of R2 after losing R1 badly. 5-0 in the UFC.",
        add_patterns=["Head kick off an opponent's level change; survives bad rounds and finishes"]),
    "akbar-abdullaev": dict(src=SHERDOG,
        text="Knocked out by Mairon Santos's head kick at 0:44 of R2 in his UFC debut after dominating R1.",
        add_concerns=["Ducks low behind punches into head kicks"]),
    "magomed-tuchalov": dict(src=SHERDOG,
        text="Beat Ion Cutelaba by split decision; all three Sherdog scorers had Cutelaba 29-28. Tentative, elbows on breaks.",
        add_concerns=["Lost a scramble and R3 to Cutelaba; low output in a tentative fight"]),
    "ion-cutelaba": dict(src=SHERDOG,
        text="Lost a disputed split decision to Magomed Tuchalov (Sherdog's scorers all had him 29-28); did not fade, won R3.",
        add_patterns=["Kept pressing through three rounds and a cut"]),
    "uran-satybaldiev": dict(src=SHERDOG,
        text="Stopped Ivan Gnizditskiy at 4:03 of R2 with ground and pound after escaping a tight arm-triangle from mount; "
             "some strikes landed near the back of the head.",
        add_concerns=["Reversed and mounted by Gnizditskiy; nearly submitted"]),
    "ivan-gnizditskiy": dict(src=SHERDOG,
        text="Stopped by Uran Satybaldiev at 4:03 of R2 after reversing, mounting him and nearly finishing an arm-triangle.",
        add_patterns=["Scrambles from bottom to mount and arm-triangle"]),
    "abdul-hussein": dict(src=SHERDOG,
        text="Beat Hecher Sosa 29-28 x3: lost R1 on the feet, won R2-R3 with clinch work and takedowns.",
        add_patterns=["Clinch and takedowns to turn a fight he is losing standing"]),
    "hecher-sosa": dict(src=SHERDOG,
        text="Lost 29-28 x3 to Abdul Hussein after winning R1 standing; taken down repeatedly in R2-R3.",
        add_concerns=["Taken down repeatedly by Hussein"]),
    "elves-brener": dict(src=SHERDOG,
        text="Stopped Mateusz Rebecki at 4:01 of R2: scrambled from under a takedown to the back and mount and finished with "
             "punches. Second straight knockout.",
        add_patterns=["Scrambles from bottom to the back and mount; finishes with ground strikes"]),
    "mateusz-rebecki": dict(src=SHERDOG,
        text="Stopped by Elves Brener at 4:01 of R2 after losing a scramble from his own takedown; gave up his back.",
        add_concerns=["Gave up his back in a scramble and was finished from mount"]),
    "matthieu-letho-duclos": dict(src=SHERDOG,
        text="Beat Modestino Rodrigues 29-28 x3: lost R1 standing, won R2-R3 with takedowns and ground and pound.",
        add_patterns=["Wrestles when losing on the feet; heavy top control"]),
    "modestino-rodrigues": dict(src=SHERDOG,
        text="Lost 29-28 x3 to Matthieu Letho Duclos; won R1 with straight punches, was held down in R2-R3 but nearly caught "
             "a triangle armbar at the bell.",
        add_concerns=["Held down for two rounds by a wrestler"]),
    "jafel-filho": dict(src=SHERDOG,
        text="Submitted Bruno Silva with a triangle choke from his back at 3:23 of R1.",
        add_patterns=["Triangle from guard, not just back-takes"]),
    "bruno-gustavo-da-silva": dict(src=SHERDOG,
        text="Submitted by Jafel Filho's triangle at 3:23 of R1 after taking him down; now 1-5 in his last six.",
        add_concerns=["Submitted from top position (triangle)"]),
    "pavel-andrusca": dict(src=SHERDOG,
        text="Beat Mehemmedali Osmanli by split decision (29-28 on all three Sherdog cards); dropped badly in R1, then won "
             "R2-R3 by chaining takedowns. 10-0.",
        add_concerns=["Dropped badly by Osmanli's right hook in R1"]),
    "mehemmedeli-osmanli": dict(src=SHERDOG,
        text="Lost a split decision to Pavel Andrusca; dropped him badly and nearly caught an anaconda in R1, then was out-"
             "wrestled in R2-R3.",
        add_patterns=["Power in the right hook and a dangerous front headlock"]),
    "park-jun-yong": dict(src=SHERDOG,
        text="Beat Marco Tulio by split decision, though all three Sherdog scorers had him 30-27: back take in R1, mount and "
             "elbows in R3. His 10th UFC win.",
        add_patterns=["Pressure to the fence, back takes and mount"]),
    "marco-tulio": dict(src=SHERDOG,
        text="Lost a split decision to Jun Yong Park, outwrestled and mounted for most of three rounds.",
        add_concerns=["Taken down, back taken and mounted by Park"]),
    "anvarbek-daniyalbekov": dict(src=SHERDOG,
        text="Beat Robert Bryczek 30-27, 30-27, 30-26 in his short-notice UFC debut, mostly by punching him from the back on "
             "the mat.",
        add_patterns=["Sprawls and punishes failed takedowns from the back"]),
    "robert-bryczek": dict(src=SHERDOG,
        text="Lost 30-27, 30-27, 30-26 to the debuting Anvarbek Daniyalbekov; his takedown attempts were sprawled on and "
             "punished. Third straight decision loss.",
        add_concerns=["Failed takedowns leave him on all fours"]),
}

REVIEW = """The model had a good card and the market a poor one: the model picked 10 of 14 winners with a log loss of 0.557, against the market's 9 of 14 at 0.688 and the blend's 9 at 0.659. On the season the market still leads clearly: 0.587 on 492 priced bouts against the model's 0.639 on the same bouts. AI Picks scored 24 points to the model's 20, both on 9 winners, and the season stands at 237 to 221. AI Bets passed, so the bankroll stays $87.34.

The card's lesson was the finishes that didn't come. Nine of 14 went to decision, and I had picked R1 knockouts in five of them (Riley, Dulatov, Abdullaev, Duclos, Daniyalbekov), on fighters whose finishes usually come early. Riley, Duclos and Daniyalbekov won anyway, but on points, which cost the method and round points. So the KO/TKO re-weight came down this week (1.177 to 1.137). Before Friday, I'll take "his finishes come early" as a reason for the round, not for the method. A finish pick needs the opponent's durability to support it too.

The main event was the one override, and it failed. I took Adesanya because Kopylov had three days' notice and five rounds to go; Kopylov was the stronger man in rounds 4 and 5 and won every round after the first on Sherdog's cards. The model's case held: a fresher body, power against a chin that has gone. Adesanya says he broke his foot early. Garry turned the co-main on its head: he lost two rounds to Amosov's takedowns, then broke him with body kicks and a liver kick, his first finish since 2023. The model's wrestling edge for Amosov was real but did no damage. Tuchalov-Cutelaba is a disputed decision (all three Sherdog scorers had Cutelaba), so the pick's winner point there was luck, and the claim that Cutelaba fades failed. The clear misses to explain are Mairon Santos's head-kick knockout of Abdullaev after losing round 1 badly, and Brener's scramble from under a takedown to finish Rebecki.

No owner's notes for this card. Your September note on Osmanli, that the disqualification was not a real loss, held up: he dropped Andrusca badly in round 1, nearly caught an anaconda, and lost a split decision to a fighter who is now 10-0. He belongs in the prospect conversation, not on the scrap heap."""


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
