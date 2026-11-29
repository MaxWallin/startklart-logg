# AVSLUTSRAPPORT — Session 397

## JW — forkontroll

Status: STOPP (ett test faller aven vid omkorning — spec: STOPP, bara KA).

Spec-storlek:
```
    5562 /Users/max/StartKlart/output/spec/397_deploy_395_396.md
```

Baslinje (git status rent, HEAD = origin/main):
```
96eda7f
96eda7f
```

session396 i git log origin/main: "session 396" (med mellanslag) forekommer bade i STATUS.md-tillagg och i filnamnet `tests/test_fyra_andringar_396.py`. `output/ko/395/KLAR` och `output/ko/396/KLAR` finns:
```
output/ko/395/KLAR
output/ko/396/KLAR
```

git diff --stat cc12ea1..HEAD:
```
 STATUS.md                        |  36 +++----
 docs/ref/rokror_dop_tackning.md  |   1 +
 docs/status_arkiv.md             |  42 ++++++++
 scripts/e2e_prod.py              |   4 +-
 scripts/skriv_rokror_392.py      | 151 +++++++++++++++++++++++++++
 static/index.html                |  22 ++--
 static/js/eldstad.js             |   4 +-
 static/js/ui.js                  |   2 +-
 tests/test_frontend_klick.py     |   4 +-
 tests/test_fyra_andringar_396.py | 220 +++++++++++++++++++++++++++++++++++++++
 tests/test_skriv_rokror_392.py   | 184 ++++++++++++++++++++++++++++++++
 11 files changed, 634 insertions(+), 36 deletions(-)
```

git diff --stat cc12ea1..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile: tomt (ingen infradiff).

Lokal server start + /health 200:
```
SERVER OK
200
```

Hela sviten (bash scripts/svit.sh 397, nohup + disown + sleep i forgrunden) — slutraderna:
```
4 failed, 3138 passed, 9 skipped, 51 warnings in 1233.23s (0:20:33)
SVIT RESULTAT: passed=3138 failed=4 skipped=9
SVIT STOPP: skipped=9 failed=4
```

Fallna tester och -rs skipped-rader fran /tmp/svit_397.log:
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

De 4 failed:
1. `tests/test_faktaruta_rokror_387.py::test_c_contura_i51_uppgift_saknas_och_falt_synligt` — i51 har numera registervarde (sedan 386/387), rutan visar "150 mm (tillverkarens uppgift)" istallet for "uppgift saknas".
2. `tests/test_rokror_stos150_282.py::test_4_i51_utan_registervarde_visar_tomt_falt_och_uppgift_saknas` — samma orsak.
3. `tests/test_rokror_forifyllning_211.py::test_i51_utan_registervarde_visar_tomt_falt_och_uppgift_saknas` — samma orsak.
4. `tests/test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva` — fortvantar 5 kort men ser 4 (Bygga nytt borttaget i 396).

Omkorning fil 1 (test_faktaruta_rokror_387.py::...) med lokal server uppe:
```
>               assert 'uppgift saknas' in box, box
E               AssertionError: i51Nominell effekt8 kWVerkningsgrad80 %Rökgastemperatur334 °CRökrörsdiameter150 mm (tillverkarens uppgift)Provad enligtEN 16510-2-1:2022PrestandadeklarationCi51-CPR-251015Uppgifterna kommer ur tillverkarens prestandadeklaration.
tests/test_faktaruta_rokror_387.py:168: AssertionError
============================== 1 failed in 14.11s ==============================
```

Testet faller igen -> STOPP enligt spec. Ingen mer korning mot servern, bara KA. Nyckelord "passed" syns i raden "4 failed, 3138 passed, 9 skipped".

## JX — deploy

Status: EJ KORD (STOPP i JW). Inget mot servern. migrations ej kontrollerade.

## JY — kontroll efter deploy

Status: EJ KORD (STOPP i JW). Ingen e2e_prod_397-korning gjord.

## JZ — dokumenten

Status: EJ KORD (STOPP i JW). Ingen COMMITS mot STATUS.md eller CLAUDE.md gjord. Server-HEAD avlast endast via JW:s baslinje (ingen git pull mot VPS kord).

## KA — avslut

Status: OK (granska kord).

python3 scripts/pilotklart.py — 5/5 PASS:
```
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14
Totalt: 5/5 PASS
```

python3 scripts/sok_personnummer.py:
```
Inga personnummer hittade.
```

python3 scripts/kontrollera_integritet.py:
```
RESULTAT: OK
```

python3 scripts/spegla_docs.py + output/docs/git_log.txt:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
96eda7f docs: uppdatera CLAUDE.md och STATUS.md
e7bb0c3 docs: uppdatera CLAUDE.md och STATUS.md
```

bash scripts/server.sh status (stoppad, port 8000 fri):
```
stoppad
```

python3 scripts/granska.py --session 397 --bas cc12ea1:
```
SKREV /Users/max/StartKlart/output/granskning/397.md
```

Fallna kommandon (tidsstamplar ur output/granskning/397.md ## FALLNA KOMMANDON — alla fran sessioner fore 397, dvs. fore min logg startade 19:16):
- 2026-11-04T13:18:57Z — ls output/kartlaggning_391/ (No such file)
- 2026-11-04T13:19:32Z — python3 output/kartlaggning_391/select_68.py (PythonFinalizationError)
- 2026-11-04T13:23:00Z — python3 (RuntimeError: Set changed size during iteration)
- 2026-11-04T14:10:42Z — git add (addIgnoredFile)
- 2026-11-04T15:54:31Z — ls tests/test_svit_sh.py tests/test_server_sh.py
- 2026-11-04T16:12:09Z — cat output/e2e_prod_374/0160/forhandsvisning.json
- 2026-11-04T16:12:27Z — cat output/e2e_prod_374/presentation/kor_presentation.py
- 2026-11-04T16:12:55Z — python3 output/e2e_prod_394/kor.py 0160
- 2026-11-04T16:14:09Z — python3 output/e2e_prod_394/kor.py 0160
- 2026-11-04T16:26:31Z — python3 output/e2e_prod_394/kor_bilder.py horn
- 2026-11-04T17:11:14Z — ls output/spec/ output/korningar/ output/kartlaggning_395
- 2026-11-04T17:28:34Z — lsof -i :8000
- 2026-11-04T17:47:12Z — ls data/byggr/
- 2026-11-04T17:47:13Z — ls data/byggr/0160*
- 2026-11-04T17:47:22Z — ls output/e2e_396/
- 2026-11-04T17:48:00Z — python3 output/e2e_396/generera_sovrum.py (tillverkare krav)
- 2026-11-04T17:48:07Z — python3 output/e2e_396/generera_sovrum.py (DoP eldstad kravs)
- 2026-11-04T17:48:12Z — grep -rn produkt_id (exit 2)
- 2026-11-04T17:48:14Z — python3 -c urlopen /api/produkter 404
- 2026-11-04T17:48:20Z — python3 -c urlopen /api/eldstad/varumarken 404
- 2026-11-04T17:48:39Z — python3 output/e2e_396/generera_sovrum.py (rokror_diameter_mm saknas)
- 2026-11-04T17:48:46Z — python3 output/e2e_396/generera_sovrum.py (Okand atgard: nyinstallation)
- 2026-11-04T17:49:18Z — python3 output/e2e_396/generera_sovrum.py (zip url saknas)
- 2026-11-04T17:51:47Z — python3 output/e2e_396/bilder.py (networkidle)
- 2026-11-04T17:52:38Z — python3 output/e2e_396/bilder.py (load)
- 2026-11-04T17:53:46Z — python3 output/e2e_396/bilder.py (domcontentloaded)
- 2026-11-04T17:54:42Z — python3 -c playwright goto commit
- 2026-11-04T17:55:34Z — python3 -c playwright goto commit 10000ms
- 2026-11-04T17:59:43Z — lsof -i :8000
- 2026-11-04T18:03:22Z — lsof -i :8000
- 2026-11-04T18:07:55Z — grep -c - 2026-11-04T17:47:12Z exit=1 logs/k.log
- 2026-11-04T18:07:56Z — grep -c - 2026-11-04T18:03:22Z exit=1 logs/k.log

Nyckelord "granska" syns i kommandot "python3 scripts/granska.py --session 397 --bas cc12ea1".

## Forslag

1. test_faktaruta_rokror_387.py / test_rokror_stos150_282.py / test_rokror_forifyllning_211.py: de tre "uppgift saknas"-fallen for i51 ar inaktuella sedan registret fatt rokror_diameter_mm pa i51 (session 386/387). Byt till ett produkt-ID som fortfarande saknar rokrorsvarde, eller markera som skip/xfail — nytta: sviten blir gron fore nasta deploy; risk: ta fel pa vilken i-serie som fortfarande saknar varde, kolla registret fore.
2. test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva forvantar 5 kort men Bygga nytt togs bort i 396. Uppdatera forvantningen till 4 kort — nytta: sviten passar 396-andringen; risk: minimal, testet ligger utanfor "Tillatna testandringar"-listan for 396.
3. svit.sh:s krav skipped <= 10 ar snart hotat (9 skipped idag + planerade skip ovan): hoj gransen eller avmarkera flygbilds-skip explicit i konfig — nytta: slipper STOPP pa helt vantat skipped-tal; risk: doljer verkligt stigande skipped-matal.

HEAD lokalt: 96eda7f
HEAD origin/main: 96eda7f
HEAD VPS: ej avlast (JZ ej kord; sessionens enda VPS-utdata kommer fran JX, som ej heller kord).
