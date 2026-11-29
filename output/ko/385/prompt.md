Session 385 — Contura-rökrör 150 mm: skript och dry-run (ingen skrivning till Neon). Max 2026-11-04.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/385_rokror_contura_dryrun.md (3441 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Mot Neon bara SELECT; skriptets skrivläge får inte köras i denna session. Inga befintliga tester ändras, nya tester bara i tests/test_skriv_rokror_384.py. Ingen UI-ändring, ingen testsvit, ingen deploy, inget mot produktionen eller servern, inga mejl. Hemligheter skrivs aldrig ut. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background; avsluta aldrig turen medan något kör. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
IG — baslinje och urval
IH — skript och tester
II — avslut

Nyckelord:
IG: URVAL
IH: dryrun
II: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/385/rapport.md.
Rapportrad: IG, IH, II
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
