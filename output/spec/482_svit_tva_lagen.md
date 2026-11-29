# Session 482 — Verktyg: svit.sh kor kundflodestesterna mot en server i kundflodet (KUNDFLODE=1). Dagtid pa main. Ingen deploy. Orsak: deploy 481 STOPP i WG — 8 failed, 7 igen vid omkorning, alla miljo: test_skorsten_ren_473 x4 ('window._KUNDFLODE === true' timeout), test_skorsten_nock_475 dator (rad 'Beraknas nar eldstaden ar placerad'), test_samtidighet_476 x2 (400 'Entreprenorens namn saknas' = montorsflodets krav). test_steg3_355 foll i sviten men passerade vid omkorning (instabil). Produktionen kor KUNDFLODE=1; sviten startar servern i montorslaget.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WL, WM, WN, exakt de och inga andra.

## Regler
- Som output/spec/480_innervagg_genom_yttervagg.md ## Regler (las den). Ingen produktionskod andras (startklart/, static/, data/ orort). Inga tester andras, tas bort eller skippas — inga asserts, inga skip-markeringar. Bara scripts/svit.sh, en ny listfil scripts/svit_kundflode.txt och dokumentation (docs/ref/ko.md eller motsv., STATUS.md).
- Hela sviten FAR koras i denna session (bash scripts/svit.sh 482, nohup + disown + sleep i forgrunden, aldrig pytest tests/ direkt) — webblasarnas internet pa Macen kan paverkas till omstart.

## WL — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (25bad2c eller senare, alla 40 tecken). Visa svit.sh (hur servern startas, KUNDFLODE, PILOTSPARR, port, hur resultatraden lases). Ta fram vilka testfiler som kraver kundflodet: grep i tests/ efter '_KUNDFLODE === true', 'KUNDFLODE=1', 'kundflode' i docstring + de 7 fallna ovan. Kor varje kandidatfil en gang mot lokal server KUNDFLODE=0 och en gang KUNDFLODE=1 (scripts/server.sh); tabell fil | KUNDFLODE=0 | KUNDFLODE=1. Filer som gar i bada lagen stannar i fas A. Skriv BASLINJE.
Nyckelord: BASLINJE.

## WM — rattning
1. scripts/svit_kundflode.txt: en testfil per rad (bara de som kraver KUNDFLODE=1 enligt WL).
2. scripts/svit.sh: fas A = alla tester utom listan, server som i dag; fas B = servern omstartad med KUNDFLODE=1 (ovriga env som i dag), bara listan. Samma xdist-installning. Slutraden SVIT RESULTAT summerar bada faserna (passed/failed/errors/skipped) och visar faserna var for sig; STOPP-reglerna galler summan; varje fas loggar till /tmp/svit_<NNN>.log (fas B tillagd sist). Servern stoppas efter fas B. SVIT_FILER fungerar som forr (fas B bara om SVIT_FILER innehaller nagon fil i listan).
3. Instabila test_steg3_355: kor filen 3 ganger i fas A-miljo; faller den: redovisa testnamn och orsak (inget andras), lagg i rapportens Forslag.
Nyckelord: svit_kundflode.

## WN — prov, avslut
bash scripts/svit.sh 482: krav 0 failed, 0 errors, skipped <= 10, passed >= 3612. Visa bada fasernas slutrader + SVIT RESULTAT. Faller nagot: kor den filen om en gang i ratt lage; faller igen: redovisa (STOPP for deploy, inget andras).
Commit med STATUS.md i SAMMA commit ('## Session 482 (2026-11-10) — Sviten i tva lagen' overst, 'Senast uppdaterad: 2026-11-10 (session 482)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 482 --bas <HEAD fran WL, alla 40 tecken> sist; rapporten aven till output/korningar/482/rapport.md. Skriv ordet granska.
Nyckelord: granska.
