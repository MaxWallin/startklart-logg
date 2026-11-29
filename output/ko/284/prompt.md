Session 284 — Eldstad: stosens ledtext under rubriken Rokrorsdiameter + ny ordning i planritningssteget (byggnad, vaningsplan, rum, planritning). Max beslut 2026-10-26. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Tillatna testandringar: tests/test_stosledtext_219.py, tests/test_frontend_sektioner.py, tests/test_frontend_eldstad_behavior.py, tests/test_byggval_272.py, tests/test_max_justeringar_273.py, tests/test_rokror_stos150_282.py

Specifikation: /Users/max/StartKlart/output/spec/284_ledtext_och_ordning_steg3.md (4480 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ren ASCII i JS/Python/HTML med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester andras bara i filerna pa raden Tillatna testandringar och bara enligt specen, med Edit-verktyget (aldrig python/sed/redirect); inga tester tas bort eller skippas, och sparrar kringgas aldrig. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern och inga anrop mot produktionen, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Commit aldrig en annan sessions andringar. Hemligheter skrivs aldrig ut. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Fraga aldrig om deploy eller commit. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
UX — baslinje
UY — ledtexten under rubriken
UZ — ny ordning i planritningssteget
VA — avslut

Nyckelord:
UX: BASLINJE
UY: ledtext
UZ: ordning
VA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/284/rapport.md.
Rapportrad: UX, UY, UZ, VA
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
