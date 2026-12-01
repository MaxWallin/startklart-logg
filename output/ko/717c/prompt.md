Session 717c - Efterrattning av 717b: 0188 tillbaka i en-sida-testet, kundguiden ryms pa en sida, rokkanalens marke/modell fran formularet, hela sviten gron. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/717c_kundguide_en_sida.md (2125 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/717b/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Andringar bara i startklart/generators/kundguide.py, startklart/routes/eldstad.py (bara att skicka skorstenens tillverkare/modell till kundguiden), tests/test_kundguide_z3.py (bara aterstallning av test_en_sida), tests/test_kundguide_etjanst_717.py. Tester tas aldrig bort eller hoppas over for gront. Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Sviten EN gang med bash scripts/svit.sh 717c (nohup & disown + sleep i forgrunden). Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Tillatna testandringar: tests/test_kundguide_z3.py (endast aterstallning av test_en_sida till alla koder), tests/test_kundguide_etjanst_717.py (nya tester).

Beteckningar:
BJC - rattning
BJD - tester, commit

Nyckelord:
BJC: en sida
BJD: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/717c/rapport.md.
Rapportrad: BJC, BJD
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
