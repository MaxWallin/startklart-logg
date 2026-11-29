Session 629 - Steg 0 backup: nattlig push till privat repo startklart-logg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/629_backup_startklart_logg.md (2982 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Bara de tva nya filerna i huvudrepot (scripts/natt/push_logg.sh, scripts/launchd/ai.startklart.logg.plist); skrivning tillats aven i /Users/max/StartKlart-logg och ~/Library/LaunchAgents/ai.startklart.logg.plist. Inga hemligheter far kopieras, visas eller pushas. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, data/byggr och startklart/data/kommuner rors inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AXJ — repo och kontroll
AXK — skript
AXL — nattlig korning
AXM — avslut

Nyckelord:
AXJ: privat
AXK: push_logg
AXL: launchctl
AXM: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/629/rapport.md.
Rapportrad: AXJ, AXK, AXL, AXM
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
