Session 614a — Kartlaggning av texter med 'NVI 3000' infor formulering A. Bara las. Ingen kodandring. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/614a_nvi_texter.md (1600 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. INGA andringar i startklart/, static/, tests/, scripts/, data/ eller config/. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Inget natverk. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig hemligheter ur .env. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Hjalpskript under output/korningar/614a/. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AUJ — sok
AUK — forslag
AUL — avslut

Nyckelord:
AUJ: grep
AUK: Testfiler
AUL: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/614a/rapport.md.
Rapportrad: AUJ, AUK, AUL
Sist i rapporten: HEAD main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
