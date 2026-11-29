Session 202 — Hämta vikter från Conturas och Jøtuls egna sidor för eldstäder utan vikt (ingen inläsning i DB). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/202_hamta_vikter_tillverkare.md (3039 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Webbhämtning bara från tillverkarnas egna domäner enligt specen, robots.txt respekteras, högst ett anrop per sekund. Ingen ändring i DB eller data/byggr/*.json. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
IE — baslinje
IF — hämtning
IG — granskning av resultatet
IH — avslut

Nyckelord:
IE: BASLINJE
IF: vikt_kg
IG: Hämtning 2026-10-19
IH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/202/rapport.md.
Rapportrad: IE, IF, IG, IH
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
