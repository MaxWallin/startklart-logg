Push till startklart-logg misslyckades med HTTP 400. Vanlig orsak nar man pushar en stor rot-commit over HTTP: standardbufferten ar for liten. En vanlig fix ar `git config http.postBuffer 524288000` (eller 1 GB) pa den lokala kopian. Krav godkannande av Max innan retry.
Alternativ: dela upp historik i flera mindre commits/pushes, eller anvand SSH i stallet for HTTPS.
Nar push lyckats behover StartKlart-sidan fortfarande fa in `scripts/backup_logg.sh` + `scripts/backup_logg_sakerhet.py` (BHR 3). Dessa ligger nu otrackade.
