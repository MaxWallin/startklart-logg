Session 280 — Mätning: hur länge Chrome i kön saknar internet efter hela testsviten. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/280_chrome_aterhamtning.md (3576 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i Python, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas, och spärrar kringgås aldrig. Ingen produktkod ändras. Stäng aldrig av TLS-verifiering, ändra inga systeminställningar, ingen sudo. Döda bara Playwrights egna webbläsarprocesser. Mot internet bara GET mot example.com. Ingen deploy, inga mejl, inga kommandon mot servern. Använd aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Commit aldrig en annan sessions ändringar. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
UH — baslinje
UI — sviten och återhämtningen
UJ — avslut

Nyckelord:
UH: BASLINJE
UI: aterhamtning
UJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/280/rapport.md.
Rapportrad: UH, UI, UJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
