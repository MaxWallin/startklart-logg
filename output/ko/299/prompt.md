Session 299 — Rättning: startsidans pilotruta bara på startsidan (dubbel ruta i flödena efter 292)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/299_pilotruta_bara_startsidan.md (2933 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. kundguide_layout.py, data/byggr och resolverns krav ändras inte. Montörsflödet och eldstadsflödet oförändrade. Bilder ur riktigt flöde, inte mock.

Beteckningar:
XD — baslinje
XE — rutan bara på startsidan
XF — tester och avslut

Nyckelord:
XD: BASLINJE
XE: pilot-info
XF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/299/rapport.md.
Rapportrad: XD, XE, XF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
