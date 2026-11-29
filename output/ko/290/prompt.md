Session 290 — Hooken: Tillatna-raden med nodeid + spärr mot testskrivning via kommandon (dagtid på grenen natt/2026-10-27)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/290_hooken_tillatna_gren.md (4697 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Arbeta bara på grenen natt/2026-10-27, aldrig commit eller push till main. Ingen produktkod ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Ospårade startklart/data/byggnad_*/ och fi_*/ stoppar inte (se VZ). Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
VZ — gren, .gitignore och baslinje
WA — nodeid i Tillatna-raden
WB — spärr mot testskrivning via kommandon
WC — tester och avslut

Nyckelord:
VZ: BASLINJE
WA: nodeid
WB: tests/
WC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/290/rapport.md.
Rapportrad: VZ, WA, WB, WC
Sist i rapporten: HEAD lokalt, origin/main och origin/natt/2026-10-27 (VPS ej kontrollerad).
