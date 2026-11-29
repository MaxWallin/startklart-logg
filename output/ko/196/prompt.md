Session 196 — Ihopslagning av grenen natt/2026-10-19b (session 194) med main efter session 195. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/196_ihopslagning_natt_19b.md (2183 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kodändring utöver merge; konflikter löses bara i STATUS.md och docs/status_arkiv.md. Inget test ändras, tas bort eller skippas. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push av main utan fråga, avsluta utan frågor.

Beteckningar:
HH — kontroll före
HI — merge
HJ — svit och avslut

Nyckelord:
HH: BASLINJE
HI: merge
HJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/196/rapport.md.
Rapportrad: HH, HI, HJ
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-19b och origin/main (VPS ej kontrollerad).
