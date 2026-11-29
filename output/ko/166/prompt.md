Session 166 — Rättning efter granskning av 165: skorstenen framför taket i långsidevyn, bannertext med å, fasadritning i listan, bevis på LAHÄLL 12:9. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/166_rattning_165.md (4734 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Inga påhittade mått i bevisen. Montörsflödet oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
CN — baslinje
CO — skorstenen framför taket i långsidevyn
CP — bannertext och fasadritningen i listan
CQ — bevis på riktig fastighet
CR — svit och avslut

Nyckelord:
CN: BASLINJE
CO: zorder
CP: utanpåliggande
CQ: KUNDFLODE
CR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/166/rapport.md.
Rapportrad: CN, CO, CP, CQ, CR
Sist i rapporten: HEAD lokalt, origin/main och VPS.
