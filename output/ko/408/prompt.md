Session 408 — Skorstenshöjd enligt NVI 3000 i fasadritning och fasadsteg + två kontrollplanfixar, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/408_fasad_nvi3000_steg.md (6049 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna nedan och bara där de låser förvalet 1,0 m över nock i UI/route eller den gamla rubriken; generatorns parameter skorsten_over_nock_m behålls som override. Inga tester tas bort eller skippas. Hela sviten och scripts/svit.sh körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_fasadritning_y4.py, tests/test_fasadritning_vy138.py, tests/test_fasadritning_z5.py, tests/test_fasadritning_ab134.py, tests/test_fasadritning_aa.py, tests/test_fasadritning_skorsten_langsida.py, tests/test_fasadritning_skorsten_bas_langsida.py, tests/test_ag3_pulpettak_gavel.py, tests/test_ad_fasad_136.py, tests/test_fasad_takbelaggning_326.py, tests/test_fasad_takbel_placering_330.py, tests/test_fasad_steg2.py, tests/test_fasad_forhandsvisning.py, tests/test_fasadritning_skorsten_tak.py, tests/test_e2e_prod_194.py

Beteckningar:
LK — baslinje och kartläggning
LL — backend
LM — ritning och fasadsteget
LN — kontrollplanfixar och tester
LO — bilder och avslut

Nyckelord:
LK: BASLINJE
LL: nvi_fall
LM: NVI 3000
LN: kontrollplan
LO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/408/rapport.md.
Rapportrad: LK, LL, LM, LN, LO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
