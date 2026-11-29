Session 277 — Rättning: rivningens situationsplan saknas i zip när byggnaden väljs med valrutan, och e2e_prod.py fyller de tvingande fälten från 265. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/277_rivning_situationsplan_e2e_falt.md (4515 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas, och spärrar kringgås aldrig (inga testskrivningar via python/sed). Stäng aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern och inga anrop mot produktionen, mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i förgrunden; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
TU — baslinje
TV — rivningens situationsplan vid val med rutan
TW — e2e_prod.py fyller tvingande fält
TX — avslut

Nyckelord:
TU: BASLINJE
TV: situationsplan
TW: e2e
TX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/277/rapport.md.
Rapportrad: TU, TV, TW, TX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
