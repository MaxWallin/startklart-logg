Session 150 — Interaktivt fasadsteg: nytt steg 4 Fasad i kundflödet med förhandsvisning ritad av servern. Skiss godkänd av Max 2026-10-14 18:55, prio 2 av Max 2026-10-15.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/150_interaktivt_fasadsteg.md (6842 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara KUNDFLODE=1 ändras; montörsflödet oförändrat. Fälten till /api/generate/eldstad oförändrade. Befintliga tester får bara ändras i selektorer, listas med före/efter. Inget test tas bort eller skippas. Inga mejl, ingen deploy, mot Neon bara SELECT. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AP1 — baslinje
AP2 — kartläggning
AP3 — förhandsvisning i servern
AP4 — steg 4 Fasad i kundflödet
AP5 — samma ritning
AP6 — riktig körning i webbläsaren
AP7 — svit och dokument
AP8 — commits och avslut

Nyckelord:
AP1: BASLINJE
AP2: eldUpdateRokkanal
AP3: fasad_forhandsvisning
AP4: debounce
AP5: meta
AP6: e2e_150
AP7: passed
AP8: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/150/rapport.md.
Rapportrad: AP1, AP2, AP3, AP4, AP5, AP6, AP7, AP8
Sist i rapporten: HEAD lokalt, origin/main och VPS.
