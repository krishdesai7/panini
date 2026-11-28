# Root Glossing Status

Tracks which Dhātupāṭha roots have English glosses in `src/panini/lexicon.py` (`ENGLISH`),
and which were reviewed (via UChicago DSAL Apte/Macdonell and Cologne Monier-Williams) and intentionally left with their traditional *artha*.

## Summary

| Section | Total | Glossed | Reviewed & left unglossed | Not yet reviewed |
| --- | ---: | ---: | ---: | ---: |
| Bhvādi (`01.*`) | 1156 | 1103 | 53 | 0 |
| Divādi (`04.*`) | 161 | 13 | 0 | 148 |
| Tudādi (`06.*`) | 174 | 169 | 5 | 0 |
| **Total** | **1491** | **1285** | **58** | **148** |

- All `FEATURED` roots have English glosses. The divādi glosses cover the eight showcase entries and five others.
- Both Bhvādi (`01.0001`–`01.1166`) and Tudādi (`06.0001`–`06.0174`) are fully reviewed.

## Left Unglossed to Respect Tests

These roots are asserted with `meaning_kind == "traditional"` in `tests/test_request_lexicon.py` and `tests/test_site.py`:

| Code | Upadeśa | Traditional *artha* | Notes |
| --- | --- | --- | --- |
| `01.0073` | kadĩ | āhvāne rodane ca | `tests/test_request_lexicon.py`, `tests/test_site.py` |
| `01.0074` | kradĩ | āhvāne rodane ca | `tests/test_request_lexicon.py`, `tests/test_site.py` |

## Reviewed & Left Unglossed (Uncertain / Obscure / Multi-Sense)

### Bhvādi (`01.0001`–`01.1166`)

| Code | Upadeśa | Traditional *artha* |
| --- | --- | --- |
| `01.0160` | śvelṛ̃ | calane |
| `01.0166` | kharkhã | hasane |
| `01.0179` | ghaghã | hasane |
| `01.0181` | varbã | gatau |
| `01.0185` | majã | śabde |
| `01.0206` | kāḍṛ̃\ | anādare |
| `01.0255` | bhṛṣũ | saṅgharṣe |
| `01.0317` | khaḍĩ\ | manthe |
| `01.0356` | hiṭã | ākrośe |
| `01.0365` | pruḍã | mardane vimardane |
| `01.0375` | ruḍĩ | steye |
| `01.0396` | śūṭhã | gatipratighāte |
| `01.0432` | hepṛ̃\ | gatau |
| `01.0433` | dhepṛ̃\ | gatau |
| `01.0498` | ṣibhũ | hiṃsāyām |
| `01.0499` | ṣinbhũ | hiṃsāyām |
| `01.0535` | ṣaṇã | sambhaktau |
| `01.0555` | yayã\ | gatau |
| `01.0620` | cellã | calane |
| `01.0649` | kṣevũ | nirasane |
| `01.0675` | hivĩ | prīṇane |
| `01.0677` | dhivĩ | prīṇane |
| `01.0682` | kṛvĩ | gatau hiṃsākaraṇayośca |
| `01.0697` | varṣã\ | snehane |
| `01.0732` | bāhṛ̃\ | prayatne |
| `01.0739` | ghaṣã\ | kāntikaraṇe |
| `01.0748` | trakṣã | gatau |
| `01.0749` | ṣṭrakṣã | gatau |
| `01.0761` | vākṣĩ | kāṅkṣāyām |
| `01.0762` | mākṣĩ | kāṅkṣāyām |
| `01.0763` | drākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0764` | dhrākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0765` | dhvākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0778` | gluhū̃^ | grahaṇe |
| `01.0820` | piśṛ̃ | gatau |
| `01.0821` | peśṛ̃ | gatau |
| `01.0852` | vṛhã | vṛddhau |
| `01.0877` | vṛhĩ | vṛddhau śabde ca |
| `01.0883` | kladã\ | vaiklavye |
| `01.0899` | ṣṭagẽ | saṃvaraṇe |
| `01.0923` | jñā | māraṇatoṣaṇaniśāmaneṣu |
| `01.0927` | madī̃ | harṣaglepanayoḥ |
| `01.0929` | śamõ | darśane |
| `01.0945` | rugĩ | varjane |
| `01.0949` | biḍã | ākrośe |
| `01.0980` | kṣalã | sañcalane |
| `01.1022` | cīpṛ̃^ | ādānasaṃvaraṇayoḥ |
| `01.1029` | asã^ | gatidīptyādāneṣu |
| `01.1103` | ku\ṅ | śabde |
| `01.1133` | ñiṣvidā̃ | avyakte śabde |
| `01.1166` | ṛti | jugupsāyāṃ kṛpāyāṃ ca |

### Tudādi (`06.0001`–`06.0174`)

| Code | Upadeśa | Traditional *artha* |
| --- | --- | --- |
| `06.0029` | ṛhã | katthanayuddhanindāhiṃsādāneṣu |
| `06.0037` | stṛnhū̃ | hiṃsāyām |
| `06.0112` | kṛḍã | ghanatve |
| `06.0119` | khuḍã | saṃvaraṇe |
| `06.0174` | phulã | sañcalane |
