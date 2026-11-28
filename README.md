# panini

A Pāṇinian *prakriyā* engine: watch the Aṣṭādhyāyī derive Sanskrit verb forms
step by step. Each step cites its sūtra, explains what it did, and records which
competing rules lost and why.

The rules are declarative. A resolver decides which rule applies next:
blocking (utsarga/apavāda, including collective blocking), the narrow para
rule (1.4.2), nitya preference, and a commutation check. After that, the
tripādī runs once in sūtra order. Where the tradition is divided, the engine
follows Paul Kiparsky's analysis. The design is in
`docs/superpowers/specs/2026-11-24-prakriya-engine-design.md`.

It covers laṭ (present) and laṅ (imperfect) in the voices each root allows.
Coverage includes 1,132 of the 1,156 bhvādi roots (class 1, thematic, full
grade), all 161 divādi roots (class 4, thematic in *-ya-*), and 172 of the
174 tudādi roots (class 6, thematic, zero grade). Of 27,882 paradigm
requests, 27,864 agree with the Vidyut 0.4 reference. The 18 differences
involve optional cluster simplification under 8.4.65. See
[`docs/findings.md`](docs/findings.md) for scope and the reference comparison.

## Use

```sh
uv run panini site --open              # build the explorer and its rule pages under build/
uv run panini serve --open             # serve every root locally, deriving one root at a time
uv run panini derive paṭh present 3 sg # one derivation in the terminal
uv run panini derive div laṭ 3 sg -v   # dīvyati, with the śyan and lengthening steps
uv run panini derive bhū laṅ 3 pl -v   # -v adds the competitors each step beat
```

Either vocabulary works: `present imperfective` or `laṭ`, `3` or `prathama`,
`sg` or `ekavacana`, `middle` or `ātmanepada`.

`site` and `serve` cache each root's derivations on disk, in `$PANINI_CACHE_DIR`
(default `.cache/panini/`), so a restarted server doesn't derive them again. The
cache is keyed by a hash of the engine's code and data, so any change to the rules
starts a fresh one. `--no-cache` bypasses it.

Choose **Rules** in the explorer to browse the catalogue, or follow a linked
sūtra in a verb trace. Worked examples link back to the exact step.
Export the [rule catalogue](docs/rule-catalog.md) as JSON with
`uv run panini rules`, or pass a sūtra number to select one article.

## Development

```sh
uv run pytest                                  # fast tests
uv run pytest -m slow                          # full paradigms against the reference
uv run --group dev scripts/make_reference.py   # regenerate the reference forms (Vidyut)
```

The explorer and rule pages embed Panini IAST, a subset of Monaspace Xenon Var
with precomposed IAST glyphs. To regenerate it, install HarfBuzz (`hb-shape`) and
run `uv run scripts/make_iast_webfont.py SOURCE` with the Xenon variable WOFF2 or
TTF from the [Monaspace v1.400 release](https://github.com/githubnext/monaspace/releases/tag/v1.400).

## Limitations

See `docs/findings.md`. Notable ones: no optional doubling (8.4.46–47), no
accent, and the 6.4.22 and 6.1.86 asiddha domains are only partly modelled.
