Session 717 - Kundguiden: tabell "Fyll i så här i e-tjänsten" per kommun (10 kommuner) ur inloggad kartlaggning 2026-11-30. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/717_kundguide_eldstadsfalt.md (5393 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/716/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Andringar bara i startklart/generators/kundguide.py, startklart/mejl/innehall.py, startklart/data/kommuner/{0160,0115,0188,0117,0162,0123,0163,0186,2380,2580}.json, startklart/data/byggr/ (bara de 10) och tester. data/regler/, migrations/, requirements, Dockerfile, docker-compose, static/ rors INTE. Inga varden hittas pa: saknas uppgift skriv "Fyll i". Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Sviten EN gang med bash scripts/svit.sh 717 (nohup & disown + sleep i forgrunden), aldrig seriell pytest tests/. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Tillatna testandringar: tests/test_kundguide_etjanst_717.py (ny) samt befintliga kundguide-/innehall-tester som andras av den godkanda andringen - varje andring med diff i rapporten.

Beteckningar:
BIX - data i profilerna
BIY - kundguiden
BIZ - tester, commit

Nyckelord:
BIX: etjanst_svar
BIY: kundguide
BIZ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/717/rapport.md.
Rapportrad: BIX, BIY, BIZ
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
