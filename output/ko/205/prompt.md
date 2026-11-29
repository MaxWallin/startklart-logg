Session 205 — Kakelugn (Allmoge 520) hela flödet lokalt: varför fastnar fasadförhandsvisningen? Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/205_kakelugn_flode_fasad.md (3102 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Bara lokal server; ingen körning mot produktionens webbplats. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
IR — baslinje
IS — återskapa lokalt
IT — orsak och rättning
IU — avslut

Nyckelord:
IR: BASLINJE
IS: förhandsvisning
IT: kakelugn_sista.png
IU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/205/rapport.md.
Rapportrad: IR, IS, IT, IU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
