Session 194 — Nattens prio 2 dagtid på grenen natt/2026-10-19b: e2e_prod-skriptet, nedladdningslänken, granska.py. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/194_natt_prio2_dagtid.md (3140 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Allt på grenen natt/2026-10-19b, ingen commit, merge eller push på main. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och de genererade handlingarna ändras inte. Ingen deploy, inga riktiga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen körning mot produktionens webbplats, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
GY — baslinje och gren
GZ — e2e_prod robustare
HA — nedladdningslänken lokalt
HB — granska.py räknar rätt
HC — svit och avslut

Nyckelord:
GY: BASLINJE
GZ: naturalWidth
HA: 4,8 MB
HB: exit=1
HC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/194/rapport.md.
Rapportrad: GY, GZ, HA, HB, HC
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-19b och origin/main (VPS ej kontrollerad).
