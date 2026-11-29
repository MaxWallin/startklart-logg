Session 224 — Utredning: skillnader mellan rivningsflödet och eldstadsflödet, förslag (ingen kodändring). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/224_utredning_rivning_vs_eldstad.md (2859 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ändring i DB, data/byggr/*.json eller frontend. Inget befintligt test ändras. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT, ingen webbhämtning, ingen kodändring. ScheduleWakeup, Monitor och bakgrundskommandon får aldrig användas. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Fråga aldrig om deploy eller commit. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
LK — baslinje
LL — jämförelse
LM — förslag och avslut

Nyckelord:
LK: BASLINJE
LL: rivning_vs_eldstad
LM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/224/rapport.md.
Rapportrad: LK, LL, LM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
