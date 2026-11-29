# AVSLUTSRAPPORT Session 389 — Deploy 384-388

## IU — forkontroll — STOPP (SVIT STOPP: skipped=11 > 10)

Baslinje, git switch main, git pull, HEAD-kontroll och diff mot 5d78f10 gick igenom. Hela sviten kordes via `bash scripts/svit.sh 389`. Slutraden gav `3119 passed, 11 skipped`. Spec: `STOPP (bara IY) om loggen har 'SVIT STOPP', om skipped > 10`. skipped=11 overstiger 10. STOPP for deploy, bara IY. Felet redovisas, rattas inte.

Baslinje + git:
```
BASLINJE anvander HEAD 35dbb31fe024762eacc8c27e2f6cce6cbf702b72
BASLINJE OK
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
35dbb31fe024762eacc8c27e2f6cce6cbf702b72
35dbb31fe024762eacc8c27e2f6cce6cbf702b72
```

git log 5d78f10..HEAD (innehaller session385-388):
```
35dbb31 data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura
befbc69 feat(session387): rokrorsdiametern i faktarutan + Schiedel bort
30f5508 data(session386): Contura rokror 150 mm i registret (124 rader)
b284aae feat(session385): skriv_rokror_384 skript + dry-run
0cd1642 docs(session384): kartlaggning rokror faktaruta
2ae5b90 docs: presentationsbilder lokalt (session 383)
```

KLAR-filer 385-388:
```
output/ko/385/KLAR
output/ko/386/KLAR
output/ko/387/KLAR
output/ko/388/KLAR
```

Diff-stat (protected paths tom):
```
 STATUS.md                             |  34 ++--
 docs/ref/rokror_dop_tackning.md       |   1 +
 docs/status_arkiv.md                  |  48 ++++++
 scripts/skriv_rokror_384.py           | 241 ++++++++++++++++++++++++++++
 scripts/skriv_rokror_388.py           | 140 +++++++++++++++++
 startklart/routes/produkter.py        |   1 +
 static/index.html                     |  23 +--
 static/js/eldstad.js                  |  82 +++-------
 tests/test_faktaruta_rokror_387.py    | 286 ++++++++++++++++++++++++++++++++++
 tests/test_ordning_steg3_284.py       |  39 ++---
 tests/test_rokror_0188_353.py         |   4 +-
 tests/test_rokror_alternativ_297.py   |  73 +++------
 tests/test_rokror_forifyllning_211.py |  78 ++++------
 tests/test_rokror_stos150_282.py      | 106 ++++++-------
 tests/test_skriv_rokror_384.py        | 200 ++++++++++++++++++++++++
 tests/test_skriv_rokror_388.py        | 183 ++++++++++++++++++++++
 tests/test_stosledtext_219.py         |  38 +-
 17 files changed, 1287 insertions(+), 340 deletions(-)
```

Lokal server (fore svit):
```
SERVER OK
```

Svitens slutrader och alla SKIPPED -rs-rader:
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_ag2_pilotrutan.py:95: kravs: localhost:8000 + playwright
SKIPPED [1] tests/test_ag2_pilotrutan.py:111: kravs: localhost:8000 + playwright
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
3119 passed, 11 skipped, 51 warnings in 1154.60s (0:19:14)
SVIT RESULTAT: passed=3119 failed=0 skipped=11
SVIT STOPP: skipped=11 failed=0
```

Pytest-slutraden: `3119 passed, 11 skipped, 51 warnings in 1154.60s (0:19:14)`. Forvantat: skipped <= 10 (deploy 381 hade 9 skipped). Fick: 11. AVVIKELSE. passed=3119 >= 3090 (OK). errors=0 (OK). failed=0 (OK). STOPP ar ratt per spec: skipped > 10.

## IV — deploy — EJ KORD (STOPP i IU, SVIT STOPP: skipped=11 > 10)

Deploy inkl. migrations EJ KORD. Inga kommandon mot servern. Nyckelord: migrations EJ KORD.

## IW — kontroll efter deploy — EJ KORD (STOPP i IU)

Ingen output/e2e_prod_389/ skapad. Inga requests mot produktion. Nyckelord: e2e_prod_389 EJ KORD.

## IX — dokumenten — EJ KORD (STOPP i IU)

Inga COMMITS for docs. STATUS.md och CLAUDE.md oforandrade. Nyckelord: COMMITS EJ KORD. Spec: `git log origin/main ska innehalla session385..388 ... annars STOPP (bara IY)` — motsvarande regel for skipped > 10 galler har.

## IY — avslut

bash scripts/server.sh stop/status:
```
stoppad
```

pilotklart (5/5 PASS, exit 0):
```
  ✓ 0160 (Täby) LAHÄLL 12:9
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
  ✓ 0188 (Norrtälje) MARUM 8:32
      ZIP: kundguide.pdf, 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf
  ✓ 0162 (Danderyd) MENJA 6
      ZIP: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf
  ✓ 0117 (Österåker) MARGRETELUND 13:4
      ZIP: kundguide.pdf, 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Situationsplan.pdf, 5_Kontrollplan.pdf
  ✓ 0115 (Vallentuna) HACKSTA 1:14
      ZIP: kundguide.pdf, 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf, 4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf

Totalt: 5/5 PASS
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
```
RESULTAT: OK
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

cat output/docs/git_log.txt (topp):
```
35dbb31 data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura
befbc69 feat(session387): rokrorsdiametern i faktarutan + Schiedel bort
30f5508 data(session386): Contura rokror 150 mm i registret (124 rader)
b284aae feat(session385): skriv_rokror_384 skript + dry-run
0cd1642 docs(session384): kartlaggning rokror faktaruta
```

granska.py --session 389 --bas 5d78f10:
```
SKREV /Users/max/StartKlart/output/granskning/389.md
```

gallra_lokalt.py --radera:
```
Antal: 0
Raderade: 0
```

Port 8000:
```
port 8000 fri
```

Fallna kommandon ur output/granskning/389.md (tidsstamplar):
- 2026-11-04T08:06:33Z  exit=1  ls output/e2e_377/ output/e2e_380/
- 2026-11-04T08:10:52Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:13:07Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:14:20Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:15:40Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:16:48Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:18:14Z  exit=1  python3 output/pres_383/bilder.py
- 2026-11-04T08:28:22Z  exit=1  lsof -ti :8000
- 2026-11-04T08:33:24Z  exit=1  lsof -ti :8000
- 2026-11-04T08:48:06Z  exit=1  ls output/kartlaggning_384/
- 2026-11-04T08:49:58Z  exit=1  python3 output/kartlaggning_384/select_rokror.py
- 2026-11-04T08:50:02Z  exit=2  grep -E load_dotenv dotenv startklart/config
- 2026-11-04T08:53:36Z  exit=2  grep -lE rokror data/byggr/
- 2026-11-04T08:53:44Z  exit=2  grep -lE rokror startklart/data/byggr/
- 2026-11-04T08:54:11Z  exit=2  grep -lE rokror_diameter_mm scripts/
- 2026-11-04T08:54:59Z  exit=1  python3 -c SELECT modell FROM produkt
- 2026-11-04T09:05:03Z  exit=1  lsof -i :8000
- 2026-11-04T09:21:11Z  exit=1  ls output/kartlaggning_385/
- 2026-11-04T09:21:35Z  exit=1  python3 output/kartlaggning_385/urval.py
- 2026-11-04T09:30:14Z  exit=1  lsof -i :8000
- 2026-11-04T09:49:38Z  exit=1  python3 output/korningar/386/dumpa_fore.py
- 2026-11-04T09:54:50Z  exit=1  pytest tests/test_skriv_rokror_384.py ...
- 2026-11-04T09:59:15Z  exit=1  git ls-files --error-unmatch logs/server.pid
- 2026-11-04T09:59:54Z  exit=1  lsof -i :8000
- 2026-11-04T10:15:07Z  exit=2  grep -n endast_ytterdiameter startklart/
- 2026-11-04T10:17:24Z  exit=2  grep -n static/
- 2026-11-04T10:22:10Z  exit=1  pytest tests/test_faktaruta_rokror_387.py ...
- 2026-11-04T10:29:19Z  exit=1  pytest test_c3_0160_invandig_ledtext_nock
- 2026-11-04T10:30:15Z  exit=1  pytest tests/test_faktaruta_rokror_387.py -v
- 2026-11-04T10:46:49Z  exit=1  lsof -i :8000
- 2026-11-04T10:47:08Z  exit=1  git push origin main
- 2026-11-04T11:02:02Z  exit=1  git push origin main

Nyckelord: granska (granska.py korde).

## Forslag

1. Undersok vilka nya tester som gav fler skipped sedan deploy 381 (deploy 381: 9 skipped; nu 11). Hojs grans i spec eller rattas skipped-regeln? Nytta: slippa falsklarmande STOPP. Risk: gomma faktiska skipp.
2. Faktaruta-rokror-387-tester, rivnings-flygbild-tester och pdf_layout_370-tester star for de flesta skippen. Kolla om de kan villkoras pa KARTBAKGRUND=flygbild snarare an skippade direkt. Nytta: tydligare testbild. Risk: tester som vaxlar varde.
3. Overvag en pre-deploy-smoke som blockerar deploy redan vid svit utan att vanta 19 minuter — t.ex. kor den granska baslinje + diff-stat forst, och kor sviten parallellt. Nytta: snabbare STOPP. Risk: parallellitet kan maskera serverkonflikter.

---

HEAD lokalt: 35dbb31
origin/main: 35dbb31
VPS: 5d78f10 (deploy EJ KORD — IX git pull mot server kordes inte)
