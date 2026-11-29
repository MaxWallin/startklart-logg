Session 161 — Stegmätaren visar fasadsteget redan i steg 2, och e2e väntar in fasadförhandsvisningen. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/161_stegmatare_forhandsvisning.md (3043 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Inget befintligt test ändras, tas bort eller skippas. Montörsflödet oförändrat. Inga texter kunden ser ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
BL — baslinje och återskapat fel
BM — stegmätaren följer rökkanalvalet
BN — e2e väntar in fasadförhandsvisningen
BO — svit och avslut

Nyckelord:
BL: steg2_fore
BM: steg2_efter
BN: forhandsvisning
BO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/161/rapport.md.
Rapportrad: BL, BM, BN, BO
Sist i rapporten: HEAD lokalt, origin/main och VPS.
