Session 410 — Sneddragning (A-punkten) + mått cc skorsten–nock när skorstenen hamnar i nocken eller vid takfoten + valmat-fel, tester, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/410c_sneddragning_nock_takfot.md (7186 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna nedan och bara där de placerar skorstenen i nockzonen eller över ytterväggen eller låser valmat-takbeläggning nära valmningen; inga tester tas bort eller skippas. Hela sviten och scripts/svit.sh körs INTE. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.
Tillatna testandringar: tests/test_fasad_takbelaggning_326.py, tests/test_fasad_takbel_placering_330.py, tests/test_fasadritning_skorsten_tak.py, tests/test_fasadritning_y4.py, tests/test_fasad_nvi3000_408.py, tests/test_ag3_pulpettak_gavel.py, tests/test_fasadritning_skorsten_langsida.py, tests/test_fasadritning_skorsten_bas_langsida.py, tests/test_nvi3000_407.py

Beteckningar:
LU — baslinje
LV — regel i registret
LW — sneddragning och valmat
LX — tester
LY — bilder och avslut

Nyckelord:
LU: BASLINJE
LV: utkast
LW: A-punkt
LX: genomforing
LY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/410/rapport.md.
Rapportrad: LU, LV, LW, LX, LY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
