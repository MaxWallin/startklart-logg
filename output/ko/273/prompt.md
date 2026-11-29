Session 273 — Max fyra justeringar i eldstadsflödet: mindre symbol för komplementbyggnad, rökrör bara när uppgift saknas, tilluftsintag hos grannar bort, entreprenör bara företagsnamn. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Tillatna testandringar: tests/test_frontend_sektioner.py, tests/test_kundflode_falt.py, tests/test_kundflode_installator.py, tests/test_montor_tilluft.py, tests/test_rokror_forifyllning_211.py, tests/test_stosledtext_219.py, tests/test_frontend_eldstad_behavior.py, tests/test_byggval_272.py, tests/test_tilluft_grannhus.py

Specifikation: /Users/max/StartKlart/output/spec/273_max_fyra_justeringar.md (6124 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Befintliga tester ändras bara i filerna på raden Tillatna testandringar, bara för Max fyra punkter, med Edit-verktyget (aldrig python/sed/redirect), och redovisas. Spärrar kringgås aldrig. Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
TC — baslinje
TD — mindre symbol för komplementbyggnad
TE — rökrörsdiameter bara när uppgift saknas
TF — tilluftsintag hos grannar bort
TG — entreprenör bara företagsnamn
TH — avslut

Nyckelord:
TC: BASLINJE
TD: symbol
TE: rokror
TF: tilluft
TG: entreprenor
TH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/273/rapport.md.
Rapportrad: TC, TD, TE, TF, TG, TH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
