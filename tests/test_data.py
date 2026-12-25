"""The table of claims, the texts and the page agree with each other."""

import csv
import json
import re
from pathlib import Path

import pytest

import youthstartups as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()
STATUS = {"confirmed", "corrected", "updated", "not checked"}


def rows(path):
    with open(ROOT / path, encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_every_claim_is_complete():
    refs = {r["ref"] for r in rows("data/sources.csv")}
    for key, r in C.items():
        assert r["metric"] and r["unit"] and r["source"] and r["period"], key
        assert r["value"] is not None, key
        assert r["check"] in STATUS, key
        assert (r["check"] == "not checked") == (not r["check_url"]), key
        assert not r["ref"] or r["ref"] in refs, key
        if r["low"] is not None:
            assert r["low"] <= r["value"] <= r["high"], key
        if r["unit"] == "%":
            assert -100 <= r["value"] <= 100, key


def test_stored_checks_say_what_the_numbers_say():
    for r in rows("results/checks.csv"):
        if r["reading"].startswith("agrees"):  # within 20%, most far closer
            got = [float(x) for x in re.findall(r"-?[\d.]+", r["worked_out"])]
            want = float(re.search(r"-?[\d.]+", r["reported"])[0])
            assert got[0] == pytest.approx(want, rel=0.2), r["check"]


def test_page_holds_the_same_claims():
    page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    data = json.loads(re.search(r"/\*claims\*/(.*?)/\*end\*/", page, re.S)[1])
    assert [d["id"] for d in data] == list(C)
    assert [d["value"] for d in data] == [r["value"] for r in C.values()]


@pytest.mark.parametrize("name", ["README.md", "docs/survey.md", "docs/methods.md",
                                  "docs/corrections.md"])
def test_links_work(name):
    path = ROOT / name
    text = path.read_text(encoding="utf-8")
    anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
               for h in re.findall(r"^#+ (.+)$", text, re.M)}
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if target.startswith("#"):
            assert target[1:] in anchors, target
        elif "://" not in target:
            assert (path.parent / target.split("#")[0]).exists(), target


def test_survey_has_no_lost_formulas_or_bare_dollars():
    text = (ROOT / "docs" / "survey.md").read_text(encoding="utf-8")
    assert "[IMG]" not in text
    assert not re.search(r"(?<!US)\$", text)


def test_example_in_the_readme(capsys):
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    code = re.search(r"```python\n(.*?)```\s+```text\n(.*?)```", text, re.S)
    exec(code[1], {})
    assert capsys.readouterr().out == code[2]
