Session 346 — Kartläggning: ett nummerfält i stället för Block och Enhet i steg 1, ingen kodändring, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/346_kartlagg_ett_nummerfalt.md (2963 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod eller test ändras; bara STATUS.md, docs/status_arkiv.md (rotation) och output/spec/346_kartlaggning_resultat.md. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Hela sviten körs INTE. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
DE — kartläggning
DF — avslut

Nyckelord:
DE: KARTLAGGNING
DF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/346/rapport.md.
Rapportrad: DE, DF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
