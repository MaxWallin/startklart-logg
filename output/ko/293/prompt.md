Session 293 — Rättning: rivningens sista sida listar bara handlingar som finns i zip
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/293_rivning_lista_saknas.md (3159 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. kundguide_layout.py, data/byggr och resolverns krav ändras inte. Montörsflödet och eldstadsflödet oförändrade. Bilder ur riktigt flöde, inte mock.

Beteckningar:
WK — baslinje
WL — listan ur samma källa
WM — tester och avslut

Nyckelord:
WK: BASLINJE
WL: Saknas
WM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/293/rapport.md.
Rapportrad: WK, WL, WM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
