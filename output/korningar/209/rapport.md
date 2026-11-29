# AVSLUTSRAPPORT — Session 209

## IV — baslinje och kontroll före
Status: OK
Nyckelord: BASLINJE

```
$ git switch main && git pull --ff-only
Already on 'main'
Already up to date.
$ git rev-parse HEAD; git rev-parse origin/main
02075b534ef7db618ed8dec06284a8908315ece1
02075b534ef7db618ed8dec06284a8908315ece1
$ python3 scripts/baslinje.py --head 02075b534ef7db618ed8dec06284a8908315ece1
BASLINJE OK
$ ls output/ko/205/KLAR
output/ko/205/KLAR
```

Forslag_202.csv (13 FORSLAG, matchar tabellen i docs/ref/eldstad_vikt_saknas.md):
```
13
ae039dd4-d2ae-4922-94fe-f4c9d703c7e5 Contura 51 97.0
9ff386fc-bb60-4bf0-ac3a-7686b68bc2a8 Contura 510 97.0
4c3681a9-4225-4d22-aeaa-2d83eaac887f Contura 52 206.0
882194ac-6677-482a-82f7-d6b77b4667f7 Contura 620S 250.0
ad6deb7d-71ad-4f9f-b50d-7bb126cff700 Contura 620T 250.0
824fcb0c-b1c2-4c3d-97ae-f2643d4507de Contura 660T 270.0
2d7d7e82-65c4-4f25-adaa-a3485bba0ef1 Contura 810 Classic 75.0
55cee337-d7e0-4688-bc45-1f69a8363337 Contura i8 Cosi Low 100.0
504007e4-b12e-4dc9-8f8c-5da4fe7b9943 Contura i8 FS R 100.0
1752bf0b-a35b-4378-8e8d-ab3b3c57b339 Jotul F 163 C 115.0
5ae9e72c-3a3d-4294-bb92-bbf80aec025a Jotul F 176 182.7
fe3fb4a4-400c-47e9-9d4c-649d04dae67b Jotul F 520 HT 170.0
660e1cab-b183-44e4-8382-aba9588e56af Jotul I 320 FRL 180.0
```

SELECT nuvarande vikt_kg for de 13 (ska vara None, fore.json skriven):
```
ae039dd4... Contura 51 vikt= None
9ff386fc... Contura 510 vikt= None
4c3681a9... Contura 52 vikt= None
882194ac... Contura 620S vikt= None
ad6deb7d... Contura 620T vikt= None
824fcb0c... Contura 660T vikt= None
2d7d7e82... Contura 810 Classic vikt= None
55cee337... Contura i8 Cosi Low vikt= None
504007e4... Contura i8 FS R vikt= None
1752bf0b... Jotul F 163 C vikt= None
5ae9e72c... Jotul F 176 vikt= None
fe3fb4a4... Jotul F 520 HT vikt= None
660e1cab... Jotul I 320 FRL vikt= None
rows: 13
skrev fore.json
```

## IW — torrkörning
Status: OK
Nyckelord: torrkörning

```
$ python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv
Laser fran inbox/vikt/forslag_202.csv...
Rader i CSV: 73

Summering:
  EJ_HITTAD: 60
  FORSLAG: 13

FORSLAG per varumarke/en_standard:
  Contura    EN 13229:2001             1
  Contura    EN 13240:2001             6
  Contura    EN 16510-2-1:2022         1
  Contura    EN 16510-2-2:2022         1
  Jotul      EN 13229                  1
  Jotul      EN 13240:2001             2
  Jotul      EN 13240:2003             1

FORSLAG > 400 kg (kvar som tunga): 0

FORSLAG per kalla_typ:
  anvisning_pdf: 9
  produktsida: 4

FORSLAG med flagga vikt_annan_standard: 0
FORSLAG med kalla_typ=aterforsaljare: 0

Exakt N for --apply --bekrafta: 13

Dry-run klar. Inga DB-andringar gjorda.
```

Exakt 13 rader skulle skrivas. Falt per rad: vikt_kg + kalla_falt.vikt_kg + vikt_kg_kalla + manuella_andringar + flaggor (via UPDATE i scripts/hamta_saknad_vikt.py:499-520).

## IX — skrivning och kontroll
Status: OK
Nyckelord: vikt_kg

Rakning fore skrivning:
```
{'tot': 270, 'med_vikt': 197, 'utan_vikt': 73}
```

Skrivning (kommandot under IX ordagrant, en gang):
```
$ python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv --apply --bekrafta 13
Laser fran inbox/vikt/forslag_202.csv...
Rader i CSV: 73
...
Exakt N for --apply --bekrafta: 13
Skriver 13 UPDATE...
Klart: 13 rader uppdaterade.
```

Kontroll efteråt (13 OK, kalla_falt=katalog, raknare):
```
Contura    51              vikt=97.0 (exp 97.0) kalla_falt=katalog OK
Contura    510             vikt=97.0 (exp 97.0) kalla_falt=katalog OK
Contura    52              vikt=206.0 (exp 206.0) kalla_falt=katalog OK
Contura    620S            vikt=250.0 (exp 250.0) kalla_falt=katalog OK
Contura    620T            vikt=250.0 (exp 250.0) kalla_falt=katalog OK
Contura    660T            vikt=270.0 (exp 270.0) kalla_falt=katalog OK
Contura    810 Classic     vikt=75.0 (exp 75.0) kalla_falt=katalog OK
Contura    i8 Cosi Low     vikt=100.0 (exp 100.0) kalla_falt=katalog OK
Contura    i8 FS R         vikt=100.0 (exp 100.0) kalla_falt=katalog OK
Jotul      F 163 C         vikt=115.0 (exp 115.0) kalla_falt=katalog OK
Jotul      F 176           vikt=182.7 (exp 182.7) kalla_falt=katalog OK
Jotul      F 520 HT        vikt=170.0 (exp 170.0) kalla_falt=katalog OK
Jotul      I 320 FRL       vikt=180.0 (exp 180.0) kalla_falt=katalog OK
EFTER: {'tot': 270, 'med_vikt': 210, 'utan_vikt': 60}
```

Forvantat: med_vikt 197 → 210 (+13), utan_vikt 73 → 60 (-13). Fick exakt det.

Tackning (`scripts/eldstad_matt_tackning.py`), vikt_kg-raden:
```
vikt_kg                      kg           209       65      134      470     0 (30-3000)
```
Max av de 13 vikter som skrevs: 270 kg (Contura 660T) — ingen > 400 kg. Konstruktionshandling påverkas inte.

## IY — avslut
Status: OK
Nyckelord: granska

Hela sviten mot standardserver (forsta korningen, 8 fallna):
```
8 failed, 2292 passed, 1 skipped, 54 warnings in 1803.43s (0:30:03)
FAILED tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
FAILED tests/test_mejl_ui.py::test_ui_a_mejl_sec_dold_nar_aktiv_false - playw...
FAILED tests/test_mejl_ui.py::test_ui_e_forhandsvisa_mockat_200_visar_bekr - ...
FAILED tests/test_mejl_ui.py::test_ui_g_generate_sparar_run_id_i_elddata - pl...
FAILED tests/test_pilotkommuner_180.py::test_eld_kommun_fem_alternativ_kundflode_0
FAILED tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta - playwr...
FAILED tests/test_steg3_nara_yttervagg.py::test_langt_ifran_gommer_ruta - pla...
FAILED tests/test_steg3_nara_yttervagg.py::test_saknar_varden_ingen_ruta - pl...
```

Alla 8 ar Playwright/UI-tester. Ingen ror vikt_kg eller de 13 produkt-id. Omkorning av exakt samma 20 tester (`test_knapp_efter_utskick`, `test_mejl_ui`, `test_pilotkommuner_180`, `test_steg3_nara_yttervagg`) separat efter skrivningen:
```
20 passed, 1 warning in 482.94s (0:08:02)
```

Slutsats: flaky Playwright-tester, inte orsakade av den nya datan. Inga tester andrade.

Docs:
- `docs/ref/eldstad_vikt_saknas.md`: rad `Inläst i registret 2026-10-19 (session 209).` under Hamtning-avsnittet.
- STATUS.md: ny rubrik `## ✅ Session 209 (2026-10-19) — 13 vikter inlästa i registret` overst (session 203 flyttad till arkiv). `Senast uppdaterad: 2026-10-19 (session 209)`.
- test_docs_storlek: 5 passed.

Commit och push:
```
$ git commit -m "data(session209): 13 vikter inlasta i registret"
[main ff75ab3] data(session209): 13 vikter inlasta i registret
 3 files changed, 26 insertions(+), 12 deletions(-)
$ git push origin main
   02075b5..ff75ab3  main -> main
```

Spegla docs + stopp + gallring:
```
$ python3 scripts/spegla_docs.py
Speglat 32 filer till /Users/max/StartKlart/output/docs
$ bash scripts/server.sh stop
$ bash scripts/server.sh status
stoppad
$ python3 scripts/gallra_lokalt.py --radera
Antal: 4
Raderade: 4
```

Granska:
```
$ python3 scripts/granska.py --session 209 --bas 02075b534ef7db618ed8dec06284a8908315ece1 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/209.md
```

Fallna kommandon (ur `output/granskning/209.md`):
- 2026-10-19T17:40:02Z — python3 -c (inline SELECT efter apply) — SyntaxError: unterminated string literal; samma kontroll kordes direkt dare med `/tmp/kontroll_209.py` och gav vantade utdata.
- 2026-10-19T17:50:57Z — python3 -m pytest tests/ -q --no-header — 8 Playwright-fail, alla passerade vid omkorning (se ovan).
- 2026-10-19T18:22:21Z — lsof -nP -iTCP:8000 -sTCP:LISTEN — exit=1 betyder ingen lyssnare på port 8000 (= server stoppad).

VPS: ej kontrollerad (inga serverkommandon).

## HEAD
```
HEAD lokalt: ff75ab3b7556dfa4450e58b5b3acccbc34d62eb4
origin/main: ff75ab3b7556dfa4450e58b5b3acccbc34d62eb4
VPS: ej kontrollerad
```

## Förslag
1. `inbox/vikt/forslag_202.csv` kan flyttas till `inbox/vikt/arkiv_202.csv` sa att framtida sessioner inte tror att 13 nya FORSLAG vantar pa `--apply`.
2. 60 verifierade eldstader saknar fortfarande vikt — en session 20X-skorda-script som laser produktsidorna (`jotul.com`, `contura.eu`) i stallet for anvisnings-PDF kan tacka de flesta Jotul + Contura utan EN 15250.
3. `scripts/hamta_saknad_vikt.py` loggar inte produkt-id for FORSLAG innan `--apply` — en `--torr-visa-ids`-flagga vore nyttig vid granskning.
