Session 163 — Varning i steg 3 när eldstaden står nära ytterväggen. Ny funktion godkänd av Max. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/163_varning_yttervagg.md (3854 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. PDF:erna ändras inte. Varningens text exakt enligt specen. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
BV — baslinje och kartläggning
BW — avståndsberäkning
BX — gul ruta i steg 3
BY — tester i webbläsaren
BZ — svit och avslut

Nyckelord:
BV: BASLINJE
BW: passed
BX: steg3_nara
BY: KUNDFLODE
BZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/163/rapport.md.
Rapportrad: BV, BW, BX, BY, BZ
Sist i rapporten: HEAD lokalt, origin/main och VPS.
