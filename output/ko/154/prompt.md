Session 154 — Kundguiden rättas efter kartläggningen av e-tjänsterna (0188, 0115, 0117, 0162). Kartläggning godkänd av Max 2026-10-15, Fritidshus i Danderyd = Annan byggnad (Max 18:00).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/154_guide_efter_kartlaggning.md (5460 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Läs sedan de fyra kartläggningsfilerna som specen anger.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara guidens steg för de fyra kommunerna; 0160 oförändrad. Texter ordagrant ur kartläggningen, inget påhittat. Befintliga tester ändras inte; faller ett, rapportera AVVIKELSE. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AT1 — baslinje
AT2 — gemensamt Uppgifter om sökande
AT3 — per kommun
AT4 — tester
AT5 — riktig körning
AT6 — svit, dokument, avslut

Nyckelord:
AT1: BASLINJE
AT2: Fakturamottagare
AT3: Annan byggnad
AT4: passed
AT5: e2e_154
AT6: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/154/rapport.md.
Rapportrad: AT1, AT2, AT3, AT4, AT5, AT6
Sist i rapporten: HEAD lokalt, origin/main och VPS.
