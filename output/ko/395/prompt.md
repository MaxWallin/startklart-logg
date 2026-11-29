Session 395 — Kartläggning (ingen ändring): fyra ändringar 2026-11-04 kväll (Bygga nytt bort från startsidan, Ny invändig rökkanal = Kommer snart, Sovrum först på övervåningen, Hall bort ur rumsvalen).
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/395_kartlagg_fyra_andringar.md (3797 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod, inga tester och inget i Neon ändras (bara SELECT). Lokal server bara via bash scripts/k.sh bash scripts/server.sh start|stop. Ingen testsvit, ingen deploy, inget mot produktionen, inga mejl. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Egna hjälpskript under output/kartlaggning_395/. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
JP — kartläggning
JQ — avslut

Nyckelord:
JP: KARTLAGGNING
JQ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/395/rapport.md.
Rapportrad: JP, JQ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
