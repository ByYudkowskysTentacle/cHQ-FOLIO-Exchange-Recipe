"""The chq-academic recipe on FOLIO-Exchange writes exactly the files saved in tests/expected/.

collectionHQ loads these files as they are, so a change to their bytes must be deliberate. Recipe minor and patch
versions must not change output bytes, so `^1.0` keeps passing as 1.x versions are added; a new major version gets
its own folder of expected files.

The saved files were made on the fixed day in conftest.py, when this test replaced the byte-parity check against
folio-chq-extract, and matched that tool's files byte for byte. To change them on purpose, run the feed as below,
copy the new files over the old ones, and say why in the pull request.
"""
import json
from pathlib import Path

import yaml
from folio_exchange.cli import main as fx_main

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ROOT / "tests" / "expected" / "chq-academic"


def write_yaml(path: Path, data: dict) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def only(folder: Path, pattern: str) -> Path:
    found = sorted(folder.rglob(pattern))
    assert len(found) == 1, f"expected one {pattern} under {folder}, found {[str(f) for f in found]}"
    return found[0]


def test_recipe_writes_the_expected_files(tmp_path, folio, monkeypatch):
    monkeypatch.setenv("FOLIO_PASSWORD", "secret")   # what the mock FOLIO accepts
    site = tmp_path / "fx"
    write_yaml(site / "site.yaml", {
        "folio": {"base_url": folio.url, "tenant": "diku", "username": "chq", "page_size": 2},
        "paths": {"recipes": [str(ROOT / "recipes")]},
        "alerts": {"on": "never"},
    })
    write_yaml(site / "feeds" / "chq.yaml", {"uses": "chq-academic@^1.0", "delivery": {"transport": "none"}})
    assert fx_main(["-s", str(site), "run", "chq"]) == 0
    out = site / "out" / "chq"
    report = json.loads(only(out, "run-report.json").read_text(encoding="utf-8"))
    assert report["recipe"] == "chq-academic" and report["status"] == "success"

    expected = sorted(EXPECTED.iterdir())
    assert [p.suffix for p in expected] == [".mrc", ".psv"]
    for saved in expected:
        new = only(out, f"*{saved.suffix}")
        assert new.name == saved.name
        assert new.read_bytes() == saved.read_bytes(), f"{new.name} differs from tests/expected/chq-academic/"

    # Not vacuous: bibs from SRS and generated, and item rows with loan counts.
    assert report["build"]["bibs_written"] >= 2 and report["build"]["items_written"] >= 3
    rows = only(out, "*.psv").read_text(encoding="utf-8").splitlines()
    assert rows[0].startswith("Bib record ID|Item record ID|") and len(rows) == report["build"]["items_written"] + 1
