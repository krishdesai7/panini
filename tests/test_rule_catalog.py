import json

import pytest
from typer.testing import CliRunner

from panini.cli import app
from panini.rule_catalog import _example, build_catalog


def test_catalog_keeps_a_definition_distinct_from_its_worked_example() -> None:
    catalog = build_catalog()
    definition = catalog["rules"]["1.1.1"]
    (example,) = definition["examples"]

    assert definition["kind"] == "definition"
    assert not definition["engine"]["registered_operation"]
    assert example["step"]["rule_ids"] == ["6.1.90"]
    assert example["request"]["key"] == "01.1086|laṅ|P|3|sg"
    assert example["result"] == "ārcchat"
    assert "6.1.90" in catalog["rules"]
    assert "1.1.3" in definition["related"]
    assert "1.1.3" in catalog["rules"]


def test_operation_article_includes_its_scope_and_engine_evidence() -> None:
    article = build_catalog("7.3.84")["rules"]["7.3.84"]
    (example,) = article["examples"]

    assert article["engine"]["registered_operation"]
    assert "1.1.5" in article["engine"]["blocked_by"]
    assert "sārvadhātuka" in article["engine"]["scope"]
    assert example["step"]["before"][0]["iast"] == "bhū"
    assert example["step"]["after"][0]["iast"] == "bho"
    assert example["result"] == "bhavati"


def test_tudadi_articles_show_why_the_root_vowel_keeps_its_grade() -> None:
    rules = build_catalog()["rules"]
    assert "3.1.68" in rules["3.1.77"]["engine"]["blocks"]
    assert "7.3.86" in rules["1.1.5"]["engine"]["blocks"]
    (marker,) = rules["1.2.4"]["examples"]
    blocking = rules["1.1.5"]["examples"][0]
    assert marker["request"]["key"] == blocking["request"]["key"]
    assert marker["step_number"] < blocking["step_number"]
    assert blocking["step"]["before"] == blocking["step"]["after"]
    assert blocking["result"] == "tudati"


def test_divadi_articles_show_suffix_insertion_and_vowel_lengthening() -> None:
    rules = build_catalog()["rules"]
    suffix = rules["3.1.69"]
    (insertion,) = suffix["examples"]
    lengthening, _ = rules["8.2.77"]["examples"]
    assert "3.1.68" in suffix["engine"]["blocks"]
    assert insertion["request"]["key"] == lengthening["request"]["key"]
    assert insertion["step_number"] < lengthening["step_number"]
    assert [term["iast"] for term in lengthening["step"]["before"]] == [
        "div",
        "ya",
        "ti",
    ]
    assert [term["iast"] for term in lengthening["step"]["after"]] == [
        "dīv",
        "ya",
        "ti",
    ]
    assert lengthening["result"] == "dīvyati"


def test_substitution_article_shows_the_effect_of_both_inherited_markers() -> None:
    article = build_catalog()["rules"].get("1.1.56")
    assert article is not None
    present, imperfect = article["examples"]
    assert present["step_rule"] == "3.4.79"
    assert present["result"] == "edhate"
    assert present["step"]["before"][-1]["iast"] == "ta"
    assert present["step"]["after"][-1]["iast"] == "te"
    assert imperfect["step_rule"] == "3.4.100"
    assert imperfect["result"] == "abhavat"
    assert imperfect["step"]["before"][-1]["iast"] == "ti"
    assert imperfect["step"]["after"][-1]["iast"] == "t"


def test_samprasarana_articles_show_vocalization_and_merger_in_order() -> None:
    rules = build_catalog()["rules"]
    vocalization = rules.get("6.1.16")
    assert vocalization is not None
    first, divadi_first = vocalization["examples"]
    second, divadi_second = rules["6.1.108"]["examples"]
    assert first["request"]["key"] == second["request"]["key"]
    assert first["step_number"] < second["step_number"]
    assert first["step"]["before"][0]["iast"] == "prach"
    assert first["step"]["after"][0]["iast"] == "pṛach"
    assert second["step"]["before"][0]["iast"] == "pṛatch"
    assert second["step"]["after"][0]["iast"] == "pṛtch"
    assert second["result"] == "pṛcchati"
    assert divadi_first["request"]["key"] == divadi_second["request"]["key"]
    assert divadi_first["step_number"] < divadi_second["step_number"]
    assert divadi_first["step"]["after"][0]["iast"] == "viadh"
    assert divadi_second["step"]["after"][0]["iast"] == "vidh"


def test_export_rejects_an_example_without_its_selected_step() -> None:
    with pytest.raises(
        ValueError, match=r"6\.1\.90\): expected one matching step, found 0"
    ):
        _example(
            "1.1.1",
            request={"root": "01.0001", "tense": "laṭ", "person": 3, "number": "sg"},
            step_rule="6.1.90",
            note="",
        )


def test_rules_cli_exports_a_single_article() -> None:
    runner = CliRunner()
    result = runner.invoke(app, ["rules", "1.1.1"])
    assert result.exit_code == 0
    catalog = json.loads(result.stdout)
    assert catalog["schema_version"] == 1
    assert list(catalog["rules"]) == ["1.1.1"]

    result = runner.invoke(app, ["rules", "1.1.71"])
    assert result.exit_code == 2
    assert "no rule article for 1.1.71" in result.stderr
