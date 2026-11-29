Session 388 — Deploy av data: flaggan endast_ytterdiameter bort för de 76 Contura som fick 150 mm i session 386. Godkänd av Max i chatten 2026-11-04 10:40 (fråga 5).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/388_deploy_data_flagga.md (2735 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Skrivning mot Neon bara med kommandot under IS, en gång, efter att IR är OK. Inga befintliga tester ändras, nya bara i tests/test_skriv_rokror_388.py. Ingen testsvit, ingen deploy av kod, inga mejl, inga kommandon mot servern. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push utan fråga, avsluta utan frågor.

Kommando mot Neon:
IS:
python3 scripts/skriv_rokror_388.py --apply --bekrafta 76

Beteckningar:
IR — baslinje och urval
IS — skrivning och kontroll
IT — avslut

Nyckelord:
IR: BASLINJE
IS: flaggor
IT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/388/rapport.md.
Rapportrad: IR, IS, IT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
