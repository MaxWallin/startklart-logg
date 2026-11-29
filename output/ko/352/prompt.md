Session 352 — Kartläggning: Max tio justeringar i eldstadsflödet, ingen kodändring, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/352_kartlagg_tio_justeringar.md (4817 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod eller test ändras; bara STATUS.md, docs/status_arkiv.md (rotation) och output/spec/352_kartlaggning_resultat.md. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Hela sviten körs INTE. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Lämna inga ospårade hjälpskript (lägg dem under output/). Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
DV — kartläggning
DW — avslut

Nyckelord:
DV: KARTLAGGNING
DW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/352/rapport.md.
Rapportrad: DV, DW
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
