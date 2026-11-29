Session 165 — Konstruktionshandling bara vid utanpåliggande skorsten eller känd vikt över 400 kg, och skorstenen ska stå på taket i fasadritningen. Beslut av Max 2026-10-16. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/165b_konstruktion_skorsten.md (5246 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas, utom undantaget i specens CJ. Montörsflödet oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
CI — baslinje och kartläggning
CJ — ny regel för konstruktionshandling
CK — skorstenen på taket
CL — bevis
CM — svit och avslut

Nyckelord:
CI: BASLINJE
CJ: konstruktionshandling
CK: taklinjen
CL: KUNDFLODE
CM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/165/rapport.md.
Rapportrad: CI, CJ, CK, CL, CM
Sist i rapporten: HEAD lokalt, origin/main och VPS.
