Session 751 - Exempelpaket + mejltext per Fas B-kommun (filer till Max utkast; inga mejl skickas). Inga andringar i kod/tester/data. Lokalt pa Macen. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/751_mejlpaket_fasB.md (2343 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, reset, clean, checkout eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga commits, ingen push. Inga andringar i kod, tester, config eller data; bara nya filer under output/korningar/751/. Lokal server bara via svit.sh (MEJL_TRANSPORT=mock). Ingen deploy, inga mejl skickas, inget mot servrar, VPS eller ssh. output/ko/ rors inte. Las aldrig .env eller lokal_hemligt/. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer. Spara tokens. Avsluta utan fragor.

Beteckningar:
BMT - paket
BMU - mejltext

Nyckelord:
BMT: paket
BMU: mejltext

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/751/rapport.md.
Rapportrad: BMT, BMU
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
