"""Build and verify CP48 candidates twice before replacing published artifacts."""
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FILES = ("candidate.json", "matrix.csv", "report.json")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify(folder):
    data = read(folder / "candidate.json")
    manifest = read(HERE / "source-manifest.json")
    assert data["L1"] == read(HERE / "baseline.json")
    assert data["L1"]["source"] == dict(manifest["baseline"], ref=manifest["ref"])
    sources = manifest["sources"]
    cps = {s["cp"] for s in sources}
    assert len(cps) == 33
    for source, item in zip(sources, data["dispositions"], strict=True):
        assert item["cp"] == source["cp"]
        assert item["original"] == read(HERE.parent / source["path"])

    roster = {r["id"]: r["name"] for r in data["L1"]["db"]["characters"]}
    cells = {}
    for row in data["L2"]:
        i = row["id"]
        assert row["name"] == roster[i] and row["traits"]
        for trait in row["traits"]:
            key = (i, trait["dimension"], trait["tag"])
            assert key not in cells and trait["characterId"] == i
            value = trait["baselineValue"]
            for edit in trait["history"]:
                assert edit["cp"] in cps and edit["path"] and edit["old"] == value
                value = edit["value"]
            assert value == trait["candidateValue"]
            cells[key] = trait

    details = {d["detailId"]: d for d in data["L3"]}
    for d in details.values():
        assert d["sourceCP"] in cps and d["sourcePath"]
        if "supersededBy" in d:
            assert details[d["supersededBy"]]["supersedes"] == d["detailId"]
    for intent in data["L4"]:
        assert intent["status"] == "pending_mapping" and intent["cp"] in cps
        assert intent["path"] and intent["record"] is not None
    for evidence in data["L5"]:
        assert evidence["status"] == "pending_mapping" and evidence["detailRefs"]
        for ref in evidence["detailRefs"]:
            assert not details[ref].get("supersededBy")
            for field in ("characterId", "crewIds", "sourceCP"):
                assert evidence[field] == details[ref][field]

    with (folder / "matrix.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            i = int(row["id"])
            trait = cells.pop((i, row["dimension"], row["tag"]))
            assert row["name"] == roster[i] and row["state"] == trait["state"]
            for field in ("baseline", "candidate"):
                value = trait[field + "Value"]
                assert row[field] == ("" if value is None else str(value))
            assert row["source_cp"] == ",".join(str(h["cp"]) for h in trait["history"])
    assert not cells
    assert read(folder / "report.json") == read(HERE / "validation-report.json"), "CP48B regression"


def main():
    if not __debug__:
        raise SystemExit("Run without -O or PYTHONOPTIMIZE to enable integrity checks")
    with tempfile.TemporaryDirectory() as tmp:
        runs = [Path(tmp) / seed for seed in ("1", "2")]
        for folder in runs:
            for script in ("migrate.py", "test_migration.py"):
                subprocess.run([sys.executable, "-X", "utf8", HERE / script, "--out", folder],
                               env=dict(os.environ, PYTHONHASHSEED=folder.name), check=True)
            verify(folder)
        for name in FILES:
            if (runs[0] / name).read_bytes() != (runs[1] / name).read_bytes():
                raise SystemExit(f"Non-reproducible output: {name}")
        for name in FILES:
            content = (runs[0] / name).read_bytes()
            (HERE / name).write_bytes(content)
            print(hashlib.sha256(content).hexdigest(), name)


if __name__ == "__main__":
    main()
