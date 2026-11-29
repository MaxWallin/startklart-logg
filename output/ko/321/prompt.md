Session 321 — Natt på grenen natt/2026-10-29: e2e-klick 0115/0117 och kontrollera_integritet känd rest
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/321_natt_e2e_klick_integritet.md (2945 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Arbeta på grenen natt/2026-10-29, aldrig main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, inga anrop mot startklart.ai, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten körs INTE. Ingen kod under startklart/ eller static/ ändras. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push av grenen utan fråga, avsluta utan frågor.

Beteckningar:
AI — e2e-klick
AJ — kontrollera_integritet
AK — avslut

Nyckelord:
AI: BASLINJE
AJ: kontrollera_integritet
AK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/321/rapport.md.
Rapportrad: AI, AJ, AK
Sist i rapporten: HEAD lokalt, origin/natt/2026-10-29 och origin/main (VPS ej kontrollerad).
