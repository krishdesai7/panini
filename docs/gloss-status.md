# Root Glossing Status

Tracks which Dhātupāṭha roots have English glosses in `src/panini/lexicon.py` (`ENGLISH`),
and which were reviewed (including via UChicago DSAL Apte/Macdonell) and intentionally left with their traditional *artha*.

## Summary

| Section | Total | Glossed | Reviewed & left unglossed | Not yet reviewed |
| --- | ---: | ---: | ---: | ---: |
| Bhvādi (`01.*`) | 1156 | 978 | 178 | 0 |
| Tudādi (`06.*`) | 174 | 145 | 29 | 0 |
| **Total** | **1330** | **1123** | **207** | **0** |

- All `FEATURED` roots (23) are glossed.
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
| `01.0021` | kurdã\ | krīḍāyām eva |
| `01.0023` | gurdã\ | krīḍāyām eva |
| `01.0050` | ṣidhū̃ | śāstre (śāsane) māṅgalye ca |
| `01.0066` | bidĩ | avayave |
| `01.0067` | bhidĩ | avayave |
| `01.0082` | śrekṛ̃\ | gatau |
| `01.0088` | srakĩ\ | gatau |
| `01.0105` | ṣvaṣkã\ | gatau |
| `01.0114` | ṣvakkã\ | gatau |
| `01.0117` | maghĩ\ | gatyākṣepe gatyārambhe kaitave ca |
| `01.0143` | ṇakhĩ | gatau |
| `01.0160` | śvelṛ̃ | calane |
| `01.0164` | rigĩ | gatau |
| `01.0166` | kharkhã | hasane |
| `01.0171` | bharbã | gatau |
| `01.0172` | trakhã | gatau |
| `01.0173` | trikhĩ | gatau |
| `01.0177` | bugĩ | varjane |
| `01.0179` | ghaghã | hasane |
| `01.0181` | varbã | gatau |
| `01.0182` | babhrã | gatau |
| `01.0185` | majã | śabde |
| `01.0196` | mucĩ\ | kalkane kathane ca |
| `01.0206` | kāḍṛ̃\ | anādare |
| `01.0208` | pebṛ̃\ | sevane |
| `01.0209` | plebṛ̃\ | sevane |
| `01.0212` | kuncã | gatikauṭilyālpībhāvayoḥ |
| `01.0221` | mluncũ | gatau |
| `01.0229` | ṣasjã | gatau |
| `01.0231` | gujĩ | avyakte śabde |
| `01.0239` | hurchā̃ | kauṭilye |
| `01.0241` | sphurchā̃ | vistṛtau |
| `01.0244` | ucchī̃ | vivāse |
| `01.0245` | dhrajã | gatau |
| `01.0246` | dhrajĩ | gatau |
| `01.0247` | aṭĩ\ | gatau |
| `01.0248` | rebṛ̃ | plavagatau |
| `01.0249` | dhṛjã | gatau |
| `01.0250` | dhṛjĩ | gatau |
| `01.0252` | dhvajĩ | gatau |
| `01.0255` | bhṛṣũ | saṅgharṣe |
| `01.0271` | lajã | bharjane |
| `01.0273` | lājã | bharjane bhartsane ca |
| `01.0274` | lājĩ | bharjane bhartsane ca |
| `01.0275` | jajã | yuddhe |
| `01.0276` | jajĩ | yuddhe |
| `01.0277` | tujã | hiṃsāyām |
| `01.0278` | tujĩ | pālane |
| `01.0281` | gṛjã | śabde |
| `01.0282` | gṛjĩ | garjane |
| `01.0283` | mujã | śabde |
| `01.0284` | mujĩ | śabde |
| `01.0290` | goṣṭã\ | saṅghāte |
| `01.0311` | sphuḍĩ\ | vikasane |
| `01.0317` | khaḍĩ\ | manthe |
| `01.0326` | yauṭṛ̃ | bandhe |
| `01.0327` | meḍṛ̃ | unmāde |
| `01.0356` | hiṭã | ākrośe |
| `01.0364` | muḍã | mardane |
| `01.0365` | pruḍã | mardane vimardane |
| `01.0367` | puḍã | mardane |
| `01.0375` | ruḍĩ | steye |
| `01.0376` | luḍĩ | steye |
| `01.0391` | ūṭhã | upaghāte |
| `01.0396` | śūṭhã | gatipratighāte |
| `01.0412` | roḍṛ̃ | unmāde |
| `01.0432` | hepṛ̃\ | gatau |
| `01.0433` | dhepṛ̃\ | gatau |
| `01.0436` | rabĩ\ | śabde |
| `01.0445` | lauḍṛ̃ | unmāde |
| `01.0470` | tupã | hiṃsāyām |
| `01.0471` | tunpã | hiṃsāyām |
| `01.0472` | trupã | hiṃsāyām |
| `01.0473` | trunpã | hiṃsāyām |
| `01.0474` | tuphã | hiṃsāyām |
| `01.0475` | tunphã | hiṃsāyām |
| `01.0476` | truphã | hiṃsāyām |
| `01.0477` | trunphã | hiṃsāyām |
| `01.0479` | raphã | gatau |
| `01.0480` | raphĩ | gatau |
| `01.0483` | larbã | gatau |
| `01.0484` | barbã | gatau |
| `01.0487` | kharbã | gatau |
| `01.0488` | garbã | gatau |
| `01.0492` | kubĩ | chādane ācchādane ca |
| `01.0494` | tubĩ | ardane |
| `01.0496` | ṣṛbhũ | hiṃsāyām |
| `01.0497` | ṣṛnbhũ | hiṃsāyām |
| `01.0498` | ṣibhũ | hiṃsāyām |
| `01.0499` | ṣinbhũ | hiṃsāyām |
| `01.0500` | śubhã | bhāṣaṇe bhāsane hiṃsāyāṃ ca |
| `01.0502` | ghiṇĩ\ | grahaṇe |
| `01.0503` | ghuṇĩ\ | grahaṇe |
| `01.0504` | ghṛṇĩ\ | grahaṇe |
| `01.0527` | paiṇṛ̃ | gatipreraṇaśleṣaṇeṣu |
| `01.0528` | praiṇṛ̃ | gatipreraṇaśleṣaṇeṣu |
| `01.0530` | baṇã | śabde |
| `01.0535` | ṣaṇã | sambhaktau |
| `01.0555` | yayã\ | gatau |
| `01.0583` | kevṛ̃\ | sevane |
| `01.0611` | cillã | śaithilye bhāvakaraṇe ca |
| `01.0612` | tilã | gatau |
| `01.0613` | tillã | gatau |
| `01.0620` | cellã | calane |
| `01.0632` | kholṛ̃ | gatipratighāte |
| `01.0633` | khorṛ̃ | gatipratighāte |
| `01.0648` | kṣivũ | nirasane |
| `01.0649` | kṣevũ | nirasane |
| `01.0665` | kharvã | darpe |
| `01.0670` | ivĩ | vyāptau |
| `01.0673` | ṇivĩ | sevane secane saṃsrane ca |
| `01.0675` | hivĩ | prīṇane |
| `01.0677` | dhivĩ | prīṇane |
| `01.0679` | rivĩ | gatau |
| `01.0680` | ravĩ | gatau |
| `01.0681` | dhavĩ | gatau |
| `01.0682` | kṛvĩ | gatau hiṃsākaraṇayośca |
| `01.0697` | varṣã\ | snehane |
| `01.0726` | balhã\ | prādhānye |
| `01.0727` | varhã\ | paribhāṣaṇahiṃsācchādaneṣu |
| `01.0730` | vehṛ̃\ | prayatne |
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
| `01.0796` | muṣã | hiṃsāyām |
| `01.0814` | carcã | paribhāṣaṇahiṃsātarjaneṣu |
| `01.0815` | jharjhã | paribhāṣaṇahiṃsātarjaneṣu |
| `01.0820` | piśṛ̃ | gatau |
| `01.0821` | peśṛ̃ | gatau |
| `01.0839` | duhĩr | ardane |
| `01.0846` | ñikṣvidā̃\ | snehanamocanayoḥ |
| `01.0852` | vṛhã | vṛddhau |
| `01.0856` | tubhã\ | hiṃsāyām |
| `01.0870` | prasã\ | vistāre |
| `01.0873` | kṣajĩ\ | gatidānayoḥ |
| `01.0877` | vṛhĩ | vṛddhau śabde ca |
| `01.0883` | kladã\ | vaiklavye |
| `01.0899` | ṣṭagẽ | saṃvaraṇe |
| `01.0911` | knathã | hiṃsāyām |
| `01.0913` | klathã | hiṃsāyām |
| `01.0914` | canã | hiṃsāyām |
| `01.0923` | jñā | māraṇatoṣaṇaniśāmaneṣu |
| `01.0925` | chadã | ūrjane |
| `01.0927` | madī̃ | harṣaglepanayoḥ |
| `01.0929` | śamõ | darśane |
| `01.0942` | tṛhã | vṛddhau |
| `01.0943` | tṛhĩ | vṛddhau |
| `01.0945` | rugĩ | varjane |
| `01.0947` | mleḍṛ̃ | unmāde |
| `01.0948` | meṭṛ̃ | unmāde |
| `01.0949` | biḍã | ākrośe |
| `01.0958` | ṭubhrāśṛ̃\ | dīptau |
| `01.0959` | ṭubhlāśṛ̃\ | dīptau |
| `01.0975` | pulã | mahattve |
| `01.0980` | kṣalã | sañcalane |
| `01.0987` | dvṛ\ | sthagane |
| `01.1007` | medṛ̃^ | medhāhiṃsanayoḥ saṅgame ca |
| `01.1010` | midhṛ̃^ | medhāhiṃsanayoḥ |
| `01.1011` | medhṛ̃^ | medhāhiṃsanayoḥ saṅgame ca |
| `01.1017` | ũbundĩ^r | niśāmane |
| `01.1022` | cīpṛ̃^ | ādānasaṃvaraṇayoḥ |
| `01.1029` | asã^ | gatidīptyādāneṣu |
| `01.1038` | bhlakṣã^ | ādānasaṃvaraṇayoḥ |
| `01.1060` | khai\ | khadane |
| `01.1094` | du\ | gatau |
| `01.1103` | ku\ṅ | śabde |
| `01.1115` | dhṛ\ṅ | avabandhane vidhvaṃsane ca |
| `01.1133` | ñiṣvidā̃ | avyakte śabde |
| `01.1166` | ṛti | jugupsāyāṃ kṛpāyāṃ ca |

### Tudādi (`06.0001`–`06.0174`)

| Code | Upadeśa | Traditional *artha* |
| --- | --- | --- |
| `06.0015` | uchī̃ | vivāse |
| `06.0017` | michã | utkleśe |
| `06.0020` | jharjhã | paribhāṣaṇabhartsanayoḥ |
| `06.0029` | ṛhã | katthanayuddhanindāhiṃsādāneṣu |
| `06.0030` | tṛphã | tṛptau |
| `06.0031` | tṛnphã | tṛptau |
| `06.0033` | tunpã | hiṃsāyām |
| `06.0034` | tuphã | hiṃsāyām |
| `06.0035` | tunphã | hiṃsāyām |
| `06.0037` | stṛnhū̃ | hiṃsāyām |
| `06.0039` | dṛnphã | utkleśe |
| `06.0073` | vṛhū̃ | udyamane |
| `06.0076` | stṛhū̃ | hiṃsāyām |
| `06.0080` | kilã | śvaityakrīḍanayoḥ |
| `06.0081` | tilã | snehane |
| `06.0083` | calã | vilasane vikasane ca |
| `06.0096` | gujã | śabde |
| `06.0098` | ḍipã | kṣepe |
| `06.0101` | muṭã | ākṣepamardanayoḥ |
| `06.0103` | tuṭã | kalahakarmaṇi |
| `06.0107` | juṭã | bandhane |
| `06.0109` | luṭã | saṃśleṣaṇe |
| `06.0112` | kṛḍã | ghanatve |
| `06.0119` | khuḍã | saṃvaraṇe |
| `06.0123` | spharã | sañcalane |
| `06.0124` | sphalã | sañcalane |
| `06.0129` | bhṛḍã | nimajjane |
| `06.0159` | vichã | gatau |
| `06.0174` | phulã | sañcalane |
