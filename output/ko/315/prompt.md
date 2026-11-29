Session 315 — Planritningen: ytterväggens insida, rumsnamn, rum på övervåningen, avstånd från insidan
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/315_planritning_rumsnamn_ovanvaning.md (5823 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Dagtid direkt på main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE; bara de berörda testfilerna i specen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
ZF — baslinje och kartläggning
ZG — backend
ZH — frontend
ZI — bevis
ZJ — avslut

Nyckelord:
ZF: BASLINJE
ZG: inre linje
ZH: overvaning
ZI: e2e_315
ZJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/315/rapport.md.
Rapportrad: ZF, ZG, ZH, ZI, ZJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
