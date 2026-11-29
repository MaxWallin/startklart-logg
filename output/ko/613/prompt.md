Session 613 — Kartlaggning: tillverkarnas regler for skorstenshojd och taklutning mot NVI 3000. Ingen kodandring. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/613_kallor_skorstenshojd.md (2062 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. INGA andringar i startklart/, static/, tests/, scripts/, data/ eller config/. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara GET mot tillverkarnas publika webbplatser enligt specen. Stang aldrig av TLS-verifiering. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig hemligheter ur .env. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Hjalpskript under output/korningar/613/. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AUG — leta
AUH — jamfor
AUI — avslut

Nyckelord:
AUG: pdftotext
AUH: NVI 3000
AUI: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/613/rapport.md.
Rapportrad: AUG, AUH, AUI
Sist i rapporten: HEAD main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
