Session 720 - Produktbladsregeln (Max 2026-11-30) + kundguiden en sida for alla 10 kommuner + 'Skicka in'-texter. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/720_produktblad_och_guide.md (3111 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/719/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Andringar bara i startklart/generators/ (kundguide och paketets bilagor), startklart/mejl/innehall.py, startklart/routes/eldstad.py (bara bilagor), startklart/dop/ (bara att hamta monteringsanvisning med befintlig funktion), startklart/data/kommuner/{0162,2380,2580,0186}.json och tester. migrations/, data/regler/, requirements, Dockerfile, docker-compose, static/ rors INTE; migration 006 kors inte. Tester tas aldrig bort eller hoppas over for gront. Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Sviten EN gang med bash scripts/svit.sh 720 (nohup & disown + sleep i forgrunden). Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Tillatna testandringar: tests/test_kundguide_z3.py (bara utoka _KODER/parametrisering), tests/test_kundguide_etjanst_717.py, nya testfiler tests/test_produktblad_720.py; befintliga bilage-/kundguidetester som andras av den godkanda andringen, varje andring med diff i rapporten.

Beteckningar:
BJL - produktblad
BJM - kundguiden
BJN - tester, commit

Nyckelord:
BJL: prestandadeklaration
BJM: en sida
BJN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/720/rapport.md.
Rapportrad: BJL, BJM, BJN
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
