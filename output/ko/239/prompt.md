Session 239 — Rivningsflödet: rättningar i materialsteget och Materialinventering (eldstadens valrutor, zip-namn, överlapp). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/239b_materialsteg_rattning.md (4591 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Återanvänd eldstadsflödets valrutor och formatering. kundguide_layout.py ändras inte. Inget befintligt test ändras, tas bort eller skippas. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Använd aldrig ScheduleWakeup eller Monitor; vänta med sleep 500 + tail i förgrunden och avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; opushade commits som inte är sessionens egna: STOPP. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
NU — baslinje
NV — rättning
NW — kontroll i webbläsaren
NX — avslut

Nyckelord:
NU: BASLINJE
NV: valruta
NW: skärmbild
NX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/239/rapport.md.
Rapportrad: NU, NV, NW, NX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
