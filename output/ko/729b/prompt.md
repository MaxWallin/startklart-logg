Session 729b - Fortsattning av 729 (avbruten av natfel 09:48, API ConnectionRefused): kundguiden en sida aven for 0186 och 2380 (e2e-indata), kod pa main. Ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/729_kundguide_en_sida_0186_2380.md (2548 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Fortsattning: 729 avbrots mitt i BKI utan commit. HEAD ska vara lika med origin/main (91ecfd6 eller senare docs) och git status far bara visa andringar i startklart/generators/kundguide.py (729:s paborjade rattning) och ospårade filer under output/; annat: STOPP. Las output/korningar/729/rapport_bkh.json, kor_lokalt.py och slutet av output/korningar/729/claude.jsonl (de sista ca 40 verktygsanropen) och fortsatt dar 729 slutade: 0186 och 2380 aterstar (2 sidor). Granska forst git diff pa kundguide.py mot specens krav (inget innehall bort). Redovisa BKH ur 729:s rapport_bkh.json. OBS: 729 andrade _fake_rf i kor_lokalt.py (skorsten_topp_m/under_nock) mellan korningarna; indata ska motsvara produktionens e2e i output/e2e_prod_726b/kor_bj.py och vara samma for alla 10 kommuner - redovisa vilka varden som anvands och varfor.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara filerna i specens lista far andras. Ingen deploy, inga ssh/scp/rsync, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. Sviten med bash scripts/svit.sh 729b (nohup & disown + sleep i forgrunden), aldrig seriell pytest tests/. Tester tas aldrig bort, hoppas aldrig over och smalnas aldrig. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Egna hjalpskript under output/korningar/729/ eller 729b/. Commit och push utan fraga, avsluta utan fragor.

Beteckningar:
BKH - orsak
BKI - rattning och test
BKJ - commit

Nyckelord:
BKH: sidantal
BKI: passed
BKJ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/729b/rapport.md.
Rapportrad: BKH, BKI, BKJ
Sist i rapporten: HEAD lokalt, origin/main, git status. VPS ej kontrollerad.
