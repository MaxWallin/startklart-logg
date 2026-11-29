Session 305 — Python 3.9 till 3.12 i Dockerfile (python:3.12-slim), provning lokalt
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/305_python312_dockerfile.md (3321 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med bash scripts/svit.sh via nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. I Dockerfile ändras bara FROM-raden.

Beteckningar:
XZ — baslinje och inventering
YA — byte och provning
YB — tester och avslut

Nyckelord:
XZ: BASLINJE
YA: python:3.12-slim
YB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/305/rapport.md.
Rapportrad: XZ, YA, YB
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
