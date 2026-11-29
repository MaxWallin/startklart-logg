Session 292 — Rivning: varning när materialinventering saknas + en pilotruta på startsidan
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/292_rivning_varning_pilotruta.md (4374 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. kundguide_layout.py, data/byggr och resolverns krav ändras inte. Montörsflödet och eldstadsflödet oförändrade. Bilder ur riktigt flöde, inte mock.

Beteckningar:
WG — baslinje
WH — rivning: lista och varna
WI — en pilotruta
WJ — tester och avslut

Nyckelord:
WG: BASLINJE
WH: materialinventering
WI: pilotruta
WJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/292/rapport.md.
Rapportrad: WG, WH, WI, WJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
