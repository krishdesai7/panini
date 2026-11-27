# Root Glossing Status

Tracks which Dhātupāṭha roots have English glosses in `src/panini/lexicon.py` (`ENGLISH`),
and which were reviewed (including via UChicago DSAL Apte/Macdonell) and intentionally left with their traditional *artha*.

## Summary

| Section | Total | Glossed | Reviewed & left unglossed | Not yet reviewed |
| --- | ---: | ---: | ---: | ---: |
| Bhvādi (`01.*`) | 1156 | 606 | 550 | 0 |
| Tudādi (`06.*`) | 174 | 125 | 49 | 0 |
| **Total** | **1330** | **731** | **599** | **0** |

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
| `01.0013` | madĩ\ | stutimodamadasvapnakāntigatiṣu |
| `01.0021` | kurdã\ | krīḍāyām eva |
| `01.0023` | gurdã\ | krīḍāyām eva |
| `01.0025` | ṣūdã\ | kṣaraṇe |
| `01.0046` | puthĩ | hiṃsāsaṅkleśanayoḥ |
| `01.0047` | luthĩ | hiṃsāsaṅkleśanayoḥ |
| `01.0050` | ṣidhū̃ | śāstre (śāsane) māṅgalye ca |
| `01.0052` | khadã | sthairye hiṃsāyāṃ bhakṣaṇe ca |
| `01.0053` | badã | sthairye |
| `01.0057` | ardã | gatau yācane ca |
| `01.0059` | gardã | śabde |
| `01.0060` | tardã | hiṃsāyām |
| `01.0061` | kardã | kutsite śabde |
| `01.0062` | khardã | dandaśūke (sarpadaṃśe) |
| `01.0063` | atĩ | bandhane |
| `01.0064` | adĩ | bandhane |
| `01.0065` | idĩ | paramaiśvarye |
| `01.0066` | bidĩ | avayave |
| `01.0067` | bhidĩ | avayave |
| `01.0068` | gaḍĩ | vadanaikadeśe |
| `01.0071` | cadĩ | āhlāde dīptau ca |
| `01.0072` | tradĩ | ceṣṭāyām |
| `01.0075` | kladĩ | āhvāne rodane ca |
| `01.0076` | klidĩ | paridevane |
| `01.0078` | śīkṛ̃\ | secane |
| `01.0079` | sīkṛ̃\ | secane |
| `01.0081` | ślokṛ̃\ | saṅghāte |
| `01.0082` | śrekṛ̃\ | gatau |
| `01.0083` | drekṛ̃\ | śabdotsāhayoḥ |
| `01.0084` | dhrekṛ̃\ | śabdotsāhayoḥ |
| `01.0086` | sekṛ̃\ | gatau |
| `01.0087` | srekṛ̃\ | gatau |
| `01.0088` | srakĩ\ | gatau |
| `01.0089` | śrakĩ\ | gatau |
| `01.0090` | ślakĩ\ | gatau |
| `01.0095` | kakã\ | laulye |
| `01.0096` | kukã\ | ādāne |
| `01.0097` | vṛkã\ | ādāne |
| `01.0098` | cakã\ | tṛptau pratīghāte ca |
| `01.0099` | kakĩ\ | gatau |
| `01.0100` | vakĩ\ | gatau |
| `01.0101` | śvakĩ\ | gatau |
| `01.0102` | trakĩ\ | gatau |
| `01.0104` | traukṛ̃\ | gatau |
| `01.0105` | ṣvaṣkã\ | gatau |
| `01.0106` | vaskã\ | gatau |
| `01.0107` | maskã\ | gatau |
| `01.0108` | ṭikṛ̃\ | gatau |
| `01.0109` | ṭīkṛ̃\ | gatau |
| `01.0110` | tikṛ̃\ | gatau |
| `01.0111` | tīkṛ̃\ | gatau |
| `01.0112` | raghĩ\ | gatau |
| `01.0113` | laghĩ\ | gatau bhojananivṛttau ca |
| `01.0114` | ṣvakkã\ | gatau |
| `01.0115` | aghĩ\ | gatyākṣepe |
| `01.0116` | vaghĩ\ | gatyākṣepe |
| `01.0117` | maghĩ\ | gatyākṣepe gatyārambhe kaitave ca |
| `01.0120` | drāghṛ̃\ | sāmarthye āyāme ca |
| `01.0121` | dhrāghṛ̃\ | sāmarthye |
| `01.0123` | phakkã | nīcairgatau |
| `01.0125` | takĩ | kṛcchrajīvane |
| `01.0127` | śukã | gatau |
| `01.0129` | okhṛ̃ | śoṣaṇālamarthayoḥ |
| `01.0130` | rākhṛ̃ | śoṣaṇālamarthayoḥ |
| `01.0142` | ṇakhã | gatau |
| `01.0143` | ṇakhĩ | gatau |
| `01.0156` | vagĩ | gatau |
| `01.0157` | magĩ | gatau |
| `01.0158` | tagĩ | gatau |
| `01.0159` | tvagĩ | gatau |
| `01.0160` | śvelṛ̃ | calane |
| `01.0161` | śragĩ | gatau |
| `01.0162` | ślagĩ | gatau |
| `01.0163` | igĩ | gatau |
| `01.0164` | rigĩ | gatau |
| `01.0165` | ligĩ | gatau |
| `01.0166` | kharkhã | hasane |
| `01.0171` | bharbã | gatau |
| `01.0172` | trakhã | gatau |
| `01.0173` | trikhĩ | gatau |
| `01.0174` | śikhĩ | gatau |
| `01.0175` | yugĩ | varjane |
| `01.0176` | jugĩ | varjane |
| `01.0177` | bugĩ | varjane |
| `01.0178` | vugĩ | varjane |
| `01.0179` | ghaghã | hasane |
| `01.0181` | varbã | gatau |
| `01.0182` | babhrã | gatau |
| `01.0183` | maghĩ | maṇḍane |
| `01.0185` | majã | śabde |
| `01.0194` | kācĩ\ | dīptibandhanayoḥ |
| `01.0196` | mucĩ\ | kalkane kathane ca |
| `01.0197` | macĩ\ | dhāraṇocchrāyapūjaneṣu |
| `01.0199` | ṣṭucã\ | prasāde |
| `01.0201` | ṛjĩ\ | bharjane |
| `01.0206` | kāḍṛ̃\ | anādare |
| `01.0208` | pebṛ̃\ | sevane |
| `01.0209` | plebṛ̃\ | sevane |
| `01.0212` | kuncã | gatikauṭilyālpībhāvayoḥ |
| `01.0213` | kruncã | gatikauṭilyālpībhāvayoḥ |
| `01.0216` | vancũ | gatau |
| `01.0217` | cancũ | gatau |
| `01.0218` | tancũ | gatau |
| `01.0219` | tvancũ | gatau |
| `01.0220` | mruncũ | gatau |
| `01.0221` | mluncũ | gatau |
| `01.0224` | grucũ | steyakaraṇe |
| `01.0225` | glucũ | steyakaraṇe |
| `01.0226` | kujũ | steyakaraṇe |
| `01.0227` | khujũ | steyakaraṇe |
| `01.0228` | gluncũ | gatau |
| `01.0229` | ṣasjã | gatau |
| `01.0230` | gujã | avyakte śabde |
| `01.0231` | gujĩ | avyakte śabde |
| `01.0234` | lachã | lakṣaṇe |
| `01.0235` | lāchĩ | lakṣaṇe |
| `01.0237` | āchĩ | āyāme |
| `01.0239` | hurchā̃ | kauṭilye |
| `01.0241` | sphurchā̃ | vistṛtau |
| `01.0244` | ucchī̃ | vivāse |
| `01.0245` | dhrajã | gatau |
| `01.0246` | dhrajĩ | gatau |
| `01.0247` | aṭĩ\ | gatau |
| `01.0248` | rebṛ̃ | plavagatau |
| `01.0249` | dhṛjã | gatau |
| `01.0250` | dhṛjĩ | gatau |
| `01.0251` | dhvajã | gatau |
| `01.0252` | dhvajĩ | gatau |
| `01.0253` | ṣalṛ̃ | gatau |
| `01.0255` | bhṛṣũ | saṅgharṣe |
| `01.0257` | ṣarjã | arjane |
| `01.0260` | karjã | vyathane |
| `01.0261` | kharjã | vyathane pūjane mārjane ca |
| `01.0263` | tejã | pālane |
| `01.0264` | khajã | manthe |
| `01.0265` | kavã | śabde |
| `01.0266` | khajĩ | gativaikalye |
| `01.0267` | ejṛ̃ | kampane |
| `01.0270` | kṣījã | avyakte śabde |
| `01.0271` | lajã | bharjane |
| `01.0272` | lajĩ | bharjane |
| `01.0273` | lājã | bharjane bhartsane ca |
| `01.0274` | lājĩ | bharjane bhartsane ca |
| `01.0275` | jajã | yuddhe |
| `01.0276` | jajĩ | yuddhe |
| `01.0277` | tujã | hiṃsāyām |
| `01.0278` | tujĩ | pālane |
| `01.0279` | gajã | śabde madane ca |
| `01.0280` | gajĩ | śabde |
| `01.0281` | gṛjã | śabde |
| `01.0282` | gṛjĩ | garjane |
| `01.0283` | mujã | śabde |
| `01.0284` | mujĩ | śabde |
| `01.0287` | aṭṭã\ | atikramahiṃsayoḥ |
| `01.0290` | goṣṭã\ | saṅghāte |
| `01.0291` | loṣṭã\ | saṅghāte |
| `01.0294` | aṭhĩ\ | gatau |
| `01.0295` | vaṭhĩ\ | ekacaryāyām |
| `01.0298` | muṭhĩ\ | pālane |
| `01.0299` | heṭhã\ | vibādhāyām |
| `01.0300` | eṭhã\ | vibādhāyām |
| `01.0301` | hiḍĩ\ | gatyanādarayoḥ |
| `01.0302` | huḍĩ\ | saṅghāte |
| `01.0303` | kuḍĩ\ | dāhe |
| `01.0304` | vaḍĩ\ | vibhājane |
| `01.0305` | maḍĩ\ | vibhājane |
| `01.0306` | bhaḍĩ\ | paribhāṣaṇe |
| `01.0307` | piḍĩ\ | saṅghāte |
| `01.0308` | muḍĩ\ | mārjane |
| `01.0309` | tuḍĩ\ | toḍane |
| `01.0310` | huḍĩ\ | varaṇe haraṇe ca |
| `01.0311` | sphuḍĩ\ | vikasane |
| `01.0313` | śaḍĩ\ | rujāyāṃ saṅghāte ca |
| `01.0315` | paḍĩ\ | gatau |
| `01.0316` | kaḍĩ\ | made |
| `01.0317` | khaḍĩ\ | manthe |
| `01.0318` | heḍṛ̃\ | anādare |
| `01.0319` | hoḍṛ̃\ | anādare |
| `01.0320` | bāḍṛ̃\ | āplāvye |
| `01.0321` | vāḍṛ̃\ | āplāvye |
| `01.0322` | drāḍṛ̃\ | viśaraṇe |
| `01.0323` | dhrāḍṛ̃\ | viśaraṇe |
| `01.0324` | śāḍṛ̃\ | ślāghāyām |
| `01.0326` | yauṭṛ̃ | bandhe |
| `01.0327` | meḍṛ̃ | unmāde |
| `01.0333` | paṭã | gatau |
| `01.0339` | khiṭã | trāse |
| `01.0341` | ṣiṭã | anādare |
| `01.0343` | jhaṭã | saṅghāte |
| `01.0350` | ṣaṭã | avayave |
| `01.0354` | viṭã | śabde |
| `01.0356` | hiṭã | ākrośe |
| `01.0361` | maḍĩ | bhūṣāyām |
| `01.0362` | kuḍĩ | vaikalye |
| `01.0363` | kuṭhĩ | vaikalye |
| `01.0364` | muḍã | mardane |
| `01.0365` | pruḍã | mardane vimardane |
| `01.0366` | muṭã | mardane |
| `01.0367` | puḍã | mardane |
| `01.0368` | cuḍĩ | alpībhāve |
| `01.0369` | muḍĩ | khaṇḍane |
| `01.0370` | puḍĩ | khaṇḍane |
| `01.0371` | ruṭĩ | steye |
| `01.0373` | ruṭhĩ | steye |
| `01.0375` | ruḍĩ | steye |
| `01.0376` | luḍĩ | steye |
| `01.0377` | vaṭĩ | vibhājane |
| `01.0384` | maṭhã | madanivāsayoḥ |
| `01.0389` | ruṭhã | upaghāte |
| `01.0390` | luṭhã | upaghāte |
| `01.0391` | ūṭhã | upaghāte |
| `01.0392` | uṭhã | upaghāte |
| `01.0396` | śūṭhã | gatipratighāte |
| `01.0397` | kuṭhĩ | pratighāte |
| `01.0398` | luṭhĩ | ālasye pratighāte ca |
| `01.0399` | śuṭhĩ | śoṣaṇe |
| `01.0400` | ruṭhĩ | gatau |
| `01.0401` | luṭhĩ | gatau |
| `01.0412` | roḍṛ̃ | unmāde |
| `01.0422` | ṣṭipṛ̃\ | kṣaraṇe |
| `01.0423` | ṣṭepṛ̃\ | kṣaraṇe |
| `01.0432` | hepṛ̃\ | gatau |
| `01.0433` | dhepṛ̃\ | gatau |
| `01.0436` | rabĩ\ | śabde |
| `01.0437` | labĩ\ | śabde |
| `01.0438` | abĩ\ | śabde |
| `01.0445` | lauḍṛ̃ | unmāde |
| `01.0448` | abhĩ\ | śabde |
| `01.0449` | rabhĩ\ | śabde |
| `01.0452` | skabhĩ\ | pratibandhe |
| `01.0455` | śalbhã\ | katthane |
| `01.0456` | valbhã\ | bhojane |
| `01.0458` | śranbhũ\ | pramāde |
| `01.0459` | sranbhũ\ | pramāde |
| `01.0460` | ṣṭubhũ\ | stambhe |
| `01.0465` | capã | sāntvane |
| `01.0466` | ṣapã | samavāye |
| `01.0467` | rapã | vyaktāyāṃ vāci |
| `01.0469` | cupã | mandāyāṃ gatau |
| `01.0470` | tupã | hiṃsāyām |
| `01.0471` | tunpã | hiṃsāyām |
| `01.0472` | trupã | hiṃsāyām |
| `01.0473` | trunpã | hiṃsāyām |
| `01.0474` | tuphã | hiṃsāyām |
| `01.0475` | tunphã | hiṃsāyām |
| `01.0476` | truphã | hiṃsāyām |
| `01.0477` | trunphã | hiṃsāyām |
| `01.0478` | parpã | gatau |
| `01.0479` | raphã | gatau |
| `01.0480` | raphĩ | gatau |
| `01.0481` | arbã | gatau |
| `01.0482` | parbã | gatau |
| `01.0483` | larbã | gatau |
| `01.0484` | barbã | gatau |
| `01.0485` | marbã | gatau |
| `01.0486` | karbã | gatau |
| `01.0487` | kharbã | gatau |
| `01.0488` | garbã | gatau |
| `01.0489` | śarbã | gatau |
| `01.0490` | ṣarbã | gatau |
| `01.0491` | carbã | gatau ardane ca |
| `01.0492` | kubĩ | chādane ācchādane ca |
| `01.0493` | lubĩ | ardane |
| `01.0494` | tubĩ | ardane |
| `01.0496` | ṣṛbhũ | hiṃsāyām |
| `01.0497` | ṣṛnbhũ | hiṃsāyām |
| `01.0498` | ṣibhũ | hiṃsāyām |
| `01.0499` | ṣinbhũ | hiṃsāyām |
| `01.0500` | śubhã | bhāṣaṇe bhāsane hiṃsāyāṃ ca |
| `01.0501` | śunbhã | bhāṣaṇe bhāsane hiṃsāyāṃ dīptau ca |
| `01.0502` | ghiṇĩ\ | grahaṇe |
| `01.0503` | ghuṇĩ\ | grahaṇe |
| `01.0504` | ghṛṇĩ\ | grahaṇe |
| `01.0505` | ghuṇã\ | bhramaṇe |
| `01.0512` | aṇã | śabde |
| `01.0514` | vaṇã | śabde |
| `01.0516` | maṇã | śabde |
| `01.0517` | kaṇã | śabde |
| `01.0519` | vraṇã | śabde |
| `01.0520` | bhraṇã | śabde |
| `01.0521` | dhvaṇã | śabde |
| `01.0522` | dhaṇã | śabde |
| `01.0523` | oṇṛ̃ | apanayane |
| `01.0524` | śoṇṛ̃ | varṇagatyoḥ |
| `01.0525` | śroṇṛ̃ | saṅghāte |
| `01.0526` | śloṇṛ̃ | saṅghāte |
| `01.0527` | paiṇṛ̃ | gatipreraṇaśleṣaṇeṣu |
| `01.0528` | praiṇṛ̃ | gatipreraṇaśleṣaṇeṣu |
| `01.0529` | dhraṇã | śabde |
| `01.0530` | baṇã | śabde |
| `01.0531` | kanī̃ | dīptikāntigatiṣu |
| `01.0532` | ṣṭanã | śabde |
| `01.0533` | vanã | śabde |
| `01.0534` | vanã | sambhaktau |
| `01.0535` | ṣaṇã | sambhaktau |
| `01.0536` | amã | gatau śabde sambhaktau ca |
| `01.0538` | hammã | gatau |
| `01.0539` | mīmṛ̃ | gatau śabde ca |
| `01.0540` | camũ | adane |
| `01.0541` | chamũ | adane |
| `01.0542` | jamũ | adane |
| `01.0543` | jhamũ | adane |
| `01.0544` | jimũ | adane |
| `01.0546` | ayã\ | gatau |
| `01.0547` | vayã\ | gatau |
| `01.0548` | payã\ | gatau |
| `01.0549` | mayã\ | gatau |
| `01.0550` | cayã\ | gatau |
| `01.0551` | tayã\ | gatau |
| `01.0552` | ṇayã\ | gatau rakṣaṇe ca |
| `01.0554` | rayã\ | gatau |
| `01.0555` | yayã\ | gatau |
| `01.0556` | ūyī̃\ | tantusantāne |
| `01.0558` | knūyī̃\ | śabde undane ca |
| `01.0559` | kṣmāyī̃\ | vidhūnane |
| `01.0562` | tāyṛ̃\ | santānapālanayoḥ |
| `01.0563` | śalã\ | calanasaṃvaraṇayoḥ |
| `01.0564` | valã\ | saṃvaraṇe sañcaraṇe ca |
| `01.0565` | vallã\ | saṃvaraṇe sañcaraṇe ca |
| `01.0566` | malã\ | dhāraṇe |
| `01.0567` | mallã\ | dhāraṇe |
| `01.0568` | bhalã\ | paribhāṣaṇahiṃsādāneṣu |
| `01.0569` | bhallã\ | paribhāṣaṇahiṃsādāneṣu |
| `01.0571` | kallã\ | avyakte śabde aśabde ca |
| `01.0572` | tevṛ̃\ | devane |
| `01.0573` | devṛ̃\ | devane |
| `01.0575` | gevṛ̃\ | sevane |
| `01.0576` | glevṛ̃\ | sevane |
| `01.0577` | pevṛ̃\ | sevane |
| `01.0578` | mevṛ̃\ | sevane |
| `01.0579` | mlevṛ̃\ | sevane |
| `01.0580` | śevṛ̃\ | sevane |
| `01.0581` | khevṛ̃\ | sevane |
| `01.0582` | plevṛ̃\ | sevane |
| `01.0583` | kevṛ̃\ | sevane |
| `01.0584` | revṛ̃\ | plavagatau |
| `01.0585` | mavyã | bandhane |
| `01.0589` | hayã | gatau |
| `01.0590` | śucyã | abhiṣave |
| `01.0591` | cucyã | abhiṣave |
| `01.0592` | haryã | gatikāntyoḥ |
| `01.0593` | alã | bhūṣaṇaparyāptivāraṇeṣu |
| `01.0594` | ñiphalā̃ | viśaraṇe |
| `01.0596` | śmīlã | nimeṣaṇe |
| `01.0597` | smīlã | nimeṣaṇe |
| `01.0598` | kṣmīlã | nimeṣaṇe |
| `01.0599` | pīlã | pratiṣṭambhe |
| `01.0603` | kūlã | āvaraṇe |
| `01.0604` | śūlã | rujāyāṃ saṅghāte saṅkoṣe ca |
| `01.0605` | tūlã | niṣkarṣe |
| `01.0606` | pūlã | saṅghāte |
| `01.0609` | cullã | bhāvakaraṇe |
| `01.0611` | cillã | śaithilye bhāvakaraṇe ca |
| `01.0612` | tilã | gatau |
| `01.0613` | tillã | gatau |
| `01.0614` | velṛ̃ | calane |
| `01.0615` | celṛ̃ | calane |
| `01.0616` | kelṛ̃ | calane |
| `01.0619` | vellã | calane |
| `01.0620` | cellã | calane |
| `01.0621` | pelṛ̃ | gatau |
| `01.0622` | phelṛ̃ | gatau |
| `01.0623` | śelṛ̃ | gatau |
| `01.0624` | ṣelṛ̃ | gatau |
| `01.0626` | khalã | sañcaye calane ca |
| `01.0628` | ṣalã | gatau |
| `01.0630` | śvalã | āśugamane |
| `01.0631` | śvallã | āśugamane |
| `01.0632` | kholṛ̃ | gatipratighāte |
| `01.0633` | khorṛ̃ | gatipratighāte |
| `01.0634` | dhorṛ̃ | gaticāturye |
| `01.0636` | kmarã | hūrchane |
| `01.0637` | abhrã | gatau |
| `01.0647` | ṇīvã | sthaulye |
| `01.0648` | kṣivũ | nirasane |
| `01.0649` | kṣevũ | nirasane |
| `01.0663` | bahĩ\ | vṛddhau |
| `01.0665` | kharvã | darpe |
| `01.0669` | ṣarvã | hiṃsāyām |
| `01.0670` | ivĩ | vyāptau |
| `01.0671` | pivĩ | sevane secane ca |
| `01.0672` | mivĩ | sevane secane saṃsrane ca |
| `01.0673` | ṇivĩ | sevane secane saṃsrane ca |
| `01.0674` | ṣivĩ | sevane secane ca |
| `01.0675` | hivĩ | prīṇane |
| `01.0676` | divĩ | prīṇane |
| `01.0677` | dhivĩ | prīṇane |
| `01.0678` | jivĩ | prīṇane |
| `01.0679` | rivĩ | gatau |
| `01.0680` | ravĩ | gatau |
| `01.0681` | dhavĩ | gatau |
| `01.0682` | kṛvĩ | gatau hiṃsākaraṇayośca |
| `01.0697` | varṣã\ | snehane |
| `01.0704` | ṇeṣṛ̃\ | gatau |
| `01.0712` | ṇāsṛ̃\ | śabde |
| `01.0714` | ṇasã\ | kauṭilye |
| `01.0716` | śasĩ\ | icchāyām |
| `01.0722` | ahĩ\ | gatau |
| `01.0726` | balhã\ | prādhānye |
| `01.0727` | varhã\ | paribhāṣaṇahiṃsācchādaneṣu |
| `01.0730` | vehṛ̃\ | prayatne |
| `01.0732` | bāhṛ̃\ | prayatne |
| `01.0739` | ghaṣã\ | kāntikaraṇe |
| `01.0748` | trakṣã | gatau |
| `01.0749` | ṣṭrakṣã | gatau |
| `01.0751` | ṣṭṛkṣã | gatau |
| `01.0752` | ṇakṣã | gatau |
| `01.0759` | ṣalṛ̃ | gatau |
| `01.0761` | vākṣĩ | kāṅkṣāyām |
| `01.0762` | mākṣĩ | kāṅkṣāyām |
| `01.0763` | drākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0764` | dhrākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0765` | dhvākṣĩ | kāṅkṣāyām ghoravāśite ca |
| `01.0774` | ṣūṣã | prasave |
| `01.0778` | gluhū̃^ | grahaṇe |
| `01.0796` | muṣã | hiṃsāyām |
| `01.0814` | carcã | paribhāṣaṇahiṃsātarjaneṣu |
| `01.0815` | jharjhã | paribhāṣaṇahiṃsātarjaneṣu |
| `01.0820` | piśṛ̃ | gatau |
| `01.0821` | peśṛ̃ | gatau |
| `01.0823` | ṇiśã | samādhau |
| `01.0839` | duhĩr | ardane |
| `01.0843` | śvitā̃\ | varṇe |
| `01.0846` | ñikṣvidā̃\ | snehanamocanayoḥ |
| `01.0849` | ruṭã\ | pratighāte |
| `01.0850` | luṭã\ | pratighāte |
| `01.0851` | luṭhã\ | pratighāte |
| `01.0852` | vṛhã | vṛddhau |
| `01.0855` | ṇabhã\ | hiṃsāyām abhāve ca |
| `01.0856` | tubhã\ | hiṃsāyām |
| `01.0864` | śṛdhũ\ | undane śabdakutsāyām ca |
| `01.0870` | prasã\ | vistāre |
| `01.0872` | skhadã\ | skhadane |
| `01.0873` | kṣajĩ\ | gatidānayoḥ |
| `01.0874` | dakṣã\ | gatihiṃsanaśāsanavṛddhiśīghrārtheṣu |
| `01.0877` | vṛhĩ | vṛddhau śabde ca |
| `01.0878` | kadĩ\ | vaiklavye |
| `01.0879` | kradĩ\ | vaiklavye |
| `01.0880` | kladĩ\ | vaiklavye |
| `01.0881` | kadã\ | vaiklavye |
| `01.0882` | kradã\ | vaiklavye |
| `01.0883` | kladã\ | vaiklavye |
| `01.0886` | gaḍã | secane |
| `01.0887` | heḍã | veṣṭane |
| `01.0888` | vaṭã | paribhāṣaṇe |
| `01.0889` | bhaṭã | paribhāṣaṇe |
| `01.0891` | ṣṭakã | pratighāte |
| `01.0892` | cakã | tṛptau |
| `01.0893` | kakhẽ | hasane |
| `01.0894` | ragẽ | śaṅkāyām |
| `01.0896` | hragẽ | saṃvaraṇe |
| `01.0897` | hlagẽ | saṃvaraṇe |
| `01.0898` | ṣagẽ | saṃvaraṇe |
| `01.0899` | ṣṭagẽ | saṃvaraṇe |
| `01.0900` | kagẽ | anekārthāḥ |
| `01.0901` | akã | kuṭilāyāṃ gatau |
| `01.0902` | agã | kuṭilāyāṃ gatau |
| `01.0903` | kaṇã | gatau śabde ca |
| `01.0904` | raṇã | gatau śabde ca |
| `01.0905` | caṇã | dāne gatau ca |
| `01.0906` | śaṇã | dāne gatau ca |
| `01.0907` | śraṇã | dāne gatau ca |
| `01.0908` | śrathã | hiṃsāyām |
| `01.0910` | ślathã | hiṃsāyām |
| `01.0911` | knathã | hiṃsāyām |
| `01.0912` | krathã | hiṃsāyām |
| `01.0913` | klathã | hiṃsāyām |
| `01.0914` | canã | hiṃsāyām |
| `01.0915` | vanã | hiṃsāyām |
| `01.0917` | hvalã | calane |
| `01.0918` | hmalã | calane |
| `01.0923` | jñā | māraṇatoṣaṇaniśāmaneṣu |
| `01.0925` | chadã | ūrjane |
| `01.0926` | laḍã | vilāse jihvonmathane ca |
| `01.0927` | madī̃ | harṣaglepanayoḥ |
| `01.0929` | śamõ | darśane |
| `01.0930` | yamã | apariveṣaṇe |
| `01.0931` | skhadĩ\r | vidrāvaṇe vidāraṇe ca |
| `01.0932` | svanã | avataṃsane |
| `01.0942` | tṛhã | vṛddhau |
| `01.0943` | tṛhĩ | vṛddhau |
| `01.0945` | rugĩ | varjane |
| `01.0946` | khuḍĩ | gativaikalye |
| `01.0947` | mleḍṛ̃ | unmāde |
| `01.0948` | meṭṛ̃ | unmāde |
| `01.0949` | biḍã | ākrośe |
| `01.0950` | makṣã | roṣe saṅghāte ca |
| `01.0951` | vanũ | anekārthatve |
| `01.0952` | vāhṛ̃\ | prayatne |
| `01.0957` | ṭubhrājṛ̃\ | dīptau |
| `01.0958` | ṭubhrāśṛ̃\ | dīptau |
| `01.0959` | ṭubhlāśṛ̃\ | dīptau |
| `01.0960` | syamũ | śabde |
| `01.0963` | ṣamã | avaikalye |
| `01.0964` | ṣṭamã | avaikalye |
| `01.0967` | jalã | ghātane |
| `01.0968` | ṭalã | vaiklavye |
| `01.0969` | ṭvalã | vaikalye |
| `01.0972` | ṇalã | gandhe bandhane ca |
| `01.0973` | palã | gatau |
| `01.0974` | balã | prāṇane dhānyāvarodhane ca |
| `01.0975` | pulã | mahattve |
| `01.0976` | kulã | saṃstyāne bandhuṣu ca |
| `01.0977` | śalã | gatau |
| `01.0978` | hulã | gatau hiṃsāyāṃ saṃvaraṇe ca |
| `01.0980` | kṣalã | sañcalane |
| `01.0987` | dvṛ\ | sthagane |
| `01.0998` | ancũ^ | gatau yācane ca |
| `01.0999` | acũ^ | gatau yācane ca |
| `01.1000` | acĩ^ | gatau yācane ca |
| `01.1003` | catẽ^ | yācane |
| `01.1007` | medṛ̃^ | medhāhiṃsanayoḥ saṅgame ca |
| `01.1010` | midhṛ̃^ | medhāhiṃsanayoḥ |
| `01.1011` | medhṛ̃^ | medhāhiṃsanayoḥ saṅgame ca |
| `01.1012` | ṇidṛ̃^ | kutsāsannikarṣayoḥ |
| `01.1013` | ṇedṛ̃^ | kutsāsannikarṣayoḥ |
| `01.1017` | ũbundĩ^r | niśāmane |
| `01.1022` | cīpṛ̃^ | ādānasaṃvaraṇayoḥ |
| `01.1029` | asã^ | gatidīptyādāneṣu |
| `01.1038` | bhlakṣã^ | ādānasaṃvaraṇayoḥ |
| `01.1059` | ṣṭyai\ | śabdasaṅghātayoḥ |
| `01.1060` | khai\ | khadane |
| `01.1063` | ṣai\ | kṣaye |
| `01.1070` | õvai\ | śoṣaṇe |
| `01.1071` | ṣṭai\ | veṣṭane śobhāyāṃ ca |
| `01.1072` | ṣṇai\ | veṣṭane śobhāyāṃ ca |
| `01.1084` | hvṛ\ | saṃvaraṇe |
| `01.1089` | dhvṛ\ | hūrchane |
| `01.1091` | ṣu\ | prasavaiśvaryayoḥ |
| `01.1094` | du\ | gatau |
| `01.1097` | jri\ | abhibhave (nyūnībhavane nyūnīkaraṇe ca) |
| `01.1098` | jṛ\ | gatau |
| `01.1100` | gu\ṅ | avyakte śabde |
| `01.1102` | u\ṅ | śabde |
| `01.1103` | ku\ṅ | śabde |
| `01.1104` | khu\ṅ | śabde |
| `01.1105` | gu\ṅ | śabde |
| `01.1106` | ghu\ṅ | śabde |
| `01.1107` | ṅu\ṅ | śabde |
| `01.1109` | jyu\ṅ | gatau |
| `01.1110` | chyu\ṅ | gatau |
| `01.1111` | pru\ṅ | gatau |
| `01.1113` | klu\ṅ | gatau |
| `01.1114` | ru\ṅ | gatiroṣaṇayoḥ |
| `01.1115` | dhṛ\ṅ | avabandhane vidhvaṃsane ca |
| `01.1122` | mūṅ | bandhane |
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
| `06.0036` | dṛpã | utkleśe |
| `06.0037` | stṛnhū̃ | hiṃsāyām |
| `06.0039` | dṛnphã | utkleśe |
| `06.0066` | ṣurã | aiśvaryadīptyoḥ |
| `06.0073` | vṛhū̃ | udyamane |
| `06.0074` | bṛhū̃ | udyamane |
| `06.0075` | tṛhū̃ | hiṃsāyām |
| `06.0076` | stṛhū̃ | hiṃsāyām |
| `06.0077` | tṛnhū̃ | hiṃsāyām |
| `06.0079` | miṣã | spardhāyām |
| `06.0080` | kilã | śvaityakrīḍanayoḥ |
| `06.0081` | tilã | snehane |
| `06.0082` | cilã | vasane |
| `06.0083` | calã | vilasane vikasane ca |
| `06.0084` | ilã | svapnakṣepaṇayoḥ |
| `06.0085` | vilã | saṃvaraṇe |
| `06.0087` | ṇilã | gahane |
| `06.0088` | hilã | bhāvakaraṇe |
| `06.0089` | śilã | uñche |
| `06.0090` | ṣilã | uñche |
| `06.0094` | puṭã | saṃśleṣaṇe |
| `06.0096` | gujã | śabde |
| `06.0098` | ḍipã | kṣepe |
| `06.0099` | churã | chedane |
| `06.0101` | muṭã | ākṣepamardanayoḥ |
| `06.0103` | tuṭã | kalahakarmaṇi |
| `06.0107` | juṭã | bandhane |
| `06.0108` | kaḍã | made |
| `06.0109` | luṭã | saṃśleṣaṇe |
| `06.0110` | luṭhã | saṃśleṣaṇe |
| `06.0112` | kṛḍã | ghanatve |
| `06.0119` | khuḍã | saṃvaraṇe |
| `06.0123` | spharã | sañcalane |
| `06.0124` | sphalã | sañcalane |
| `06.0129` | bhṛḍã | nimajjane |
| `06.0138` | pṛ\ṅ | vyāyāme |
| `06.0140` | ri\ | gatau |
| `06.0141` | pi\ | gatau |
| `06.0159` | vichã | gatau |
| `06.0174` | phulã | sañcalane |
