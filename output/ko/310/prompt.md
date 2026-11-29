Session 310 — Specmallen efter 2026-10-27/28 + requirements-dev + baslinje.py grenläge
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/310_specmall_baslinje_gren.md (3385 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT, inga systemändringar (ingen sudo). Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara berörda testfiler + test_docs_storlek. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. Ingen produktkod ändras.

Beteckningar:
YQ — baslinje
YR — specmall, requirements-dev, baslinje.py
YS — avslut

Nyckelord:
YQ: BASLINJE
YR: merge-base
YS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/310/rapport.md.
Rapportrad: YQ, YR, YS
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
