Session 197 — Startsidan: 'Riva' bort ur Kommer snart, ny undertext på Eldstad-kortet. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/197_startsida_riva_eldstadtext.md (2335 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbete på main. Inget befintligt test ändras, tas bort eller skippas. kundguide_layout.py, data/byggr/*.json och de genererade handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
HK — baslinje
HL — ändringarna
HM — svit och avslut

Nyckelord:
HK: BASLINJE
HL: Kommer snart
HM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/197/rapport.md.
Rapportrad: HK, HL, HM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
