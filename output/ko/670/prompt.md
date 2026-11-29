Session 670 — Skydd C2b: fasadval per rokkanal + fasadhint pa servern. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/670_skydd_c2b_fasadniva.md (3221 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/669/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara startklart/rules/fasadval.py (ny), startklart/routes/eldstad.py, static/js/eldstad.js, static/index.html (cacheversion) och filerna pa raden Tillatna testandringar far andras (plus output/korningar/670/ och output/parkerat_670/). startklart/rules/fasad.py och kommunprofilerna i startklart/data/kommuner far lasas men inte andras.

Tillatna testandringar: tests/test_fasadval_670.py tests/test_js_regellogik.py tests/fixtures/fasadniva_670.json tests/test_fasad_niva.py tests/test_frontend_sektioner.py tests/test_frontend_eldstad_behavior.py tests/test_frontend_kontrakt.py tests/test_kh_kundflode_522.py tests/test_stegmatare_rokkanal.py tests/test_kommunkrav.py tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2380_595.py tests/test_kommunprofil_2580_596.py tests/test_skillnadsprofiler_635.py tests/test_grundprofil_620.py tests/test_w4_danderyd_notis.py tests/test_fasad_steg2.py tests/test_fasadvarning_varfor_589.py tests/test_befintlig_skorsten_424.py tests/test_kundflode_falt.py tests/test_cacheversion_519.py tests/test_pilotklart.py tests/test_kommunspecifika_handlingar_602.py

Beteckningar:
BEB — facit
BEC — server och klient
BED — tester
BEE — bild och commit

Nyckelord:
BEB: facit
BEC: fasadval
BED: passed
BEE: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/670/rapport.md.
Rapportrad: BEB, BEC, BED, BEE
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
