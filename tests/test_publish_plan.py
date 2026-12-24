from mma_predictor import publish_plan as PP


def _app(tmp_path):
    app = tmp_path / "app"
    app.mkdir()
    for n, size in {"engine.js": 10, "data.json": 30, "fighters-0.json": 40, "fighters-1.json": 40,
                    "prospects.json": 20, "profiles-0.json": 50, "profiles-1.json": 50}.items():
        (app / n).write_bytes(b"x" * size)
    return app


def test_batches_stay_under_the_cap_with_data_and_fighters_first(tmp_path, monkeypatch):
    app = _app(tmp_path)
    monkeypatch.setattr(PP, "BATCH_BYTES", 130)
    batches = PP.plan(app)
    assert list(batches[0]) == ["engine.js", "data.json", "fighters-0.json", "fighters-1.json"]
    assert [n for b in batches for n in b] == PP.page_files(app)
    assert all(sum((app / n).stat().st_size for n in b) <= 130 for b in batches)
    assert batches[0]["data.json"] == "app/data.json"


def test_published_listing_keeps_only_changed_files_and_data_with_its_shards(tmp_path):
    app = _app(tmp_path)
    live = {p.name: p.stat().st_size for p in app.iterdir()}
    assert PP.plan(app, live) == []
    live["fighters-1.json"] = 1
    live["profiles-0.json"] = 1
    names = [n for b in PP.plan(app, live) for n in b]
    assert names == ["data.json", "fighters-0.json", "fighters-1.json", "profiles-0.json"]
