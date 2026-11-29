Session 263 — Grå karta utan flygbild i eldstad och rivning, på gren gra/2026-10-24. Ingen deploy, ingen ihopslagning.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/263_gra_karta_utan_flygbild.md (4992 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Allt arbete på grenen gra/2026-10-24, aldrig commit eller push till main. Inget befintligt test ändras, tas bort eller skippas; fallna tester listas. Ingen OpenStreetMap, ingen ny datakälla, flygbildskoden tas inte bort. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
RL — baslinje och historik
RM — situationsplanen
RN — rivningens kartsteg
RO — tester
RP — avslut

Nyckelord:
RL: BASLINJE
RM: situationsplan
RN: grått
RO: fallna
RP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/263/rapport.md.
Rapportrad: RL, RM, RN, RO, RP
Sist i rapporten: HEAD lokalt, grenen gra/2026-10-24 och origin/main (VPS ej kontrollerad).
