Session 326 — Fasadritningen visar skorstenens höjd över takbeläggningen, dagtid på main
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/326_fasad_over_takbelaggning.md (4093 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget. Inget befintligt test ändras, tas bort eller skippas; krävs det: STOPP efter AX. Nya texter med å/ä/ö (unicode-escapes). Hela sviten körs INTE; bara berörda testfiler. Montörsflödet oförändrat. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
AX — ändring
AY — avslut

Nyckelord:
AX: BASLINJE
AY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/326/rapport.md.
Rapportrad: AX, AY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
