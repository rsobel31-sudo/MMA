import json

from mma_predictor import export


def _data():
    fighters = [
        {"name": "Roster Champ", "elo": 2000.0, "weight_class_source": "ufc-roster", "history": [1, 2]},
        {"name": "Regional Ace", "elo": 1900.0, "weight_class_source": "sherdog", "history": [3], "wins": 9},
        {"name": "Booked Debut", "elo": 1500.0, "weight_class_source": "sherdog", "history": []},
        {"name": "Local Hope", "elo": 1400.0, "weight_class_source": "sherdog", "wins": 2},
    ]
    return {"meta": {}, "fighters": fighters,
            "upcoming": {"events": [{"bouts": [{"a": "Roster Champ", "b": "Booked Debut"}]}]}}


def test_summary_fighters_move_to_their_own_files_and_load_merges_them(tmp_path, monkeypatch):
    monkeypatch.setattr(export, "FIGHTER_SHARD_BYTES", 60)  # one fighter per file
    out = tmp_path / "data.json"
    (tmp_path / "fighters-9.json").write_text("[]")  # a stale shard from an earlier export
    export.write(_data(), out)
    d = json.loads(out.read_text())
    assert [f["name"] for f in d["fighters"]] == ["Roster Champ", "Booked Debut"]
    n = d["meta"]["fighter_shards"]
    assert n == 2 and sorted(p.name for p in tmp_path.glob("fighters-*.json")) == ["fighters-0.json", "fighters-1.json"]
    merged = export.load(out)
    assert [f["name"] for f in merged["fighters"]] == ["Roster Champ", "Regional Ace", "Booked Debut", "Local Hope"]
    assert all(f.get("summary") for f in merged["fighters"] if f["name"] in ("Regional Ace", "Local Hope"))


def test_load_reads_a_data_json_without_shards(tmp_path):
    out = tmp_path / "data.json"
    out.write_text(json.dumps({"meta": {}, "fighters": [{"name": "A", "elo": 1}]}))
    assert export.load(out)["fighters"] == [{"name": "A", "elo": 1}]
