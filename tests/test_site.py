# tests/test_site.py
import json
import re
import shutil
import subprocess
import threading
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

from panini.cache import DerivationCache
from panini.lexicon import FEATURED, ROOTS
from panini.site.build import (
    build_site,
    page_html,
    root_derivations,
    root_entries,
    site_data,
)
from panini.site.serve import make_server
lazy from panini.derivation import Derivation


def _embedded_data(html: str) -> dict[str, Any]:
    """The JSON the page carries in its data script tag."""
    m = re.search(
        r'<script type="application/json" id="data">(.*?)</script>', html, re.DOTALL
    )
    assert m is not None, "no data script in the page"
    return json.loads(m.group(1))


def test_site_data_covers_everything() -> None:
    d = site_data(FEATURED, embed_all_roots=False)
    assert len(d["roots"]) == len(FEATURED)
    assert len(d["derivations"]) == len(FEATURED) * 36
    assert d["derivations"]["01.0002|laṭ|P|3|sg"]["status"] == "unavailable"


def test_static_site_embeds_featured_only() -> None:
    d = site_data(FEATURED, embed_all_roots=False)
    assert [r["key"] for r in d["roots"]] == list(FEATURED)
    assert "01.0074|laṭ|P|3|sg" not in d["derivations"]


def test_root_entries_cover_every_root_and_say_why_one_is_unavailable() -> None:
    entries = {e["key"]: e for e in root_entries()}
    assert len(entries) == len(ROOTS)
    assert entries["01.1092"]["unavailable"]
    assert entries["01.0001"]["unavailable"] is None
    assert entries["01.0991"]["pada"] == "A"  # śad, by 1.3.60
    assert {
        "name",
        "upadesha_iast",
        "meaning",
        "meaning_kind",
        "gana",
        "class_label",
    } <= set(entries["01.0001"])


def test_api_root_and_404() -> None:
    srv = make_server(port=0, style_dir=Path("/nonexistent"))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    try:
        d = json.load(urlopen(base + "/api/root/01.0074"))["derivations"]
        assert d["01.0074|laṭ|P|3|sg"]["result"] == "krandati"
        assert (
            json.load(urlopen(base + "/api/root/01.1092"))["derivations"][
                "01.1092|laṭ|P|3|sg"
            ]["status"]
            == "unavailable"
        )
        with pytest.raises(HTTPError) as e:
            urlopen(base + "/api/root/99.9999")
        assert e.value.code == 404
        assert "error" in json.load(e.value)
        head = urlopen(Request(base + "/", method="HEAD"))
        assert head.status == 200
        assert int(head.headers["Content-Length"]) > 0
        assert head.read() == b""
        page = urlopen(base + "/").read().decode()
        data = _embedded_data(page)
        assert data["source"] == "server"
        assert len(data["roots"]) == len(ROOTS)
        assert data["derivations"] == {}
        assert data["rule_pages"]["7.3.84"] == "rules/7.3.84.html"
        index = urlopen(base + "/rules/").read().decode()
        assert 'href="1.1.1.html"' in index
        article = urlopen(base + "/rules/1.1.1.html").read().decode()
        assert 'href="../#01.1086/la%E1%B9%85/P/3/sg/23"' in article
        supplement = urlopen(base + "/rules/7.1.59.1.html").read().decode()
        assert 'href="../#06.0031/la%E1%B9%AD/P/3/sg/22"' in supplement
        assert (
            urlopen(base + "/rules/style.css").headers.get_content_type() == "text/css"
        )
        assert (
            urlopen(base + "/rules/tooltip.js").headers.get_content_type()
            == "text/javascript"
        )
        with pytest.raises(HTTPError) as e:
            urlopen(base + "/rules/1.1.71.html")
        assert e.value.code == 404
    finally:
        srv.shutdown()
        srv.server_close()


def test_page_html_has_no_external_urls() -> None:
    html = page_html(
        {**site_data([], embed_all_roots=True), "source": "server"},
        Path("/nonexistent"),
    )
    assert not set(re.findall(r"https?://[^\s\"')]+", html)) - {
        "http://www.w3.org/2000/svg"
    }


def test_build_without_optional_fonts(tmp_path, capsys) -> None:
    out = build_site(tmp_path / "p.html", style_dir=tmp_path / "nope")
    html = out.read_text()
    assert "warning" in capsys.readouterr().err.lower()
    iast_face = re.search(
        r'@font-face\s*{\s*font-family:\s*"Panini IAST";[^}]*'
        r'url\("data:font/woff2;base64,d09GMg[A-Za-z0-9+/=]*"\)[^}]*}',
        html,
    )
    assert iast_face is not None, "the offline explorer must embed its IAST webfont"
    rules_css = (tmp_path / "rules" / "style.css").read_text()
    assert iast_face[0] in rules_css
    data = _embedded_data(html)
    assert data["derivations"]["01.0381|laṭ|P|3|sg"]["result"] == "paṭhati"
    urls = set(re.findall(r"https?://[^\s\"')]+", html)) - {
        "http://www.w3.org/2000/svg"
    }  # SVG namespace, not a fetch
    assert not urls
    assert 'href="rules/index.html"' in html
    index = (tmp_path / "rules" / "index.html").read_text()
    assert (
        '<span class="rule-name"><span lang="sa-Latn">vṛddhir ādaic</span></span>'
        in index
    )
    assert (
        'class="rule-open" href="1.1.1.html" aria-label="Open 1.1.1 vṛddhir ādaic"'
        in index
    )
    assert 'data-tip="vṛddhi">lengthened grade</span>' in index
    assert 'data-tip-kind="iast" data-tip="aic">long diphthongs</span>' in index
    assert '<script defer src="tooltip.js"></script>' in index
    definition = (tmp_path / "rules" / "1.1.1.html").read_text()
    assert 'data-tip="1.1.71 ādir antyena sahetā' in definition
    assert 'href="1.1.71.html"' not in definition
    assert (
        'iko guṇavṛddhī</span></a><p class="rule-reference-note">Which vowel'
        in definition
    )
    assert 'data-tip="vṛddhi">lengthened-grade</span> vowel' in definition
    article = (tmp_path / "rules" / "7.3.84.html").read_text()
    assert 'href="../p.html#01.0001/la%E1%B9%AD/P/3/sg/19"' in article
    assert '<span lang="sa-Latn">bhū + a + ti</span>' in article
    assert '<span lang="sa-Latn">bho + a + ti</span>' in article
    assert 'href="1.1.2.html"' in article
    assert 'href="1.1.3.html"' in article
    assert '<h3><span lang="sa-Latn">bhavati</span></h3>' in article
    assert 'data-tip-kind="iast" data-tip="ik">close syllabic</span>' in article
    assert 'possible in <span lang="sa-Latn">bhavati</span>.' in article
    assert 'data-tip="laṭ">present imperfective</span>' in article
    assert 'data-tip="laṅ">past imperfective</span>' in article
    assert '<a href="#source-3">Kiparsky, §3.4.1</a>' in article
    assert (
        '<li id="source-3"><a href="https://web.stanford.edu/~kiparsky/Papers/hyderabad.pdf">'
        in article
    )
    nasal = (tmp_path / "rules" / "7.1.59.html").read_text()
    assert 'href="7.1.59.1.html"' in nasal
    assert 'href="../p.html#06.0166/la%E1%B9%AD/P/3/sg/21"' in nasal
    supplement = (tmp_path / "rules" / "7.1.59.1.html").read_text()
    assert '<h3><span lang="sa-Latn">tṛmphati</span></h3>' in supplement
    assert 'class="trace-link"' not in supplement
    inheritance = (tmp_path / "rules" / "1.1.56.html").read_text()
    assert 'href="3.4.79.html"' in inheritance
    assert 'href="3.4.100.html"' in inheritance
    assert 'href="../p.html#01.0002/la%E1%B9%AD/%C4%80/3/sg/12"' in inheritance
    assert 'href="../p.html#01.0001/la%E1%B9%85/P/3/sg/12"' in inheritance
    final_sound = (tmp_path / "rules" / "1.1.53.html").read_text()
    assert 'href="7.4.28.html"' in final_sound
    assert 'href="6.4.77.html"' in final_sound
    assert 'href="../p.html#06.0139/la%E1%B9%AD/%C4%80/3/sg/22"' in final_sound
    assert 'href="../p.html#06.0139/la%E1%B9%AD/%C4%80/3/sg/24"' in final_sound
    assert (tmp_path / "rules" / "style.css").is_file()
    assert (tmp_path / "rules" / "theme.js").is_file()


def test_one_failing_derivation_does_not_abort(monkeypatch, tmp_path) -> None:
    import panini.site.build as b

    real = b.derive

    def flaky(req, **kw) -> Derivation:
        if req.key == "01.1137|laṭ|P|3|sg":
            raise RuntimeError("boom")
        return real(req, **kw)

    monkeypatch.setattr(b, "derive", flaky)
    monkeypatch.setattr(
        b, "DISK_CACHE", DerivationCache(tmp_path)
    )  # an empty cache, so derive runs
    root_derivations.cache_clear()
    try:
        assert root_derivations("01.1137")["01.1137|laṭ|P|3|sg"]["status"] == "error"
    finally:
        root_derivations.cache_clear()


APP_JS = Path(__file__).parent.parent / "src/panini/site/app.js"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
@pytest.mark.parametrize(
    ("hash_", "expected"),
    [
        ("#paṭh/laṭ/P/3/sg", {"root": "paṭh", "key": "paṭh|laṭ|P|3|sg"}),
        (
            "#pa%E1%B9%ADh/la%E1%B9%AD/P/3/sg",
            {"root": "paṭh", "key": "paṭh|laṭ|P|3|sg"},
        ),
        (
            "#pa%E1%B9%ADh/la%E1%B9%AD/P/3/sg/19",
            {"root": "paṭh", "key": "paṭh|laṭ|P|3|sg"},
        ),
        ("#edh", {"root": "edh", "key": None}),
        ("#xyz/laṭ/P/9/sg", {"root": "bhū", "key": None}),
        ("#bhū/laṭ/P/9/sg", {"root": "bhū", "key": None}),
        ("", {"root": "bhū", "key": None}),
        ("#%E0%A4", {"root": "bhū", "key": None}),
    ],
)
def test_parse_hash_falls_back_safely(hash_, expected) -> None:
    data = {
        "roots": [{"key": "bhū"}, {"key": "paṭh"}, {"key": "edh"}],
        "derivations": {"paṭh|laṭ|P|3|sg": {}, "bhū|laṭ|P|3|sg": {}},
    }
    script = (
        f"const {{parseHash}} = require({json.dumps(str(APP_JS.resolve()))});"
        f"console.log(JSON.stringify(parseHash({json.dumps(hash_)}, {json.dumps(data)})))"
    )
    out = subprocess.run(
        ["node", "-e", script], capture_output=True, text=True, check=True
    ).stdout
    assert json.loads(out) == expected


def test_site_data_carries_sutra_texts_and_plain_class_labels() -> None:
    d = site_data(FEATURED, embed_all_roots=False)
    assert d["sutras"]["1.3.78"]["text"] == "śeṣāt kartari parasmaipadam"
    assert "9.9.1" not in d["sutras"]  # toy rules stay out
    bhu = next(r for r in d["roots"] if r["key"] == "01.0001")
    assert bhu["class_label"] == "class 1 · thematic, full grade"
    assert bhu["upadesha_iast"] == "bhū"
    assert (
        next(r for r in d["roots"] if r["key"] == "01.0381")["upadesha_iast"] == "paṭhã"
    )


def _node(expr: str):
    script = f"const app = require({json.dumps(str(APP_JS.resolve()))}); console.log(JSON.stringify({expr}))"
    return json.loads(
        subprocess.run(
            ["node", "-e", script], capture_output=True, text=True, check=True
        ).stdout
    )


SUTRAS = {
    "1.3.78": {
        "text": "śeṣāt kartari parasmaipadam",
        "gloss": "After all other roots, the parasmaipada endings are used.",
    }
}


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_split_citations_marks_known_sutra_numbers() -> None:
    parts = _node(
        f"app.splitCitations('active only (1.3.78; see 9.9.9)', {json.dumps(SUTRAS)})"
    )
    assert parts == [
        ["active only (", None],
        ["1.3.78", "1.3.78"],
        ["; see 9.9.9)", None],
    ]


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_sutra_title_is_text_then_gloss() -> None:
    assert _node(f"app.sutraTitle('1.3.78', {json.dumps(SUTRAS)})") == (
        "1.3.78 śeṣāt kartari parasmaipadam\nAfter all other roots, the parasmaipada endings are used."
    )


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_tooltip_sits_below_the_word_and_stays_on_screen() -> None:
    pos = _node(
        "app.tipPosition({left: 100, bottom: 50, top: 30}, {width: 200, height: 40}, {width: 1000, height: 800})"
    )
    assert pos == {"left": 100, "top": 56}
    right_edge = _node(
        "app.tipPosition({left: 950, bottom: 50, top: 30}, {width: 200, height: 40}, {width: 1000, height: 800})"
    )
    assert right_edge["left"] == 1000 - 200 - 8
    bottom_edge = _node(
        "app.tipPosition({left: 100, bottom: 790, top: 770}, {width: 200, height: 40}, {width: 1000, height: 800})"
    )
    assert bottom_edge["top"] == 770 - 40 - 6


def test_page_uses_instant_tooltips_not_title_attributes(tmp_path) -> None:
    html = build_site(tmp_path / "p.html", style_dir=tmp_path / "nope").read_text()
    assert "data-tip" in html
    assert "title: title" not in html


def test_heading_monogram_draws_the_dot_and_keeps_the_real_name_for_screen_readers(
    tmp_path,
) -> None:
    html = build_site(tmp_path / "p.html", style_dir=tmp_path / "nope").read_text()
    assert 'aria-label="Pāṇini"' in html
    assert 'class="dot-below"' in html


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_split_terms_parses_modern_and_traditional_markup() -> None:
    assert _node("app.splitTerms('the {middle|ātmanepada} voice (1.3.78)')") == [
        ["the ", None],
        ["middle", "ātmanepada"],
        [" voice (1.3.78)", None],
    ]


def test_site_data_explains_what_markers_do() -> None:
    notes = site_data(FEATURED, embed_all_roots=False)["markers"]
    assert "primary endings" in notes["lãṭ|ṭ"]
    assert "3.4.79" in notes["lãṭ|ṭ"]
    assert "secondary endings" in notes["lãṅ|ṅ"]
    assert "1.3.12" in notes["edhã|ã"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_marker_tip_prefers_a_specific_note() -> None:
    notes = {"lãṭ|ṭ": "primary endings"}
    assert (
        _node(f"app.markerTip('lãṭ', 'ṭ', {json.dumps(notes)})")
        == "marker (it) · primary endings"
    )
    assert (
        _node(f"app.markerTip('tip', 'x', {json.dumps(notes)})")
        == "marker (it): deleted by 1.3.9"
    )


def test_step_views_carry_the_term_upadesha() -> None:
    d = site_data(FEATURED, embed_all_roots=False)["derivations"]["01.0001|laṭ|P|3|sg"]
    assert any(v.get("upadesha") == "lãṭ" for s in d["steps"] for v in s["after"])


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_marker_tip_falls_back_to_a_note_for_the_sound_alone() -> None:
    notes = {"*|ũ": "carrier vowel of rũ"}
    assert (
        _node(f"app.markerTip('mas', 'ũ', {json.dumps(notes)})")
        == "marker (it) · carrier vowel of rũ"
    )


def test_lakara_marker_notes_name_lakaras_not_tenses() -> None:
    notes = site_data(FEATURED, embed_all_roots=False)["markers"]
    assert "liṭ (perfect)" in notes["lãṭ|ṭ"]
    assert "tenses" not in notes["lãṭ|ṭ"]
    assert "laṅ (imperfect)" in notes["lãṅ|ṅ"]
    assert "tenses" not in notes["lãṅ|ṅ"]


def test_site_data_has_a_glossary_for_lakara_names() -> None:
    g = site_data(FEATURED, embed_all_roots=False)["glossary"]
    assert g["laṭ"] == "present imperfective"
    assert g["laṅ"] == "past imperfective"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_glossary_words_get_tooltips_only_as_whole_words() -> None:
    g = {"laṅ": "past imperfective"}
    assert _node(
        f"app.splitGlossary('in laṅ (marked ṅ), not lãṅ or laṅa', {json.dumps(g)})"
    ) == [
        ["in ", None],
        ["laṅ", "past imperfective"],
        [" (marked ṅ), not lãṅ or laṅa", None],
    ]


def test_root_marker_vowel_note_explains_why_it_is_there() -> None:
    note = site_data(FEATURED, embed_all_roots=False)["markers"]["paṭhã|ã"]
    assert "1.3.3" in note
    assert "pitch" in note


@pytest.fixture(scope="module")
def all_roots_data():
    d = site_data([], embed_all_roots=True)
    return {
        "roots": d["roots"],
        "featured": d["featured"],
        "derivations": {},
        "source": "server",
    }


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
@pytest.mark.parametrize(
    ("q", "first"),
    [
        ("krand", "01.0074"),
        ("KRAND-", "01.0074"),
        ("01.0074", "01.0074"),
        ("stha", "01.1077"),
        ("sthā", "01.1077"),
        ("smṛ", "01.0919"),
        ("āhvāne", "01.0073"),
    ],
)
def test_search_roots(q, first, all_roots_data) -> None:
    d = all_roots_data
    hits = _node(
        f"app.searchRoots({json.dumps(q)}, {json.dumps(d['roots'])}, {json.dumps(d['featured'])})"
    )
    assert hits
    assert hits[0]["key"] == first
    if (
        q == "āhvāne"
    ):  # the meaning is shared by kand, krand, kruś...: list order, none featured
        assert "01.0074" in [h["key"] for h in hits]


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_fold_strips_every_combining_mark() -> None:
    assert _node("app.fold('Daṃś-')") == "dams"
    assert _node("app.fold('sthā')") == "stha"
    assert _node("app.fold('gamḷ̃')") == "gaml"


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
@pytest.mark.parametrize(
    ("hash_", "expected"),
    [
        ("#paṭh/laṭ/P/3/sg", {"root": "01.0381", "key": "01.0381|laṭ|P|3|sg"}),
        ("#01.0074", {"root": "01.0074", "key": None}),
        ("#99.9999", {"root": "01.0001", "key": None}),
    ],
)
def test_parse_hash_codes_and_old_names(hash_, expected, all_roots_data) -> None:
    d = {
        **all_roots_data,
        "source": "static",
        "derivations": {"01.0381|laṭ|P|3|sg": {}, "01.0001|laṭ|P|3|sg": {}},
    }
    assert _node(f"app.parseHash({json.dumps(hash_)}, {json.dumps(d)})") == expected


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_parse_hash_keeps_a_wellformed_key_on_a_server_page_before_the_forms_arrive(
    all_roots_data,
) -> None:
    got = _node(f"app.parseHash('#01.0074/laṭ/P/3/sg', {json.dumps(all_roots_data)})")
    assert got == {"root": "01.0074", "key": "01.0074|laṭ|P|3|sg"}


def test_out_of_scope_root_entry_names_its_sutra() -> None:
    entries = {e["key"]: e for e in root_entries()}
    assert entries["01.1092"]["unavailable_rule"] == "3.1.74"
    assert entries["01.0001"]["unavailable_rule"] is None


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_out_of_scope_root_gets_its_own_reason_not_a_voice_restriction() -> None:
    sru = next(e for e in root_entries() if e["key"] == "01.1092")
    bhu = next(e for e in root_entries() if e["key"] == "01.0001")
    assert _node(f"app.rootNotice({json.dumps(sru)})") == [sru["unavailable"], "3.1.74"]
    assert _node(f"app.rootNotice({json.dumps(bhu)})") is None


def test_out_of_scope_roots_stay_selectable() -> None:
    # the learner can pick śru to read why it has no forms; nothing marks it disabled
    assert "aria-disabled" not in APP_JS.read_text()


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_arrow_keys_wrap_and_start_from_the_ends() -> None:
    assert _node("[app.nextActive(-1, 5, true), app.nextActive(-1, 5, false)]") == [
        0,
        4,
    ]
    assert _node(
        "[app.nextActive(4, 5, true), app.nextActive(0, 5, false), app.nextActive(2, 5, false)]"
    ) == [0, 4, 1]
    assert _node("app.nextActive(-1, 0, true)") == -1


def test_tudadi_root_entry_has_its_class_label_and_tip() -> None:
    entries = {e["key"]: e for e in root_entries()}
    tud = entries["06.0001"]
    assert tud["gana"] == "tudādi"
    assert tud["class_label"] == "class 6 · thematic, zero grade"
    assert "sixth gaṇa" in tud["class_tip"]
    assert "first gaṇa" in entries["01.0001"]["class_tip"]


def test_divadi_explorer_shows_the_class_and_derived_form() -> None:
    data = site_data(["04.0001"], embed_all_roots=False)
    (div,) = data["roots"]
    assert div["gana"] == "divādi"
    assert div["class_label"] == "class 4 · thematic, -ya-"
    assert "fourth gaṇa" in div["class_tip"]
    assert data["derivations"]["04.0001|laṭ|P|3|sg"]["result"] == "dīvyati"
    assert "6.1.197" in data["markers"]["śyan|n"]


def test_app_uses_the_class_tip_from_the_data() -> None:
    from panini.site import build

    js = (Path(build.__file__).parent / "app.js").read_text()
    assert "r.class_tip" in js
    assert "the bhū class" not in js
