`svit.sh` kan knyta `SVIT RESULTAT`/`SVIT STOPP` till `deploy_fore.py` sa deployskriptet avbryter sig sjalvt vid `SVIT STOPP`. Nytta: deployen stoppar oavsett vad nattchatten rapporterar. Risk: mindre, lagg till en grep efter raden med klar exit-kod.
Lagg en `scripts/hooks/pre-deploy.py`-kontroll som laser `/tmp/svit_<NNN>.log` och spar `git push origin main` nar deploy-prompten ar aktiv och raden `SVIT RESULTAT` eller `SVIT STOPP` saknas. Nytta: fler sakerhetsspar runt deploymoment. Risk: liten; latt att slappa igenom via tydlig env.
Overvag att skrota `--dist=loadfile` till forman for `--dist=loadgroup` eller fil-tagning sa Playwright-filer inte alla hamnar pa en worker (var orsaken till 833 s i 338). Nytta: snabbare svit. Risk: fasta portar i module-fixtures kan krocka.
HEAD lokalt: `a8133bf13cce58eec24de37771225bd34184f581`
origin/main: `a8133bf13cce58eec24de37771225bd34184f581`
VPS: ej kontrollerad.
