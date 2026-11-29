Session 167 — Skorstenens bas i långsidevyn (vågrät linje där skorstenen möter takfallet). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/167_skorsten_bas_langsida.md (1998 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Inga påhittade mått i bevisen. Montörsflödet oförändrat. kundguide_layout.py och data/byggr/*.json ändras inte. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
CS — baslinje
CT — bas på skorstenen i långsidevyn
CU — bevis
CV — svit och avslut

Nyckelord:
CS: BASLINJE
CT: sk_bot
CU: KUNDFLODE
CV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/167/rapport.md.
Rapportrad: CS, CT, CU, CV
Sist i rapporten: HEAD lokalt, origin/main och VPS.
