# tests/test_request_lexicon.py
import json
import unicodedata

import pytest

from panini.lexicon import ROOTS, AmbiguousRoot, UnknownRoot, citation_name, lookup_root
from panini.request import (
    REFERENCE_PATH,
    Request,
    all_requests,
    availability,
    parse_request,
)


def _unavailable(req: Request) -> tuple[str, str]:
    """Why this request is unavailable: (reason, sūtra). Fails if it is available."""
    got = availability(req)
    assert got is not None, f"{req.key} is available"
    return got


def test_lexicon_loads_whole_section() -> None:
    assert len(ROOTS) == 1156 + 161 + 174
    assert "01.0933" not in ROOTS
    assert ROOTS["01.0001"].upadesha == "BU"
    assert ROOTS["01.0001"].meaning == "to be, become"
    assert ROOTS["01.0074"].meaning == "āhvāne rodane ca"
    assert ROOTS["01.0074"].meaning_kind == "traditional"
    assert (
        citation_name(ROOTS["01.0925"].upadesha) == "chad"
    )  # CadiH, read as Cada~ by the vendor script


@pytest.mark.parametrize(
    ("up", "name"),
    [
        ("BU", "bhū"),
        ("paWa~", "paṭh"),
        ("ga\\mx~", "gam"),
        ("smf\\", "smṛ"),
        ("eDa~\\", "edh"),
        ("RI\\Y", "nī"),
        ("qupa\\ca~^z", "pac"),
        ("kradi~", "krand"),
        ("zwana~", "stan"),
        ("zWA\\", "sthā"),
        ("Divi~", "dhinv"),
        ("da\\nSa~", "daṃś"),
        ("df\\Si~r", "dṛś"),
        # a nasal is quoted at the place of the consonant after it: palatal, labial, velar, retroflex
        ("za\\nja~", "sañj"),
        ("zva\\nja~\\", "svañj"),
        ("ra\\nja~^", "rañj"),
        ("ancu~", "añc"),
        ("tunpa~", "tump"),
        ("SranBu~\\", "śrambh"),
        ("vaki~\\", "vaṅk"),
        ("GiRi~\\", "ghiṇṇ"),
        ("kanka~", "kaṅk"),
        ("kanwa~", "kaṇṭ"),
    ],
)  # no bhvādi root is taught with n before a velar or retroflex
def test_citation_name(up, name) -> None:
    assert citation_name(up) == name


def test_lookup_names_codes_and_ambiguity() -> None:
    assert lookup_root("paṭh").code == "01.0381"
    assert lookup_root("01.0074").name == "krand"
    assert lookup_root("smṛ").code == "01.0919"  # featured wins
    with pytest.raises(AmbiguousRoot) as e:
        lookup_root("yam")
    assert "01.0930" in str(e.value)
    assert "01.1031" in str(e.value)
    with pytest.raises(UnknownRoot):
        lookup_root("kṛkṛkṛ")


def test_pada_from_markers() -> None:
    assert [ROOTS[c].pada for c in ("01.0001", "01.0002", "01.1049")] == ["P", "A", "U"]


def test_lookup_variants() -> None:
    assert lookup_root("paṭh").key == "01.0381"
    assert lookup_root(unicodedata.normalize("NFD", "paṭh-")).key == "01.0381"
    assert lookup_root("paṭha~").key == "01.0381"
    with pytest.raises(UnknownRoot) as e:
        lookup_root("zzz")
    assert "bhū" in e.value.available


def test_parse_both_vocabularies() -> None:
    a = parse_request("paṭh", "present imperfective", 3, "sg", "active")
    b = parse_request("paṭh", "laṭ", "prathama", "ekavacana", "parasmaipada")
    assert a == b
    assert a.key == "01.0381|laṭ|P|3|sg"
    assert a.describe()[1] == "3sg present imperfective active"


def test_availability() -> None:
    assert _unavailable(parse_request("paṭh", "laṭ", 3, "sg", "middle"))[1] == "1.3.78"
    assert _unavailable(parse_request("edh", "laṭ", 3, "sg", "active"))[1] == "1.3.12"
    assert availability(parse_request("nī", "laṭ", 3, "sg", "middle")) is None


def test_middle_only_reason_names_the_marker_1312_reads() -> None:
    # 1.3.12 anudāttaṅitaḥ: an unaccented marker vowel (edh) or the marker ṅ (smi, zmi\N)
    edh = _unavailable(parse_request("edh", "laṭ", 3, "sg", "active"))[0]
    smi = _unavailable(parse_request("01.1099", "laṭ", 3, "sg", "active"))
    assert "anudātta" in edh
    assert "ṅ" not in edh
    assert smi[1] == "1.3.12"
    assert "marked ṅ" in smi[0]
    assert "anudātta" not in smi[0]


def test_reference_fixture_matches_available_requests() -> None:
    ref = json.loads(REFERENCE_PATH.read_text())
    avail = [r.key for r in all_requests() if availability(r) is None]
    assert sorted(avail) == sorted(ref)


def test_reference_loads_from_any_working_directory(tmp_path, monkeypatch) -> None:
    from panini.request import load_reference

    monkeypatch.chdir(tmp_path)
    assert len(load_reference()) > 1000


def test_missing_reference_warns(tmp_path, capsys) -> None:
    from panini.request import load_reference

    assert load_reference(tmp_path / "nope.json") == {}
    assert "warning" in capsys.readouterr().err.lower()


@pytest.mark.parametrize(
    ("text", "key"),
    [
        ("gamḷ", "01.1137"),
        ("paṭha", "01.0381"),
        ("ḍupacaṣ", "01.1151"),
        ("Bhū", "01.0001"),
        ("PAṬH", "01.0381"),
    ],
)
def test_lookup_ignores_nasal_sign_and_case(text, key) -> None:
    assert lookup_root(text).key == key


def test_lookup_accepts_tilde_over_vowel() -> None:
    assert lookup_root("paṭhã").key == "01.0381"


def test_out_of_scope_roots_say_why() -> None:
    r = parse_request("01.1092", "laṭ", 3, "sg")  # śru
    assert availability(r) == (
        "śru forms a nu-present (śṛṇoti), deferred to the athematic classes",
        "3.1.74",
    )
    assert (
        _unavailable(parse_request("01.0461", "laṭ", 3, "sg"))[1] == "3.1.28"
    )  # gup → gopāyati


def test_lookup_accepts_plain_ascii_spellings() -> None:
    # every diacritic folds away, as in the explorer's search: ñ → n, ṃ → m, ā → a, dot-below dropped
    assert lookup_root("sanj").code == "01.1142"
    assert lookup_root("stha").code == lookup_root("01.1077").code == "01.1077"
    assert lookup_root("dams").name == "daṃś"
    # an exact spelling still wins over a folded one: pat is pat, not paṭ or pāt
    assert lookup_root("pat").name == "pat"
    with pytest.raises(AmbiguousRoot):
        lookup_root("yam")


# -- slice 1.6: tudādi ------------------------------------------------------


def test_tudadi_roots_are_loaded_with_their_class() -> None:
    assert ROOTS["06.0001"].upadesha == "tu\\da~^"
    assert ROOTS["06.0001"].gana == "tudādi"
    assert ROOTS["01.0001"].gana == "bhvādi"
    assert sum(c.startswith("06.") for c in ROOTS) == 174


def test_cch_reading_applies_to_bhvadi_only() -> None:
    assert ROOTS["01.0244"].upadesha == "ucCI~"
    assert ROOTS["06.0015"].upadesha == "uCI~"
    assert ROOTS["06.0016"].upadesha == "fCa~"


@pytest.mark.parametrize(
    "name", ["uch", "uchī", "uñch", "nud", "śad", "sad", "bhram", "mid"]
)
def test_names_shared_across_classes_are_ambiguous(name) -> None:
    with pytest.raises(AmbiguousRoot):
        lookup_root(name)


def test_tud_by_name() -> None:
    assert lookup_root("tud").code == "06.0001"


def test_vich_is_out_of_scope() -> None:
    req = parse_request("06.0159", "laṭ", 3, "sg", "active")
    assert availability(req) == (
        "vich takes the suffix -āya- (vicchāyati), which this engine doesn't derive yet",
        "3.1.28",
    )


def test_tudadi_shad_takes_middle_endings_by_1360() -> None:
    active = parse_request("06.0164", "laṭ", 3, "sg", "active")
    got = availability(active)
    assert got is not None
    assert got[1] == "1.3.60"
    from panini.engine import derive

    d = derive(parse_request("06.0164", "laṭ", 3, "sg", "middle"))
    step = next(s for s in d.steps if "1.3.60" in s.rule_ids)
    assert "śa follows" in step.note


def test_trut_has_two_present_stems() -> None:
    req = parse_request("06.0102", "laṭ", 3, "sg", "active")
    got = availability(req)
    assert got is not None
    assert got[1] == "3.1.70"
    assert "truṭyati" in got[0]
