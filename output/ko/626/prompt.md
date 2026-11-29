Session 626 — Steg 0 backup: kartlagg allt som bara finns pa Macen (las-bara). Ingen deploy, inga andringar.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/626_backup_kartlaggning.md (1840 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. INGA andringar av filer utanfor output/korningar/626/. Inga commits utom output/korningar/626/, ingen push av annat. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. HEMLIGHETERS VARDEN las aldrig och skrivs aldrig ut - bara filnamn, variabelnamn och radnummer (grep -l / grep -n med cut som tar bort vardet). Las aldrig inloggningsuppgifter (keychain, git credential). Stang aldrig av TLS-verifiering. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AWX — inventering
AWY — forslag och avslut

Nyckelord:
AWX: klass
AWY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/626/rapport.md.
Rapportrad: AWX, AWY
Sist i rapporten: HEAD main och git branch --show-current (ska vara main), sedan raden SAMLAT.
