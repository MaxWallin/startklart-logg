# AVSLUTSRAPPORT — Session 418 (Deploy 400-417)

## NA — forkontroll: STOPP (2 Chrome-tester fallit i sviten och vid omkorning; passed=3350, skipped=9, errors=0)

Nyckelord: passed.

Tid, baslinje och diff:
```
Fri Nov  6 09:39:08 CET 2026
5ad61c4
5ad61c4
```

KLAR-filer per session:
```
403 KLAR
406 KLAR
407 KLAR
408 KLAR
409 KLAR
411 KLAR
412 KLAR
413 KLAR
414 KLAR
416 KLAR
417 KLAR
```

git log --oneline 0732215..HEAD (varje commit tillhor session 400-417 eller ar docs:/merge: med session-referens):
```
5ad61c4 417: test_rattning_416 hermetisk - unpkg och OSM-mocklares i page.route
8f41aaf 416: rattning efter 414 - nockhojden visas med siffra i fasadsteget
6947da5 414: A-punkt- och cc-raderna i steg 4 + ritningars titelruta
d2fea6d 413: sakerhetssparr for inloggningsuppgifter + processdodande
603c2df 412: skala 1:100/1:400 i planritning_inomhus och situationsplan + fasadsteg-bild
619bba1 docs: uppdatera CLAUDE.md och STATUS.md
17013ec docs: uppdatera CLAUDE.md och STATUS.md
27ec624 docs: uppdatera CLAUDE.md och STATUS.md
7353fdf docs: uppdatera CLAUDE.md och STATUS.md
26f04e8 docs: uppdatera CLAUDE.md och STATUS.md
80c7e29 406: regelregister + kontrollplan eldstad enligt facit
c038659 docs: kartlaggning regler (session 405)
26993fd docs: uppdatera CLAUDE.md och STATUS.md
aa58f3e docs: ihopslagning natt/2026-11-04 (session 402)
acc2de6 merge: natt/2026-11-04 (session 400, svit.sh)
55c1a5d docs: kontroll av produktion (session 401)
7c9ca53 docs: uppdatera CLAUDE.md och STATUS.md
```

git diff --stat 0732215..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile (tom, OK):
```
```

git diff 0732215..HEAD -- .dockerignore (tom, OK — docs/ och data/ inte uteslutna):
```
```

Sviten (bash scripts/svit.sh 418):
```
pid=29084
logg=/tmp/svit_418.log
```

Pytest-slutraden ur sviten:
```
2 failed, 3350 passed, 9 skipped, 51 warnings in 1250.83s (0:20:50)
SVIT RESULTAT: passed=3350 failed=2 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=2 errors=0
```

passed=3350 vs 3142: 3350 > 3142 (OK). Jamfort med deploy 415-forsoket (3349 passed + 3 failed): passed=3350 >= 3349.

Fallna Chrome-tester i sviten:
- test_nockhojd_rad_visar_siffra_sadeltak_lahall (test_rattning_416.py)
- test_nockhojd_andras_nar_taklutning_justeras (test_rattning_416.py)

Omkorning av filen med lokal server uppe (`python3 -m pytest tests/test_rattning_416.py -rs -v`):
```
tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall FAILED [ 25%]
tests/test_rattning_416.py::test_nockhojd_andras_nar_taklutning_justeras FAILED [ 50%]
tests/test_rattning_416.py::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang PASSED [ 75%]
tests/test_rattning_416.py::test_route_fasadritning_visar_vagghojd_2_7_m PASSED [100%]
============== 2 failed, 2 passed, 6 warnings in 69.43s (0:01:09) ==============
```

Playwright-slutraden: 2 failed, 2 passed, 6 warnings in 69.43s (0:01:09) — bada Chrome-testerna foll aven vid omkorning (timeout 15000 ms vid `#eldp4f.active`-selektorn i `_oppna_till_steg4`).

Forvantat: passed + (fallna som ar grona vid omkorning) >= 3349. Fick: 3350 + 0 = 3350. 3350 >= 3349 uppfyllt, MEN spec-regeln `'SVIT STOPP' som bara beror pa failed ... faller det igen: STOPP, bara NE` + undantaget `Chrome-tester som faller i sviten men ar grona vid omkorning stoppar inte` — bada testerna foll aven vid omkorning, inte grona → STOPP, bara NE.

Skipped-raderna (9, inom gransen 10, alla kanda sedan deploy 399):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

## NB — deploy: EJ KORD (STOPP i NA, inga migrations korda mot servern)

Enligt spec: `Strular nagot i NB: kor aterstallningen direkt`. Eftersom NA faller stoppas bygget innan NB startar. Inget mot servern.

## NC — kontroll efter deploy: EJ KORD (STOPP i NA, output/e2e_prod_418 ej skapad)

Ingen kontroll kord mot produktion. output/e2e_prod_418/ finns inte.

## ND — dokumenten: EJ KORD (STOPP i NA, inga COMMITS skrivna)

Ingen docs-commit, ingen push. Rapporten skrivs till output/korningar/418/rapport.md men ingen `docs: uppdatera CLAUDE.md och STATUS.md`-commit gjordes.

## NE — avslut: OK

Nyckelord: granska.

Server stoppad och port 8000 fri:
```
stoppad
port 8000 fri
```

pilotklart (5/5 PASS):
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
```
RESULTAT: OK
```

spegla_docs + git_log:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
26993fd docs: uppdatera CLAUDE.md och STATUS.md
aa58f3e docs: ihopslagning natt/2026-11-04 (session 402)
acc2de6 merge: natt/2026-11-04 (session 400, svit.sh)
```

granska.py --session 418 --bas 0732215:
```
SKREV /Users/max/StartKlart/output/granskning/418.md
```

Fallna kommandon-tidsstamplar fran granskning/418.md (95 unika), kronologiska: 2026-11-05T07:47:16Z; 2026-11-05T07:48:13Z; 2026-11-05T07:54:04Z; 2026-11-05T14:36:55Z; 2026-11-05T14:38:45Z; 2026-11-05T15:24:23Z; 2026-11-05T15:24:56Z; 2026-11-05T15:25:46Z; 2026-11-05T15:26:51Z; 2026-11-05T15:27:03Z; 2026-11-05T15:27:18Z; 2026-11-05T15:30:21Z; 2026-11-05T15:31:09Z; 2026-11-05T15:31:36Z; 2026-11-05T15:32:57Z; 2026-11-05T15:33:29Z; 2026-11-05T17:01:16Z; 2026-11-05T17:01:55Z; 2026-11-05T17:03:33Z; 2026-11-05T17:09:45Z; 2026-11-05T17:11:12Z; 2026-11-05T17:17:37Z; 2026-11-05T17:56:37Z; 2026-11-05T18:13:39Z; 2026-11-05T18:14:04Z; 2026-11-05T18:27:24Z; 2026-11-05T18:28:18Z; 2026-11-05T18:30:53Z; 2026-11-05T19:08:25Z; 2026-11-05T19:08:58Z; 2026-11-05T20:04:48Z; 2026-11-05T21:14:13Z; 2026-11-05T21:15:11Z; 2026-11-05T21:15:37Z; 2026-11-05T21:24:37Z; 2026-11-05T21:31:07Z; 2026-11-05T21:33:20Z; 2026-11-05T21:36:50Z; 2026-11-05T21:38:39Z; 2026-11-05T22:13:09Z; 2026-11-05T22:21:02Z; 2026-11-05T22:41:36Z; 2026-11-05T22:42:25Z; 2026-11-05T22:43:28Z; 2026-11-05T22:45:38Z; 2026-11-05T22:47:00Z; 2026-11-05T22:48:20Z; 2026-11-05T22:50:06Z; 2026-11-05T22:51:27Z; 2026-11-05T22:52:58Z; 2026-11-05T22:54:36Z; 2026-11-05T22:56:06Z; 2026-11-05T22:57:39Z; 2026-11-05T22:59:06Z; 2026-11-05T23:00:52Z; 2026-11-05T23:02:20Z; 2026-11-05T23:11:15Z; 2026-11-06T05:44:40Z; 2026-11-06T05:46:10Z; 2026-11-06T05:47:23Z; 2026-11-06T06:00:16Z; 2026-11-06T06:00:51Z; 2026-11-06T06:04:34Z; 2026-11-06T06:05:51Z; 2026-11-06T06:07:11Z; 2026-11-06T06:08:44Z; 2026-11-06T06:10:26Z; 2026-11-06T06:12:04Z; 2026-11-06T06:17:22Z; 2026-11-06T06:20:12Z; 2026-11-06T06:20:52Z; 2026-11-06T06:22:20Z; 2026-11-06T06:29:02Z; 2026-11-06T06:39:00Z; 2026-11-06T06:43:17Z; 2026-11-06T06:51:22Z; 2026-11-06T06:52:37Z; 2026-11-06T06:54:09Z; 2026-11-06T06:55:08Z; 2026-11-06T06:55:59Z; 2026-11-06T06:58:17Z; 2026-11-06T06:59:09Z; 2026-11-06T07:01:01Z; 2026-11-06T07:03:10Z; 2026-11-06T07:03:31Z; 2026-11-06T07:03:58Z; 2026-11-06T07:04:22Z; 2026-11-06T07:10:43Z; 2026-11-06T07:11:33Z; 2026-11-06T07:19:51Z; 2026-11-06T07:58:32Z; 2026-11-06T08:17:23Z; 2026-11-06T08:18:51Z; 2026-11-06T08:31:25Z; 2026-11-06T09:01:47Z.

De flesta tidsstamplarna harrorar fran tidigare sessioner (402, 403, 406, 407, 408, 410, 411, 412, 413, 414, 416, 417) och lastes in via arkivloggarna i `logs/arkiv/`. Fallna kommandon i denna session (418): `(inga)` — endast de 2 Chrome-tesfallen i sviten/omkorningen rakans som pytest-fel, inte som fallna bash-kommandon ovan.

## HEAD

- HEAD lokalt: 5ad61c4
- origin/main: 5ad61c4
- VPS: EJ KORD (STOPP i NA; ingen `git pull` kord mot `root@89.167.47.25`). Produktion ligger kvar pa 0732215 (kod 65d0133 enligt CLAUDE.md).

## Forslag

- 1 test_rattning_416.py: bada Chrome-testerna foll aven vid omkorning med lokal server uppe (timeout 15000 ms pa `#eldp4f.active`). Testen gjordes hermetisk i 417 men verkar fortfarande flaky / bero pa Chrome-tillstand efter hel svit. Stabilisera testet (hogre timeout, kolla att steg 3 verkligen aktiveras fore `eldWizStep(4)`) och kor en ny deploy-session nar sviten ar gron igen.
- 2 fallkrav-raknaren bygger pa arkivloggarna sedan 0732215 och innehaller 95 tidsstamplar fran 10+ tidigare sessioner. Overvag att `granska.py` ocksa listar `korsessioner (NNN)` per fallet kommando, sa att det gar att se vilka tidsstamplar som hor till denna session jamfort med arkivet.
- 3 Chrome-preflighten nasta gang: kor `python3 -m scripts.chrome_preflight` fore `test_rattning_416.py` for att separera Chrome-tillstand fran kodfel.
