Session 300 — Rättning: startsidans pilotruta bara på startsidan (ersätter avbrutna 299)
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/300_pilotruta_bara_startsidan.md (3381 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Radera eller gallra inget som specen inte nämner. Inget befintligt test ändras, tas bort eller skippas. Okommitterade ändringar från avbrutna 299 hanteras enligt specen. Hela sviten med nohup + disown (run_in_background är spärrat) och sleep 500 + tail i förgrunden. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup eller Monitor. Döda aldrig processer utanför Playwrights egen Chromium. Commit och push utan fråga, avsluta utan frågor. kundguide_layout.py, data/byggr och resolverns krav ändras inte. Montörsflödet och eldstadsflödet oförändrade. Bilder ur riktigt flöde, inte mock.

Beteckningar:
XG — baslinje
XH — rutan bara på startsidan
XI — tester och avslut

Nyckelord:
XG: BASLINJE
XH: pilot-info
XI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/300/rapport.md.
Rapportrad: XG, XH, XI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
