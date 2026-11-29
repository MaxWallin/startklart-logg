Session 316 — Planritningen: inre linje 0,3 m, rumsnamn, rum på övervåningen, avstånd från inre linjen
Loggkrav: ja
Tillatna testandringar: tests/test_avstand_yttervagg.py, tests/test_steg3_nara_yttervagg.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/316_planritning_inre_linje.md (6776 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Dagtid direkt på main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas utom de fem i specens Tillåtna teständringar. Hela sviten körs INTE; bara de berörda testfilerna i specen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
ZK — baslinje
ZL — backend
ZM — frontend
ZN — bevis
ZO — avslut

Nyckelord:
ZK: BASLINJE
ZL: inre linje
ZM: overvaning
ZN: e2e_316
ZO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/316/rapport.md.
Rapportrad: ZK, ZL, ZM, ZN, ZO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
