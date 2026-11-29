Session 178 — Bara siffror i fasadfälten, streckad mittlinje i planritningssteget, mätning av tiden för Handlingar. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/178_siffror_mittlinje_tid.md (4378 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. kundguide_layout.py, data/byggr/*.json och de genererade PDF-handlingarna ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
EI — baslinje
EJ — bara siffror
EK — streckad mittlinje i planritningssteget
EL — tiden för Handlingar
EM — svit och avslut

Nyckelord:
EI: BASLINJE
EJ: inputmode
EK: Nock (husets mitt)
EL: perf_counter
EM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/178/rapport.md.
Rapportrad: EI, EJ, EK, EL, EM
Sist i rapporten: HEAD lokalt, origin/main och VPS.
