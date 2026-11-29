Session 312 — Natt: hooken fångar mv, absoluta sökvägar och python -m mot tests/ (grenen natt/2026-10-28)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/312_natt_hook_utokad.md (3213 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT, inga systemändringar (ingen sudo). Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara berörda testfiler + test_docs_storlek. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga BARA på grenen natt/2026-10-28, aldrig main; avsluta utan frågor. Ingen produktkod ändras.

Beteckningar:
YW — gren och baslinje
YX — utöka spärren
YY — tester och avslut

Nyckelord:
YW: BASLINJE
YX: absoluta
YY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/312/rapport.md.
Rapportrad: YW, YX, YY
Sist i rapporten: HEAD på grenen, main lokalt och origin/main (VPS ej kontrollerad).
