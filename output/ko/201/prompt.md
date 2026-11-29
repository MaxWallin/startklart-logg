Session 201 — Grenen natt/2026-10-19c in i main + konstruktionshandling för kakelugnar (EN 15250) utan känd vikt. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja
Tillatna testandringar: endast asserts i befintliga tester som använder en EN 15250-produkt utan vikt och förväntar att konstruktionshandling inte krävs (Max beslut 2026-10-19); varje ändring redovisas.

Specifikation: /Users/max/StartKlart/output/spec/201_merge_19c_kh_kakelugn.md (3748 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbete på main; push först när hela sviten är grön. kundguide_layout.py och data/byggr/*.json ändras inte. Montörsflödet ska ge samma krav som kundflödet. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
IA — baslinje och fast-forward
IB — regeln för EN 15250 utan vikt
IC — skärmbild
ID — svit, push och avslut

Nyckelord:
IA: BASLINJE
IB: EN 15250
IC: kh_kakelugn.png
ID: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/201/rapport.md.
Rapportrad: IA, IB, IC, ID
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
