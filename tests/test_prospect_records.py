from datetime import date

from mma_predictor.prospects import verify


def _sherdog(wins):
    return {"dob": "2002-01-01", "bouts": [{"date": f"2025-0{i + 1}-01", "result": "win", "event": "LFA 200"} for i in range(wins)]}


def test_no_fight_matrix_record_is_not_a_disagreement():
    row = {"name": "X", "division": "Bantamweight", "wins": 0, "losses": 0, "draws": 0}
    v = verify(row, {}, _sherdog(6), date(2027, 1, 1))
    assert not any("disagree" in i for i in v["issues"]), v["issues"]


def test_a_real_mismatch_still_counts():
    row = {"name": "X", "division": "Bantamweight", "wins": 11, "losses": 2, "draws": 0, "last_fight": "2026-12-01"}
    v = verify(row, {}, _sherdog(6), date(2027, 1, 1))
    assert any("records disagree" in i for i in v["issues"])


def test_same_sherdog_id_is_one_person():
    from mma_predictor.prospects import person_keys

    cands = [{"name": "Douglas Lapa", "sherdog": {"url": "https://www.sherdog.com/fighter/Douglas-Lapa-374446"}},
             {"name": "Douglas da Lapa", "sherdog": {"url": "https://www.sherdog.com/fighter/Douglas-da-Lapa-374446"}}]
    key = person_keys({}, cands)
    assert key("Douglas Lapa") == key("Douglas da Lapa")
