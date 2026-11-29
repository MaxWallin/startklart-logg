Session 318 — Steg 3: dra eldstaden, vrid, väggområden A/B/C och avstånd till vägg på planritningen
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/318b_placering_vaggzoner.md (7255 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP. Referens: output/spec/318_prototyp_placering.html.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. Dagtid direkt på main. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas; behövs det: STOPP efter ZU. Hela sviten körs INTE; bara de berörda testfilerna i specen. Montörsflödet (KUNDFLODE=0) oförändrat. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
ZU — baslinje och kartläggning
ZV — backend
ZW — frontend
ZX — bevis
ZY — avslut

Nyckelord:
ZU: BASLINJE
ZV: stralavstand
ZW: omrade
ZX: e2e_318
ZY: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/318/rapport.md.
Rapportrad: ZU, ZV, ZW, ZX, ZY
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
