Session 156 — Fasadsteget: reglagens spår syns, förhandsvisningen kan förstoras (rest från 152, inom Claudes gräns).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/156_fasadsteg_reglage_forstora.md (3283 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Befintliga tester ändras inte, tas inte bort, skippas inte, utom testet i AV5. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AV1 — baslinje
AV2 — reglagen
AV3 — förstora förhandsvisningen
AV4 — körning, svit, avslut
AV5 — sidantalstest 0162

Nyckelord:
AV1: BASLINJE
AV2: range
AV3: Esc
AV4: granska
AV5: hogst_tva_sidor

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/156/rapport.md.
Rapportrad: AV1, AV2, AV3, AV4, AV5
Sist i rapporten: HEAD lokalt, origin/main och VPS.
