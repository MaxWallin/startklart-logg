Session 758 - Nattlig text-backup av output/ till startklart-logg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/mall_backup_natt.md (1887 bytes). Las hela filen och kontrollera storleken med bash scripts/k.sh wc -c. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR/AVBRUTEN i output/ko/: STOPP.

Regler: ALDRIG cd i Bash (git -C). Aldrig git stash/reset/clean/push --force. Bash-anrop med push: timeout 600000 ms. Bara /Users/max/startklart-logg andras (plus output/korningar/758/ och output/backup_logg/). Inget i StartKlart-repot committas. Inga tester, ingen deploy, inga mejl, inget mot servern. Las aldrig inloggningsuppgifter/.env/lokal_hemligt; inga credential-/security-/keychain-kommandon. Hanger push: STOPP. Status OK bara nar provat. Anvand aldrig ScheduleWakeup eller Monitor. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BNR — backup

Nyckelord:
BNR: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/758/rapport.md.
Rapportrad: BNR
Sist i rapporten: HEAD och origin/main i /Users/max/startklart-logg, git status i StartKlart. VPS ej kontrollerad.
