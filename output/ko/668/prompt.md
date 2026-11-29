Session 668 — Skydd C2c omtag 2: BFS/NVI-texterna pa servern. Pa main, ingen deploy.
Regelandring godkand: _kanda_forekomster (Max 2026-11-27, C2c fasad_text.py, bara data/regler/_sparrar/kanda_forekomster.json)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/668_skydd_c2c_omtag2.md (3192 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/667/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara startklart/rules/fasad_text.py (ny), startklart/routes/eldstad.py, static/js/eldstad.js, static/index.html (cacheversion), tests/fixtures/fasad_text_666.json (ny) och testfilerna pa raden Tillatna testandringar far andras (plus output/korningar/668/ och output/parkerat_666/). I data/regler far BARA data/regler/_sparrar/kanda_forekomster.json andras.

Tillatna testandringar: tests/test_fasad_text_666.py tests/test_js_regellogik.py tests/fixtures/fasad_text_666.json tests/test_fasad_a_matt_590.py tests/test_fasad_api134.py tests/test_fasad_befintlig_eldstad_642.py tests/test_fasad_bild_pdf.py tests/test_fasad_bredd_526.py tests/test_fasad_forhandsvisning_463.py tests/test_fasad_forhandsvisning.py tests/test_fasad_niva.py tests/test_fasad_nvi3000_408.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_fasad_takbel_placering_330.py tests/test_fasad_takbelaggning_326.py tests/test_fasadvarning_varfor_589.py tests/test_not_layout_496b.py tests/test_not_under_nock_496.py tests/test_not_under_nock_618.py tests/test_nvi3000_407.py tests/test_skorsten_bara_nvi_567.py tests/test_skorsten_hojd_559.py tests/test_skorsten_nock_475.py tests/test_skorstenshojd_544.py tests/test_skorstenshojd_svg_453.py tests/test_befintlig_skorsten_424.py tests/test_frontend_sektioner.py tests/test_frontend_eldstad_behavior.py tests/test_frontend_kontrakt.py tests/test_verifiera_premodul.py tests/test_visa_skorsten_472.py tests/test_regelgaranti_434.py

Beteckningar:
BDS — patch
BDT — kanda forekomster
BDU — testrattningar
BDV — svit, bild och commit

Nyckelord:
BDS: patch
BDT: kanda_forekomster
BDU: forvantning
BDV: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/668/rapport.md.
Rapportrad: BDS, BDT, BDU, BDV
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
