Session 289 — Hooken: Tillatna-raden med nodeid + spärr mot testskrivning via kommandon (dagtid på grenen natt/2026-10-27)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/289_hooken_tillatna_gren.md (4145 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Arbeta bara på grenen natt/2026-10-27, aldrig commit eller push till main. Ingen produktkod ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
VV — baslinje och gren
VW — nodeid i Tillatna-raden
VX — spärr mot testskrivning via kommandon
VY — tester och avslut

Nyckelord:
VV: BASLINJE
VW: nodeid
VX: tests/
VY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/289/rapport.md.
Rapportrad: VV, VW, VX, VY
Sist i rapporten: HEAD lokalt, origin/main och origin/natt/2026-10-27 (VPS ej kontrollerad).
