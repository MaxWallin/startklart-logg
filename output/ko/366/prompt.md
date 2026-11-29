Session 366 — Kartläggning: pilar till innervägg, pil = rad, steg 3 på dator, planritningens rester, natt-grenar. Ingen kodändring, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/366_kartlagg_pilar_steg3_dator.md (4715 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod eller test ändras; bara STATUS.md, docs/status_arkiv.md (rotation) och output/spec/366_kartlaggning_resultat.md. Bilder bara mot lokal server, hjälpskript under output/kartlaggning_366/. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Ingen gren raderas. Hela sviten körs INTE. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
FW — kartläggning
FX — avslut

Nyckelord:
FW: KARTLAGGNING
FX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/366/rapport.md.
Rapportrad: FW, FX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
