Session 727 - Efterkontroll Deploy 726b i produktion: (a)-(bg) med requests. Ingen kodandring, ingen ny deploy, inga mejl, ingen ssh.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/727_efterkontroll_726b.md (1098 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/726b/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Ingen kod andras, inga commits, ingen push, ingen deploy. Inga ssh/scp/rsync. Stang aldrig av TLS-verifiering. IP-adresser, pilotkoder, e-post och lanktoken skrivs aldrig ut. Ingen webblasare mot produktionen. Inga mejl. e2e-koden lases bara ur lokal_hemligt/pilotkod_e2e.txt; innehallet visas aldrig. Fel: redovisa, ratta inte. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Aldrig git stash. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer; las aldrig inloggningsuppgifter. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/e2e_prod_727/. Avsluta utan fragor.

Beteckningar:
BKE - (a)-(bg)

Nyckelord:
BKE: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/727/rapport.md.
Rapportrad: BKE
Sist i rapporten: HEAD lokalt, origin/main (lokalt git, ingen ssh).
