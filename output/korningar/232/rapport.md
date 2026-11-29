# AVSLUTSRAPPORT Session 232

## MS — baslinje

Status: OK

```
$ git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Already up to date.
0ec96769f653fe9079ee4e69970b4243efca9510
0ec96769f653fe9079ee4e69970b4243efca9510
```

output/ko/231/KLAR finns:

```
$ ls output/ko/231/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

SAKNAS per serie i inbox/dop/rokror_218.csv:

```
TOTALT SAKNAS: 40
  F 100 : 4
  F 105 : 8
  F 134 : 1
  F 135 : 1
  F 136 : 1
  F 137 : 1
  F 164 : 1
  F 165 : 1
  F 166 : 1
  F 167 : 2
  F 171 : 1
  F 174 : 2
  F 176 : 2
  F 200 V2 : 2
  F 205 V2 : 2
  F 405 : 1
  F 500 : 2
  F 520 : 2
  F 620 : 4
  I 320 FRL : 1
```

SELECT mot Neon bekräftar att de 40 fortfarande saknar `specs.rokror_diameter_mm`:

```
DB-rader utan rokror: 40
första 3:
  {'id': 'b1c1c214-5a70-4783-921c-56a0c255bfc5', 'varumarke': 'Jøtul', 'modell': 'F 100 ECO 2 LL'}
  {'id': '74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f', 'varumarke': 'Jøtul', 'modell': 'F 100 ECO 2 LL SE'}
  {'id': 'ab255dd2-c278-46da-9526-b7d6a7c95724', 'varumarke': 'Jøtul', 'modell': 'F 100 ECO.2 LL'}
```

Nyckelord: BASLINJE.

## MT — hämtning

Status: OK

Max länk (status 200, 12 391 211 bytes, `%PDF-1.5`):

```
$ python3 -c '... requests.get(... MANUAL_F_100_ECO.2_P00_UK_FR_ES_IT_NL_DE_EN16510.pdf ...)'
status: 200
bytes: 12391211
magic: b'%PDF-1.5'
```

Nytt skript `scripts/hamta_jotulgroup_232.py` hämtade 10 unika PDF:er under `inbox/dop/jotul/`; manifest skrivs till `inbox/dop/jotul/jotulgroup_dokument.csv` (19 rader) med sha256 per URL:

```
$ bash scripts/k.sh python3 scripts/hamta_jotulgroup_232.py
Manifest-rader: 19
  OK 18358925 e5cd76685aa1 MANUAL_F_620_P04_EN16510_NO.pdf
  OK 8107847 bf21bd16fb44 MANUAL_F_165_F_167_P00_EN16510_NORDIC.pdf
  OK 19489562 c75d6a7d7b52 Manual_F_130_EN16510_P01_NO_DK_SE_FI.pdf
  OK 13264463 1fcae3adce40 Manual_F520_P04_Norden_EN16510.pdf
  OK 5268855 c9ae4c23b46f Manual_F_105_R_EN16510_P01_NO_DK.pdf
  OK 25135560 83afead03041 Manual_F_500_ECO_P02_NO_DK_SE_FI_EN16510.pdf
  OK 12391211 07005cde7fcc MANUAL_F_100_ECO.2_P00_UK_FR_ES_IT_NL_DE_EN16510.pdf
  OK 9653258 6bc1647de058 MANUAL_F_170_P00_EN16510_NO.pdf
  OK 55280108 8659ce202815 MANUAL_F_200_V2_F_205_V2_EN16510-P01.pdf
  OK 30452881 c52c385eca51 MANUAL_F_405_P02_NO_DK_SE_FI_EN16510.pdf
Manifest skrivet: /Users/max/StartKlart/inbox/dop/jotul/jotulgroup_dokument.csv
Totalt anrop (natverk): 10
```

Anrop-logg (10 rader, alla status 200):

```
$ wc -l output/korningar/232/anrop.txt
      10 output/korningar/232/anrop.txt
2026-10-21T04:22:15Z	200	https://documents.jotulgroup.com/documents/B21063456/documents/3189218353/MANUAL_F_620_P04_EN16510_NO.pdf
2026-10-21T04:22:17Z	200	https://documents.jotulgroup.com/documents/B30044116/documents/379703569/MANUAL_F_165_F_167_P00_EN16510_NORDIC.pdf
2026-10-21T04:22:20Z	200	https://documents.jotulgroup.com/documents/B30049160/documents/828913272/Manual_F_130_EN16510_P01_NO_DK_SE_FI.pdf
2026-10-21T04:22:23Z	200	https://documents.jotulgroup.com/documents/B30049347/documents/6301377/Manual_F520_P04_Norden_EN16510.pdf
2026-10-21T04:22:26Z	200	https://documents.jotulgroup.com/documents/B30050005/documents/2793423397/Manual_F_105_R_EN16510_P01_NO_DK.pdf
2026-10-21T04:22:29Z	200	https://documents.jotulgroup.com/documents/B30058691/documents/13230468/Manual_F_500_ECO_P02_NO_DK_SE_FI_EN16510.pdf
2026-10-21T04:22:32Z	200	https://documents.jotulgroup.com/documents/B30059881/documents/3151900968/MANUAL_F_100_ECO.2_P00_UK_FR_ES_IT_NL_DE_EN16510.pdf
2026-10-21T04:22:34Z	200	https://documents.jotulgroup.com/documents/B30062948/documents/3187944752/MANUAL_F_170_P00_EN16510_NO.pdf
2026-10-21T04:22:38Z	200	https://documents.jotulgroup.com/documents/B30067015/documents/2550221083/MANUAL_F_200_V2_F_205_V2_EN16510-P01.pdf
2026-10-21T04:22:42Z	200	https://documents.jotulgroup.com/documents/B30067510/documents/899701623/MANUAL_F_405_P02_NO_DK_SE_FI_EN16510.pdf
```

Nyckelord: jotulgroup.

## MU — provlista

Status: OK

`scripts/hamta_rokror_nobb.py --session 232 --inga-nat --verbose` producerar `inbox/dop/rokror_232.csv`:

```
Jotul-rader utan rokror: 40
Skrivet: /Users/max/StartKlart/inbox/dop/rokror_232.csv
  FORSLAG: 37
  OSAKER: 2
  SAKNAS: 1
```

Per serie:

```
Totalt rader: 40
Status: {'FORSLAG': 37, 'OSAKER': 2, 'SAKNAS': 1}
  F 100 : {'FORSLAG': 4}
  F 105 : {'FORSLAG': 8}
  F 134 : {'FORSLAG': 1}
  F 135 : {'FORSLAG': 1}
  F 136 : {'FORSLAG': 1}
  F 137 : {'FORSLAG': 1}
  F 164 : {'OSAKER': 1}
  F 165 : {'FORSLAG': 1}
  F 166 : {'OSAKER': 1}
  F 167 : {'FORSLAG': 2}
  F 171 : {'FORSLAG': 1}
  F 174 : {'FORSLAG': 2}
  F 176 : {'FORSLAG': 2}
  F 200 V2 : {'FORSLAG': 2}
  F 205 V2 : {'FORSLAG': 2}
  F 405 : {'FORSLAG': 1}
  F 500 : {'FORSLAG': 2}
  F 520 : {'FORSLAG': 2}
  F 620 : {'FORSLAG': 4}
  I 320 FRL : {'SAKNAS': 1}
```

Rader med OSAKER eller SAKNAS:

```
Rader med OSAKER eller SAKNAS:
  OSAKER F 164 flaggor='variant_ej_i_dokument'
  OSAKER F 166 flaggor='variant_ej_i_dokument'
  SAKNAS I 320 FRL flaggor=''
```

Fem stickprov FORSLAG med källrad ordagrant:

```
5 stickprov FORSLAG:
  F 100 ECO 2 LL 150 mm
    kalla: Diameter of the fl ue gas outlet 150/125 mm
  F 100 ECO 2 LL SE 150 mm
    kalla: Diameter of the fl ue gas outlet 150/125 mm
  F 100 ECO.2 LL 150 mm
    kalla: Diameter of the fl ue gas outlet 150/125 mm
  F 100 ECO.2 LL SE 150 mm
    kalla: Diameter of the fl ue gas outlet 150/125 mm
  F 105 B 125 mm
    kalla: Røykrørsdimensjon 125 mm
```

Nya tester:

```
$ python3 -m pytest tests/test_rokror_jotulgroup_232.py -q
..............                                                           [100%]
14 passed in 0.27s
```

Befintliga rokror-tester fortsätter passera:

```
$ python3 -m pytest tests/test_hamta_rokror_nobb.py tests/test_hamta_rokror_215.py tests/test_hamta_rokror_217.py -q
...............................                                          [100%]
31 passed in 6.14s
```

Nyckelord: rokror_232.csv.

## MV — avslut

Status: AVVIKELSE (hela sviten föll 35 av 2417; retry individuellt gav 17 kvar — alla Playwright-tester som flaggas i STATUS.md "Kända rester" som miljöbundna).

Hela sviten:

```
$ python3 -m pytest tests/ -q > /tmp/svit_232.log 2>&1
35 failed, 2417 passed, 1 skipped, 54 warnings in 3068.80s (0:51:08)
```

Omkörning av bara de 35 fallna, i en process:

```
$ python3 -m pytest <35 fallna> -q
17 failed, 18 passed, 1 warning in 1179.17s (0:19:39)
```

Spot-check: `test_rokror_forifyllning_211::test_modell_utan_kalla_oforandrad` som föll i båda körningar passerar i enskild körning:

```
$ python3 -m pytest tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad -v
tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad PASSED [100%]
======================== 1 passed, 1 warning in 15.25s =========================
```

Alla kvarvarande fail är Playwright (`playwright._...`). Förväntat enligt STATUS.md "Kända rester" (session 115/116). Ingen session 232-kodändring rör frontend eller Playwright-tester.

Docs-storlek passerar:

```
$ wc -c STATUS.md CLAUDE.md docs/ref/rokror_dop_tackning.md
   15085 STATUS.md
   29992 CLAUDE.md
   21294 docs/ref/rokror_dop_tackning.md
```

Docs-commit med STATUS.md i samma commit:

```
$ git log --oneline -3
bd634cc docs: uppdatera CLAUDE.md och STATUS.md
0ec9676 docs: uppdatera CLAUDE.md och STATUS.md
a0b28e9 docs: uppdatera CLAUDE.md och STATUS.md
```

Push:

```
$ git push origin main
   0ec9676..bd634cc  main -> main
```

Spegla docs:

```
$ python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Server stoppad (port 8000 fri):

```
$ bash scripts/server.sh status
stoppad
```

Granska skrev `output/granskning/232.md`:

```
$ python3 scripts/granska.py --session 232 --bas 0ec9676 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/232.md
```

Fallna kommandon enligt granska (båda icke-fatala):

```
- 2026-10-21T06:16:22Z  exit=141
  cmd: bash -c pgrep -fla pytest\; echo "---"\; wc -l /tmp/svit_232.log\; echo "---"\; tail -20 /tmp/svit_232.log
- 2026-10-21T06:47:49Z  exit=1
  cmd: lsof -i :8000
```

Nyckelord: granska.

## Förslag

- Playwright-sviten föll miljöbundet. Förslag: lägg till en gemensam Playwright-fixture (session-scoped) i `tests/conftest.py` som startar en Chromium-process och återanvänder context — minskar både körtid och race-conditions. Nytta: stabilare retry; risk: ändrar laddningsordningen för befintliga Playwright-tester.
- `_matcha_med_variant` returnerar OSAKER för F 164 och F 166 trots att F 160-manualen listar dem i Energy Label. Förslag: komplettera `inbox/dop/jotul/jotulgroup_dokument.csv` med `ENERGY_LABEL_F_160_P03_EN16510_10052922.pdf` som extra manifest-källa (ingen MANUAL) så variant_fynd fångar F 164 och F 166. Nytta: 2 FORSLAG; risk: Energy Label är ett övergripande dokument utan Røykrørsdimensjon per modell — måste läsa in försiktigt.
- I 320 FRL (1 rad) saknar MANUAL på documents.jotulgroup.com. Max länk till `jotul.de/sites/deutsch/files/products/Manual_I 320 FRL_P05_DE.pdf` tyder på att Jøtul publicerar den regionalt. Förslag: lägg till `jotul.se` och `jotul.de` i allowed origins (efter Max OK) och fetch därifrån. Nytta: 1 FORSLAG; risk: utökar scrape-ytan utanför pilot-kommunerna.

## HEAD

- HEAD lokalt: `bd634cc7a15d5507dd9fec3ce9f77467a8b1fd79`
- origin/main: `bd634cc7a15d5507dd9fec3ce9f77467a8b1fd79`
- VPS: ej kontrollerad
