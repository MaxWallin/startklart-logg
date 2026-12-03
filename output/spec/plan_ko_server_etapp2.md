# Forslag: ko-servern etapp 2 (Claude, 2026-12-02; Max Godkanns forslaget 2026-12-02 fraga 3)

Mal: en hel dag kors utan att Macen ar pa. Macen behovs bara for BankID och nar Max vill se nagot.

## Steg (i ordning, en ko-session per steg; ssh-steg kraver DEPLOY_GODKAND + ordagranna kommandon + Max Godkanns pa prompten)
1. Claude Code pa startklart-ko (ssh-session fran Macen): Node LTS + claude-cli for anvandaren 'ko'. Inloggning: Max gor ETT klick i webblasaren pa en lank som sessionen skriver i rapporten (inloggningslank fran servern). Max kor aldrig terminalen. Om lanken inte gar att fa utan interaktiv terminal: alternativ API-nyckel i serverns miljo (Max beslutar, kostnad per anvandning).
2. Bevakaren som systemd-tjanst (startklart-bevakare.service, Restart=always) + vakten; loggar till /home/ko/StartKlart/output/ko/. Provas med ett tomt testjobb (ingen kod, bara rapport).
3. Jobbvag overgang: Macen speglar output/ko/ och output/spec/ till servern varje minut (rsync over ssh, launchd), och KLAR/rapporter tillbaka. Chatten arbetar som i dag.
4. Jobbvag slutlig: privat GitHub-repo startklart-ko-jobb. Chatten skriver dit (GitHub-koppling med skrivratt bara till det repot), servern hamtar varje minut med skrivskyddad deploy-nyckel. Da behovs Macen inte.
5. Deploy fran servern (samma DEPLOY_GODKAND-rutin, samma efterkontroll).
6. Klart nar: en hel arbetsdag med Macen avstangd.

## Max beslutar (separat klickfraga nar steget kommer)
- Steg 1: inloggningssatt (klick-lank / API-nyckel).
- Steg 4: GitHub-koppling med skrivratt till startklart-ko-jobb.
- Steg 5: deploy fran servern.

## Risker
- Tva koer samtidigt (Mac + server) far aldrig kora samma jobb: under overgangen ar Macens bevakare avstangd for jobb som speglats (lasfil per NNN).
- Hemligheter pa servern finns redan sedan etapp 1 (.env, lokal_hemligt/).

## Ordning mot ovrigt
Fas B (prio 1 i dag) gar forst i kon; etapp 2 steg 1 laggs i kon nar Max godkant ssh-prompten.
