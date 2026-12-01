# Session 717c - Efterrattning 717b: 0188 tillbaka i en-sida-testet (guiden ska rymmas pa en sida), rokkanalens marke/modell fran formularet, hela sviten gron. Pa main, INGEN deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJC, BJD, exakt de och inga andra.

## Bakgrund
717b (c9de884) gav ratt innehall men: (1) tests/test_kundguide_z3.py andrades sa att 0188 togs bort ur test_en_sida (guiden blev 2 sidor) - det ar att hoppa over ett test for gront och ar inte tillatet; (2) svit 4657/4 och bara de 4 tesen korades om efter fixturandringen - hela sviten har inte varit gron efter c9de884; (3) startklart/routes/eldstad.py skickar inte rokkanalens tillverkare/modell (sk_tillverkare/sk_modell) till kundguiden, sa 2380:s falt "Märke och modell på rökkanalen" blir "Fyll i" i produktion.

## BJC - rattning
1. Aterstall test_en_sida i tests/test_kundguide_z3.py sa att den parametriserar alla koder inklusive 0188 (som fore 717b). Ingen annan andring i den filen.
2. Fa kundguiden for 0188 (och alla andra) att rymmas pa en sida utan att ta bort innehall: t.ex. kortare tabellrader (ta bort etikettens avslutande ' *' i tabellen och markera obligatoriska med fetstil eller en gemensam fotnot), mindre radavstand i fyll-i-tabellen, kortare introtext. Teckenstorleken far inte bli mindre an brodtextens nuvarande. Redovisa hur.
3. startklart/routes/eldstad.py: skicka skorstenens tillverkare+modell (sk_tillverkare/sk_modell eller motsvarande) till kundguidens data sa att marke_modell_rokkanal fylls. Lagg ett test i tests/test_kundguide_etjanst_717.py som gar via routen eller den funktion routen anropar.
Nyckelord: en sida.

## BJD - tester, commit
1. Riktat: tests/test_kundguide_z3.py, tests/test_kundguide_etjanst_717.py, tests/test_kundguide_r5.py, tests/*eldstad*.
2. Hela sviten EN gang (bash scripts/svit.sh 717c). Maste vara gron (failed=0, errors=0). Kanda instabila far koras om seriellt en gang; annars STOPP utan commit.
3. Commit 'Ko 717c: kundguiden en sida for alla 10 + rokkanalens marke/modell fran formularet' + git push origin main. Ingen deploy.
Nyckelord: SAMLAT.
