Session 717b - Rattning av 717: kundguidens fyll-i-tabell anvander produkt- och entreprenorsdata, forslag markeras "Kontrollera:", exakta etiketter. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/717b_kundguide_rattning.md (2617 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/717/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Andringar bara i startklart/generators/kundguide.py, startklart/mejl/innehall.py, startklart/data/kommuner/{0160,0115,0188,0117,0162,0123,0163,0186,2380,2580}.json och tests/test_kundguide_etjanst_717.py (+ befintliga kundguidetester som andras av den godkanda andringen, med diff i rapporten). Inga varden hittas pa. Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Sviten EN gang med bash scripts/svit.sh 717b (nohup & disown + sleep i forgrunden). Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Tillatna testandringar: tests/test_kundguide_etjanst_717.py samt befintliga kundguide-/innehall-tester som andras av den godkanda andringen - varje andring med diff i rapporten.

Beteckningar:
BJA - rattning
BJB - tester, commit

Nyckelord:
BJA: Kontrollera
BJB: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/717b/rapport.md.
Rapportrad: BJA, BJB
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
