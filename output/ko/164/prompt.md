Session 164 — UX-justeringar i eldstadsflödet, del A (rutor, annat hus, stavfel, knapptext, fasadsteget). Beslut av Max 2026-10-16. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/164_ux_justeringar_a.md (7227 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
CA — baslinje och kartläggning
CB — rutor i samma stil som Fastighetstyp
CC — annat hus försvinner inte
CD — stavfel
CE — knappen efter planritningen
CF — fasadsteget med standardvärden
CG — tester i webbläsaren
CH — svit och avslut

Nyckelord:
CA: BASLINJE
CB: ruta
CC: eld-bygg-mer
CD: stavfel.md
CE: Fasadritning
CF: standard
CG: KUNDFLODE
CH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/164/rapport.md.
Rapportrad: CA, CB, CC, CD, CE, CF, CG, CH
Sist i rapporten: HEAD lokalt, origin/main och VPS.
