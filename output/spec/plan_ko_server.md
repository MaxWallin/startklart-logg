# Plan: kon och testerna pa en server (Max 2026-11-29: "kor pa server", genomfors 2026-11-30)

Mal: arbetet stannar inte om Macen gar sonder, och testsviten gar fortare. Macen behovs bara for BankID-kartlaggning och nar Max vill se nagot i webblasaren.

## Serverval (Hetzner, samma konto som produktionen, men EGEN server - aldrig pa produktionsservern)
Priser efter Hetzners hojning 15 juni 2026, exkl. moms, ska kontrolleras i konsolen:
| Alt | Server | Karnor | Minne | Pris/man | Svit (uppskattning) |
|---|---|---|---|---|---|
| A | CCX13 | 2 dedikerade | 8 GB | ca 37-43 EUR (ca 450-500 kr) | ca 30-40 min (parallellt 2) |
| B | CCX23 | 4 dedikerade | 16 GB | ca 73-86 EUR (ca 850-1000 kr) | ca 15-20 min (parallellt 4) |
| C | CPX42 | delade | - | ca 69 EUR | varierar, delade karnor |
Rekommendation: B om snabbhet ar viktig (over budgeten 500 kr - kraver Max beslut); A ryms i budgeten men vinner framst oberoende, inte tid.

## Etapp 1 - Testerna pa servern (i morgon, ca 1/2 dag)
1. Max: bestaller servern i Hetzner-konsolen (Helsingfors, Ubuntu 24.04) och lagger in samma SSH-nyckel som Macen anvander mot produktionsservern. Ett klick + namn 'startklart-ko'.
2. Claude (ko-session fran Macen via ssh): anvandare 'ko', Python + beroenden, Playwright/Chromium, klon av StartKlart via skrivskyddad deploy-nyckel, .env + lokal_hemligt/ kopieras med scp (Max godkanner), brandvagg (bara ssh).
3. Claude: svit.sh kor parallellt (pytest-xdist, ny testberoende i requirements-dev - inget i produktionen). Jamfor resultat och tid mot Macen. Allt gront -> svit kors pa servern fran och med nu.
Klart nar: samma 4588/0 pa servern, och tiden ar matt.

## Etapp 2 - Kon pa servern (ca 1 dag)
1. Claude Code installeras pa servern; Max loggar in en gang (/login, klick i webblasaren).
2. Bevakaren (scripts/ko/bevakare.py) kors som systemd-tjanst i stallet for launchd.
3. Hur chatten lagger jobb: overgangsvis via Macen (chatten skriver output/ko/ som i dag, Macen speglar till servern varje minut). Slutligt: jobben laggs i ett privat GitHub-repo som servern laser - da behovs Macen inte alls. Kraver att chatten far skrivratt till GitHub (koppling) - beslutas i etapp 2.
4. Deploy fran servern i stallet for Macen (samma DEPLOY_GODKAND-rutin).
Klart nar: en hel dag kors utan att Macen ar pa.

## Etapp 3 - Backup fran servern
Nattlig backup (startklart-logg) och iCloud-kopian kors fran servern resp. Macen tills Macen ar ersatt.

## Max beslutar
1. Server A eller B (pengar).
2. .env och lokal_hemligt/ far kopieras till servern.
3. Etapp 2: skrivratt for chatten till ett privat GitHub-repo.

## Risker
- Sviten kan bete sig annorlunda pa Linux (sokvagar, typsnitt i PDF-ritningar) - etapp 1 jamfor mot Macen innan bytet.
- Hemligheter pa en till server - ssh bara med nyckel, ingen losenordsinloggning.
