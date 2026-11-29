# Session 327 — Rattning: vaggfalten fran 319 skickas med bokstavliga fd.append sa att test_frontend_kontrakt passerar. Dagtid pa main. Ingen deploy.

Deploy 325 STOPP i AS (ratt): tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js foll tva ganger: 'Saknade fd.append i JS for eldstadrouten: vagg_bak_finns, vagg_bak_cm, vagg_bak_brannbar, vagg_vanster_finns, vagg_vanster_cm, vagg_vanster_brannbar, vagg_hoger_finns, vagg_hoger_cm, vagg_hoger_brannbar'. Orsak: static/js/eldstad.js ca rad 1412-1417 bygger namnen dynamiskt ('vagg_' + k + '_finns') i en forEach; testet kraver fd.append('namn' bokstavligt. Beteendet (vad som skickas) ska vara exakt oforandrat.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AZ, BA, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII, enkla citattecken. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## AZ — rattning
git switch main, git pull --ff-only, HEAD = origin/main (ska vara 75f1efa; ar det inte det: STOPP, bara BA). Baslinje enligt CLAUDE.md. Kor forst tests/test_frontend_kontrakt.py och visa felet. Ersatt forEach-blocket med nio bokstavliga anrop, samma villkor (skicka bara nar vardet finns), t.ex. 'var _zb = eldZonerSvar.bak || {}; if (_zb.finns) fd.append(\'vagg_bak_finns\', _zb.finns); ...' for bak, vanster och hoger. Inget annat i filen andras. Kontrollera ocksa med grep att inga andra Form-parametrar i startklart/routes/eldstad.py saknar bokstavlig fd.append (testet visar det). Berorda tester med lokal server: tests/test_frontend_kontrakt.py tests/test_placering_zoner_ui_319.py tests/test_placering_zoner_319.py tests/test_rattning_320.py tests/test_dolj_vaggruta_324.py tests/test_frontend_eldstad_behavior.py tests/test_docs_storlek.py -q -rs. Mal 0 failed, 0 skipped. Visa git diff static/js/eldstad.js. Skriv BASLINJE.
Nyckelord: BASLINJE.

## BA — avslut
STATUS.md: '## Session 327 (2026-10-30) — Rättning fd.append för väggfälten' overst (skriv med a/o som i ovriga STATUS), 'Senast uppdaterad: 2026-10-30 (session 327)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'fix(session327): bokstavliga fd.append for vaggfalten' + push main. spegla_docs.py. Servern stoppad. granska.py --session 327 --bas 75f1efa sist; rapporten aven till output/korningar/327/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
