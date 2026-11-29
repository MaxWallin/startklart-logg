`scripts/granska.py` kopplar en exit-kod fran bakgrunds-pytest till ett annat kommando nar flera kor nara varandra; raderna `grep -n ...` och `ls docs/ref/` fick pytest-slut som sista rad. Nytta: fallna-listan blir sann. Risk: parsern maste forsta k.sh-flodet battre.
Hooken `sparra_kommando.py` blockerar alla Bash-kommandon som innehaller strangen `DEPLOY_GODKAND`, aven `git commit -m "...DEPLOY_GODKAND"`. Nytta: slapp `git commit`/`grep`/`git log` som undantag. Risk: smalare sparr kan missa nagot elakt — behall hellre och dokumentera `git commit -F` som vag.
`scripts/baslinje.py` kraver absolut ren katalog, sa en otrackad Logga_in_Claude_Code.applescript blockerar baslinjen varje session. Nytta: lagg filen i `.git/info/exclude` eller mv den ur repot. Risk: engangsatgard fran Max.
HEAD lokalt: 7b1c907dda2c28fa4da81e9578c6f39b19a540c3
origin/main: 7b1c907dda2c28fa4da81e9578c6f39b19a540c3
VPS: d2854f9 (kontrolleras inte enligt prompten).
