Session 220 — Ihopslagning av grenen natt/2026-10-20 (session 216) med main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/220_ihopslagning_natt_20.md (2106 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kodändring utöver ihopslagningen, konflikter bara i STATUS.md och docs/status_arkiv.md. Inget test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
KS — baslinje
KT — ihopslagning
KU — avslut

Nyckelord:
KS: BASLINJE
KT: merge
KU: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/220/rapport.md.
Rapportrad: KS, KT, KU
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
