# AVSLUTSRAPPORT session 126

## T1 — baslinje
OK.
```
BASLINJE OK
c79625d docs: uppdatera CLAUDE.md och STATUS.md
a7df70d feat(loggskydd+server+ko): server.sh, k.sh/granska loggsparrar, bevakaren AVBRUTEN, --rokkanal
1e976ef docs: uppdatera CLAUDE.md och STATUS.md
Filesystem       Size   Used  Avail Capacity iused     ifree %iused  Mounted on
/dev/disk1s5s1  233Gi  8.7Gi   37Gi    19%  356882 390527400    0%   /
482M    output
```

## T2 — fasadkravet ur en funktion
OK.
a) Platser som avgor fasadritning-krav fore andringen:
- Steg 2 (JS): `static/js/eldstad.js:109-112` (`fasadTyper.indexOf(val) >= 0`), gommer sektionen `#eld-fasad-upload-sec`.
- saknade_handlingar: `startklart/mejl/upload.py:_handling_niva` (`fasad_rokkanal_typer`-kontroll, rad 89-105) + fallbacken i `saknade_handlingar` (rad 273-293) som anvande faltets `lage`.
- Resultatsidan: `startklart/routes/eldstad.py:887-903` (anropar `saknade_handlingar`, lagger till i `warnings`/`extra_notes` + fasad_text).
- Guiden: `startklart/mejl/upload.py:upload_rader` (via `_bilagor_rader`-liknande konsumenter i `kundguide._bilagor_steg`) + `_injicera_saknade`.
- Mejlet: `startklart/mejl/byggare.py:_bilagor_rader` (rad 57-77) laser upload_rader och plockar ut saknas-rader.
- Zip-paketet: `startklart/routes/eldstad.py:668` (`rokkanal_typ in _krav['fasad_rokkanal_typer']`) avgjorde om fasadritning_<N>.pdf lades till i zip.

b) Efter andringen avgor `startklart/rules/fasad.py:fasadritning_niva(kommun_kod, rokkanal_typ, arendetyp)` krav. Funktionen laser kommunens `bilagor.falt` (eller `_BILAGOR_*_ELDSTAD` i `kommunkrav.py` / `byggr.steg[arendetyp].5_bilagor`) och returnerar 'kravs'/'valfri' om fasad finns med dar; annars fallback till `fasad_rokkanal_typer`. `/api/actions/kommunkrav/{kod}` ger `fasadritning_niva_per_rokkanal` (dict rokkanal -> 'kravs'/null) — webbsidan laser den direkt och ingen regel ligger kvar i JS. `_handling_niva` och `routes/eldstad.py:668` delegeras till funktionen.

c) Tabellen fore andringen (ur nuvarande saknade_handlingar innan refaktorn): fasad = kravs for alla fem pilotkommuner × alla tre rokkanal-typer. Tabellen efter andringen ur `fasadritning_niva`: samma — 'kravs' for alla kommun × rokkanal. Resultatsidan oforandrad; de ar lika.

d) Steg 2 vs Observera (riktig korning, KUNDFLODE=1 MEJL_AKTIV=0, rokkanal befintlig):
```
=== 0160 ===
--- falt_steg2 (fasad) ---
FASADRITNING(AR) *
--- Observera (fasad) ---
Fasadritning saknas — fasadritning som redovisar skorstenen Ladda upp fasadritning
=== 0188 ===
--- falt_steg2 (fasad) ---
FASADRITNING(AR) *
--- Observera (fasad) ---
Fasadritning saknas — minst 2 fasadritningar (skala 1:100) som visar skorstenens placering och utformning Ladda upp fasadritning
=== 0115 ===
--- falt_steg2 (fasad) ---
FASADRITNING(AR) *
--- Observera (fasad) ---
Fasadritning saknas — fasadritning i skala 1:100 med skorstenens placering (kommunen kräver oavsett rökkanal-typ) Ladda upp fasadritning
=== 0117 ===
--- falt_steg2 (fasad) ---
FASADRITNING(AR) *
--- Observera (fasad) ---
Fasadritning saknas — fasadritning som visar skorstenens placering och utseende Ladda upp fasadritning
=== 0162 ===
--- falt_steg2 (fasad) ---
FASADRITNING(AR) *
--- Observera (fasad) ---
Fasadritning saknas — fasadritning som visar alla fasader som påverkas av skorstenens placering Ladda upp fasadritning
```
Nya tester: `tests/test_fasad_niva.py` (5).

## T3 — kallor for 0188 och 0115
OK.
0188 Norrtalje — fasadritning kravs vid befintlig rokkanal via:
- `startklart/data/byggr/0188.json:37-44` (`bilagelagen.fasad`): `"lage": "kravs"`, `lage_kalla={"belagg_typ":"citat","url":"https://service.norrtalje.se/PBL","citat":"Fasadritning i skala 1:100"}`.
- `startklart/rules/kommunkrav.py:477-494` (`_NORRTALJE_ELDSTAD`): `fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']`, `fasad_text='minst 2 fasadritningar (skala 1:100) som visar skorstenens placering och utformning'`, `fasad_kalla={'url':'https://www.norrtalje.se/sjalvservice/bygga-bo-miljo/anmalan-om-atgard/','sida':4,'dokument':'anmalan-pbl.pdf'}`.

0115 Vallentuna — fasadritning kravs vid befintlig rokkanal via:
- `startklart/data/byggr/0115.json:14-21` (`bilagelagen.fasad_planritning`): `"lage":"kravs"`, `lage_kalla={"belagg_typ":"citat","url":"https://byggabo.vallentuna.se/VA-PBL","citat":"Fasad/planritning"}`.
- `startklart/data/byggr/0115.json:252` (`bilagor.obs`): "Kommunens webbsida kräver: situationsplan, planritning, fasadritning, DoP eldstad, DoP skorsten, kontrollplan".
- `startklart/rules/kommunkrav.py:516-544` (`_VALLENTUNA_ELDSTAD`): `fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']`, `fasad_text='fasadritning i skala 1:100 med skorstenens placering (kommunen kräver oavsett rökkanal-typ)'`, `fasad_kalla={'url':'https://www.vallentuna.se/bygga-bo-och-miljo/bygga-nytt-andra-riva/behover-jag-bygglov/eldstad--installation-eller-vasentlig-andring/','dokument':'vallentuna.se eldstad-sida'}`.

Bada kommuner har alltsa citat fran e-tjanstens bilagor-sida/webbsida men ingen explicit stodtext om att undantaget skulle galla just befintlig rokkanal. Beslut om huruvida befintlig rokkanal utloser fasadritning avgors inte har.

## T4 — Danderyds situationsplan i zip
OK.
a) Fore andringen (session 125 S6 d) saknade 0162:s zip Situationsplan.pdf (`output/e2e_125/0162/zip.txt` hade 4 filer). Efter andringen tar `startklart/routes/eldstad.py:_plan_zip_entries` inte langre bort dokumentpaths for `lage=ej_tillamplig`, s\u00e5 situationsplanen fangas av fallback-loopen. Zip-lista for alla fem kommuner efter andringen (rokkanal befintlig):
```
=== 0160 ===
    49917  kundguide.pdf
  1084437  1_Situationsplan.pdf
    20878  2_Planritning.pdf
   537334  3_Prestandadeklaration_eldstad.pdf
     2779  4_Kontrollplan.pdf
=== 0188 ===
    50091  kundguide.pdf
  1336172  1_Situationsplan.pdf
    20652  2_Planritning.pdf
   537334  3_Prestandadeklaration_eldstad.pdf
     2783  4_Kontrollplan.pdf
=== 0115 ===
    49925  kundguide.pdf
    19559  1_Planritning.pdf
  1260555  2_Situationsplan.pdf
   537334  3_Prestandadeklaration_eldstad.pdf
     2779  4_Kontrollplan.pdf
=== 0117 ===
    50461  kundguide.pdf
    19917  1_Planritning.pdf
   537334  2_Prestandadeklaration_eldstad.pdf
  1353158  3_Situationsplan.pdf
     2789  4_Kontrollplan.pdf
=== 0162 ===
    50268  kundguide.pdf
    20010  1_Planritning.pdf
     2775  2_Kontrollplan.pdf
   537334  3_Prestandadeklaration_eldstad.pdf
  1059981  4_Situationsplan.pdf
```
Ovriga fyra kommuner oforandrade; 0162 har nu `4_Situationsplan.pdf` (ny jamfort med session 125).

b) AVVIKELSE: 0162:s `bilagor.falt` i `startklart/data/byggr/0162.json:287-289` har `{"logiska_nycklar": ["situationsplan"], "lage": "ej_tillamplig"}` utan field_def_id — kommunens checklista har inte ett "ovrigt"-falt att pekа pa heller. `kundguide.pdf`/guiden tar darfor inte med ett eget steg om situationsplanen for 0162. Situationsplanen finns i zip:en (via fallback) och i mejlets bilagor-rader (via `upload_rader`-tillagget for ej_tillamplig-rader med filer) men guiden skriver inget steg om att ladda upp den. 0162.json andras inte i den har sessionen (kommunernas krav andras inte).

c) `startklart/mejl/upload.py:upload_rader` tar nu med `ej_tillamplig`-rader som har filer (resterande kommuner oforandrade). Darmed matchar mejlets bilagor-rader fortfarande zip-medlemmarna. Tester som faller om de inte matchar: `tests/test_bilagor_rakn_k4.py::test_zip_count_lika_med_mejlets_bilagor[0162]` (fallet innan patch, passerar efter).

## T5 — bevakaren och PAGAR utan PID
OK.
a) `scripts/ko/bevakare.py:_kontroller_vid_anrop` behandlar PAGAR utan PID som pagaende om `output/korningar/<NNN>/claude*.jsonl` andrats senaste 10 min eller en claude-process med cwd lika med `_claude_cwd()` lever (`_claude_lever_pa_korning`); forst darefter skrivs AVBRUTEN med orsaken "PAGAR saknar PID och ingen claude-process aktiv".

b) `_skriv_klar` doper om befintlig AVBRUTEN till `AVBRUTEN_FEL` innan `KLAR` skrivs. `_lista_jobb` undantar nu ocksa `AVBRUTEN_FEL`.

c) `output/ko/125/AVBRUTEN` dopt om till `AVBRUTEN_FEL`; 124 behaller `AVBRUTEN`:
```
AVBRUTEN_FEL
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

d) `_skriv_forslag(nnn)` plockar Forslag-raderna ur `output/korningar/<NNN>/rapport.md` (en rad per forslag, utan numrering) och skriver dem till `output/korningar/<NNN>/forslag.md`. Tom fil om avsnittet saknas. Anropas i `_efterarbete` efter `_skriv_klar`.

e) Tester: 5 nya i `tests/test_bevakare_avbruten.py`:
- `test_pagar_utan_pid_med_fersk_jsonl_lamnas_vara`
- `test_pagar_utan_pid_utan_fersk_jsonl_ger_avbruten`
- `test_klar_pa_avbruten_koerning_dopar_om_till_avbruten_fel`
- `test_forslag_md_skrivs_fran_rapport`
- `test_forslag_md_tom_nar_rapport_saknar_forslag`

```
AVBRUTEN_FEL
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

## T6 — gallring av output/
OK.
a) Fore:
```
482M    output
     139
```
b/c) `scripts/gallra_126.py` tar bort mappar `eldstad_/rivning_/solceller_/lahall_` aldre an 2 dagar och `e2e_<N>` (ej `e2e_prod_`) med N<120. Behaller alltid `e2e_prod_*`, `spec`, `docs`, `granskning`, `korningar`, `ko`, `pilotklart`, `mockups`. Listan skrevs forst till `output/gallring_126.txt` och visades:
```
7.6M    /Users/max/StartKlart/output/e2e_100
400K    /Users/max/StartKlart/output/e2e_101
8.4M    /Users/max/StartKlart/output/e2e_102
12M     /Users/max/StartKlart/output/e2e_104
72K     /Users/max/StartKlart/output/e2e_105
12K     /Users/max/StartKlart/output/e2e_106
12M     /Users/max/StartKlart/output/e2e_107
8.8M    /Users/max/StartKlart/output/e2e_108
2.3M    /Users/max/StartKlart/output/e2e_109
8.0K    /Users/max/StartKlart/output/e2e_110
3.3M    /Users/max/StartKlart/output/e2e_111
2.0M    /Users/max/StartKlart/output/e2e_112
164K    /Users/max/StartKlart/output/e2e_113
9.9M    /Users/max/StartKlart/output/e2e_117
7.6M    /Users/max/StartKlart/output/e2e_118
44K     /Users/max/StartKlart/output/e2e_92
80K     /Users/max/StartKlart/output/e2e_93
2.9M    /Users/max/StartKlart/output/e2e_95
820K    /Users/max/StartKlart/output/e2e_97
872K    /Users/max/StartKlart/output/e2e_98
2.4M    /Users/max/StartKlart/output/eldstad_lahall_12_9
1.7M    /Users/max/StartKlart/output/eldstad_lahäll_12_9
8.2M    /Users/max/StartKlart/output/eldstad_uddeboo_3_1
2.5M    /Users/max/StartKlart/output/lahall_12_9
2.0M    /Users/max/StartKlart/output/rivning_lahall_12_9
872K    /Users/max/StartKlart/output/rivning_lahäll_12_9
936K    /Users/max/StartKlart/output/solceller_lahäll_12_9
```
d) Efter:
```
384M    output
     113
Filesystem       Size   Used  Avail Capacity iused     ifree %iused  Mounted on
/dev/disk1s5s1  233Gi  8.7Gi   37Gi    19%  356882 391447120    0%   /
```

## T7 — korning, hela sviten och dokumenten
OK.
a) Server med KUNDFLODE=1 MEJL_AKTIV=0 (`bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_AKTIV=0`) -> `SERVER OK`. `scripts/e2e_prod.py --rokkanal befintlig --ut output/e2e_126/<kod>` for alla fem:
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_a5485ce0
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_40bbd3b4
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_6c160207
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_493319b7
e2e_prod OK, run_id=eldstad_danderyd_menja_6_9c72cee5
```
Fasad-raden i falt_steg2 och Observera i resultatsidan (gemensam ja/nej):
- 0160: step 2 `FASADRITNING(AR) *`; Observera `Fasadritning saknas — fasadritning som redovisar skorstenen`.
- 0188: step 2 `FASADRITNING(AR) *`; Observera `Fasadritning saknas — minst 2 fasadritningar ...`.
- 0115: step 2 `FASADRITNING(AR) *`; Observera `Fasadritning saknas — fasadritning i skala 1:100 ...`.
- 0117: step 2 `FASADRITNING(AR) *`; Observera `Fasadritning saknas — fasadritning som visar skorstenens placering ...`.
- 0162: step 2 `FASADRITNING(AR) *`; Observera `Fasadritning saknas — fasadritning som visar alla fasader ...`.
0162:s zip innehaller `4_Situationsplan.pdf` (1 059 981 bytes).

b) Hela sviten med server igang:
```
1931 passed, 19 skipped, 28 warnings in 400.56s (0:06:40)
```
Neon-vaktens felstrang i `logs/k.log`: `0` traffar. `pilotklart.py`: `Totalt: 5/5 PASS`. `sok_personnummer.py`: `Inga personnummer hittade.`. `kontrollera_integritet.py`: `RESULTAT: OK`. Server stoppad: `stoppad`.

c) CLAUDE.md: ny punkt om `fasadritning_niva` i "Regler i produkten som inte far brytas", utokat avsnitt om bevakaren (PAGAR utan PID, AVBRUTEN_FEL, forslag.md). STATUS.md: session 126 overst, "Kanda rester" uppdaterad (0188/0115-krav vid befintlig rokkanal vantar pa kallkontroll), session 123 flyttad till `docs/status_arkiv.md`. `docs/ref/eldstad_mejl.md`: nya avsnitt om fasadritning_niva och Danderyds situationsplan i zip. `docs/ref/tester.md`: nya tester for fasad_niva + utokat test_bevakare_avbruten. `head -20 STATUS.md`:
```
# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-10-12 (session 126)
```

## T8 — commits, granskning, spegling
OK.
Kod + push: commit `4fdd17e` `feat(fasad+zip+bevakare+gallring): fasadritning_niva, 0162 situationsplan, PAGAR utan PID, gallring 126` (9 filer, 401 insertions, 18 deletions). Docs + push: commit `44ecee2` `docs: uppdatera CLAUDE.md och STATUS.md` (5 filer, 43 insertions, 18 deletions).
```
commit 44ecee2e7732f5f84bceeb6f6a41fde56dea228c
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Mon Oct 12 14:21:01 2026 +0200

    docs: uppdatera CLAUDE.md och STATUS.md

 CLAUDE.md                |  3 ++-
 STATUS.md                | 33 +++++++++++++++++----------------
 docs/ref/eldstad_mejl.md |  8 ++++++++
 docs/ref/tester.md       |  3 ++-
 docs/status_arkiv.md     | 14 ++++++++++++++
 5 files changed, 43 insertions(+), 18 deletions(-)
stoppad
```
`python3 scripts/spegla_docs.py`:
```
Speglat 24 filer till /Users/max/StartKlart/output/docs
```
`git rev-parse HEAD origin/main`:
```
44ecee2e7732f5f84bceeb6f6a41fde56dea228c
44ecee2e7732f5f84bceeb6f6a41fde56dea228c
```
`scripts/granska.py --session 126 --bas c79625d`:
```
SKREV /Users/max/StartKlart/output/granskning/126.md
```
FALLNA KOMMANDON i `output/granskning/126.md` — alla tidsstampar:
```
2026-10-12T11:04:34Z  exit=2  bash scripts/baslinje.py --head c79625d (shebang-felkall, forekom nar skriptet forsoktes koras via bash istallet for python3)
2026-10-12T11:19:32Z  exit=2  python3 scripts/e2e_prod.py --rokkanal befintlig --ut output/e2e_126/0160 --kommun 0160 (saknade --bas; omkordes med --bas)
2026-10-12T11:22:48Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0188 --rokkanal befintlig --ut output/e2e_126/0188 (Playwright-timeout, raset itaget)
2026-10-12T11:25:01Z  exit=1  python3 -m pytest tests/ -q (2 fail innan refaktor; omkordes efter rattningar)
2026-10-12T11:31:43Z  exit=1  python3 -m pytest tests/test_fasad_niva.py tests/test_bilagor_rakn_k4.py -q
2026-10-12T11:41:38Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0160 --rokkanal befintlig --ut output/e2e_126/0160 (server stoppad; startades och omkordes)
2026-10-12T11:42:52Z  exit=1  python3 -m pytest tests/ -q (15 fail mellanlagе)
2026-10-12T11:49:33Z  exit=1  python3 -m pytest tests/test_saknade_handlingar_h3.py::test_kravs_matchar_mejl_och_guide_saknas -q
2026-10-12T11:50:14Z  exit=1  python3 -m pytest tests/test_saknade_handlingar_h3.py -q
2026-10-12T11:50:18Z  exit=1  python3 -m pytest tests/test_saknade_handlingar_h3.py::test_kravs_matchar_mejl_och_guide_saknas[invandig-0188] -q
2026-10-12T11:51:47Z  exit=1  python3 -m pytest tests/test_saknade_handlingar_h3.py tests/test_saknade_per_handling.py tests/test_eldstad_bristlista.py -q
2026-10-12T11:53:32Z  exit=1  python3 -m pytest tests/test_saknade_handlingar_h3.py tests/test_saknade_per_handling.py tests/test_eldstad_bristlista.py tests/test_fasad_niva.py tests/test_bilagor_rakn_k4.py -q
2026-10-12T12:02:52Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0160 --rokkanal befintlig --ut output/e2e_126/0160 (server stoppad av tidigare sviten; startades och omkordes)
2026-10-12T12:03:01Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0188 --rokkanal befintlig --ut output/e2e_126/0188 (server stoppad; omkordes)
2026-10-12T12:03:10Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0115 --rokkanal befintlig --ut output/e2e_126/0115 (server stoppad; omkordes)
2026-10-12T12:03:18Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0117 --rokkanal befintlig --ut output/e2e_126/0117 (server stoppad; omkordes)
2026-10-12T12:03:27Z  exit=1  python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0162 --rokkanal befintlig --ut output/e2e_126/0162 (server stoppad; omkordes)
2026-10-12T12:07:12Z  exit=1  bash -c grep -c "ANVAND INTE PRODUKTIONS-DB UNDER TESTER" logs/k.log (grep returnerar 1 vid noll traffar; svaret var 0 traffar vilket var det onskade)
```
Alla fallna kommandon omkordes framgangsrikt och svitens slutliga korning var gron.

HEAD lokalt / origin / VPS:
- HEAD lokalt: `44ecee2e7732f5f84bceeb6f6a41fde56dea228c`
- origin/main: `44ecee2e7732f5f84bceeb6f6a41fde56dea228c`
- VPS: `e0afc27` (oforandrad, kontrolleras inte).

## Forslag

- Guide + bilagelagen for 0162: inkludera situationsplan i kundguidens tabell (via ett ovrigt-falt eller egen notis) sa att zip, mejl och guide ar konsistenta.
- Kontrollera 0188 och 0115 fasadkrav vid befintlig rokkanal mot kommunernas egna sidor och ev. justera `lage` i bilagelagen; i dag saknas kallsats for just befintlig-fallet.
- Lagga till `_skriv_forslag` i granska.py sa att regenererade rapporter under korning kan uppdatera forslag.md utan att bevakaren maste koras om.
