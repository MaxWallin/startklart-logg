Session 375 — Kartläggning: Max fyra justeringar i eldstadsflödet, ingen kodändring, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/375_kartlagg_fyra_justeringar.md (3926 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod eller test ändras; bara STATUS.md, docs/status_arkiv.md (rotation) och output/spec/375_kartlaggning_resultat.md. Bilder bara mot lokal server, hjälpskript under output/kartlaggning_375/. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hela sviten körs INTE. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
HA — kartläggning
HB — avslut

Nyckelord:
HA: KARTLAGGNING
HB: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/375/rapport.md.
Rapportrad: HA, HB
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
