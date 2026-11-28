"""Divādi stem formation and its interaction with the existing thematic rules."""

import pytest

from panini.engine import derive
from panini.lexicon import FEATURED, ROOTS, lookup_root
from panini.request import availability, parse_request


def test_divadi_lexicon() -> None:
    root = lookup_root("div")
    assert root.code == "04.0001"
    assert root.gana == "divādi"
    assert root.upadesha == "divu~"
    assert sum(code.startswith("04.") for code in ROOTS) == 161
    assert ROOTS["04.0025"].name == "jṝ"


def test_divadi_showcase_roots_have_english_glosses() -> None:
    roots = [ROOTS[code] for code in FEATURED if code.startswith("04.")]
    assert [root.name for root in roots] == [
        "div",
        "jṝ",
        "cho",
        "jan",
        "rañj",
        "vyadh",
        "klam",
        "mid",
    ]
    assert all(root.meaning_kind == "english" for root in roots)


def test_div_trace() -> None:
    d = derive(parse_request("div", "laṭ", 3, "sg"))
    assert d.result == "dīvyati"
    ids = [rule_id for step in d.steps for rule_id in step.rule_ids]
    assert ids.index("3.1.69") < ids.index("1.1.5") < ids.index("8.2.77")
    assert "3.1.68" not in ids
    assert "7.3.86" not in ids
    assert any(
        [term.iast() for term in step.after] == ["div", "ya", "ti"]
        for step in d.steps
        if "1.3.9" in step.rule_ids
    )
    lengthening = next(step for step in d.steps if "8.2.77" in step.rule_ids)
    assert [term.iast() for term in lengthening.after] == ["dīv", "ya", "ti"]
    assert lengthening.note is not None
    assert "[[i → ī]]" in lengthening.note
    assert "[[v]]" in lengthening.note
    assert "[[y]]" in lengthening.note
    assert lengthening.history is not None
    assert "Ṛgveda 10.34.13" in lengthening.history


def test_ranj_voice_step_cites_its_actual_marker() -> None:
    d = derive(parse_request("04.0063", "laṭ", 3, "sg", "middle"))
    step = next(step for step in d.steps if "1.3.72" in step.rule_ids)
    assert step.note is not None
    assert "{falling-pitched|svarita}" in step.note
    assert "marked ñ" not in step.note


@pytest.mark.parametrize(
    ("code", "tense", "voice", "expected", "rule_ids"),
    [
        ("04.0001", "laṅ", "active", "adīvyat", ("3.1.69", "6.4.71", "8.2.77")),
        ("04.0002", "laṭ", "active", "sīvyati", ("6.1.64", "8.2.77")),
        ("04.0004", "laṭ", "active", "ṣṭhīvyati", ("6.1.64.1", "7.3.75")),
        ("04.0025", "laṭ", "active", "jīryati", ("7.1.100", "8.2.77")),
        ("04.0040", "laṭ", "active", "śyati", ("7.3.71",)),
        ("04.0041", "laṅ", "active", "acchyat", ("6.1.73", "7.3.71")),
        ("04.0044", "laṭ", "middle", "jāyate", ("7.3.79",)),
        ("04.0061", "laṭ", "middle", "śucyate", ("1.3.72",)),
        ("04.0063", "laṭ", "middle", "rajyate", ("6.4.24",)),
        ("04.0078", "laṭ", "active", "vidhyati", ("6.1.16", "6.1.108")),
        ("04.0098", "laṭ", "active", "śāmyati", ("7.3.74",)),
        ("04.0128", "laṭ", "active", "kṣamyati", ("3.1.69",)),
        ("04.0158", "laṭ", "active", "medyati", ("7.3.82",)),
    ],
)
def test_divadi_stem_rules(code, tense, voice, expected, rule_ids) -> None:
    d = derive(parse_request(code, tense, 3, "sg", voice))
    assert d.result == expected
    ids = [rule_id for step in d.steps for rule_id in step.rule_ids]
    assert all(rule_id in ids for rule_id in rule_ids)
    assert [ids.index(rule_id) for rule_id in rule_ids] == sorted(
        ids.index(rule_id) for rule_id in rule_ids
    )


@pytest.mark.parametrize(
    ("code", "preferred", "alternative", "rule_id"),
    [
        ("04.0011", "trasyati", "trasati", "3.1.70"),
        ("04.0102", "bhrāmyati", "bhramati", "3.1.70"),
        ("04.0104", "klāmyati", "klāmati", "3.1.70"),
        ("04.0107", "yasyati", "yasati", "3.1.71"),
    ],
)
def test_optional_syan(code, preferred, alternative, rule_id) -> None:
    d = derive(parse_request(code, "laṭ", 3, "sg"))
    assert (d.result, d.alternatives) == (preferred, (alternative,))
    step = next(step for step in d.steps if rule_id in step.rule_ids)
    assert step.alternatives == (alternative,)
    assert not any("3.1.69" in step.rule_ids for step in d.steps)


def test_jan_is_middle_only() -> None:
    assert availability(parse_request("04.0044", "laṭ", 3, "sg")) is not None
