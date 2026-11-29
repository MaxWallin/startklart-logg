# Session 185 — Bara heltal i block och enhet, nocklinjen bort ur planritningssteget, snurrande symbol när handlingarna genereras

Max 2026-10-18 08:40: (1) det går att skriva text i block och enhet, tillåt bara heltal, (2) ta bort mittlinjen, den stämmer inte när taket inte är symmetriskt mot planritningen, (3) samma snurrande symbol när handlingarna genereras som när man söker på fastighet. Körs på main. Ingen deploy (kräver Max), inga mejl, inga kommandon mot servern, mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under FM, FN, FO, FP, FQ, exakt de och inga andra.

## FM — baslinje
Baslinje enligt CLAUDE.md. HEAD ska vara 2215af6 = origin/main, annars STOPP. Hela sviten med lokal server: förväntat 2243 passed 1 skipped. Skriv BASLINJE.

## FN — bara heltal i block och enhet
- Hitta med grep alla inmatningsfält för block och enhet i fastighetsbeteckningen (static/index.html och static/js/*.js, t.ex. eld-block och eld-enhet, och motsvarande fält i övriga flöden). Visa grep-utdata.
- Fälten tar bara emot siffror 0-9: andra tecken tas bort direkt vid inmatning och inklistring, utan att markören hoppar. inputmode='numeric'. Återanvänd filtret från session 178 (_eldFiltrera / _eldFiltreraHeltal i static/js/eldstad.js) eller en gemensam hjälpfunktion; ingen ny logik där en finns.
- Servern: routen som tar emot block/enhet för fastighetssökningen och /api/generate/eldstad svarar 422 med svensk text 'Block och enhet ska vara heltal.' om block eller enhet inte bara är siffror. Visa raderna du ändrar.
- Nya tester (nya filer): Playwright 'ab1c2' -> '12' i eld-block och eld-enhet, inklistring '9:x' -> '9'; TestClient: block='12a' ger 422 med texten, block='12' går vidare som förut.
Nyckelord: inputmode='numeric'.

## FO — nocklinjen bort
- Ta bort allt som session 178 lade till för nocklinjen i steg 3: _eldBeraknaNockLinje, window.eldNockLinje, ritningen i eldDrawCanvas, etiketten 'Nock (husets mitt)', _eldNockVisas, _eldAvstandTillLinje, _eldUppdateraNockHint och raden #eld-nock-hint i static/index.html. Siffrorna i fasadfälten (178 EJ) ligger kvar.
- Tillåtna teständringar (Max 2026-10-18): hela filen tests/test_steg3_mittlinje_178.py tas bort (fyra tester: test_nocklinje_ritas_langs_langsta_axeln, test_hint_syns_nara_och_doljs_langt_ifran, test_pulpettak_ritar_ingen_linje, test_skarmbild_steg3_mittlinje). Inga andra tester.
- grep efter eldNockLinje, Nock (husets mitt) och eld-nock-hint i static/, tests/ och startklart/ ska ge 0 träffar (scripts/ redovisas men ändras inte).
- Nytt Playwright-test (ny fil, KUNDFLODE=1, Täby LAHÄLL 12:9): i steg 3 finns ingen window.eldNockLinje och inget #eld-nock-hint. Skärmbild output/e2e_185/steg3.png; öppna den med Read och beskriv.
Nyckelord: eldNockLinje.

## FP — snurrande symbol vid Handlingar
- Hitta med grep den snurrande symbolen som visas under fastighetssökningen (eld-btn-sok, CSS-klassen för spinnern). Visa utdata.
- Samma symbol (samma CSS-klass, ingen ny animation) visas när handlingarna genereras: i knappen/vyn som startar POST /api/generate/eldstad, från klick tills svaret kommit eller fel visats. Knappen är inaktiv under tiden. Vid fel tas symbolen bort och felet visas som i dag. Montörsflödet (KUNDFLODE=0) får samma beteende om det använder samma funktion; annars orört.
- Nytt Playwright-test (ny fil): fördröj svaret på /api/generate/eldstad med page.route (2 s), kontrollera att spinner-klassen syns och knappen är disabled under tiden och är borta efteråt; och att den är borta vid ett 503-svar. Skärmbild output/e2e_185/generera_snurra.png under väntan; öppna med Read och beskriv.
Nyckelord: spinner.

## FQ — svit och avslut
- Hela sviten: 2243 passed minus de fyra borttagna plus nya, 1 skipped, inga andra ändrade tester. Kör scripts/e2e_prod.py mot http://localhost:8000 för 0160 och 0162 (utan --skicka) till output/e2e_185/; zip.txt och falt_steg4.txt ('forhandsvisning: ok').
- Commit 1 (kod) och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: rubriken '## ⏳ Session 185 (2026-10-18) — ...' överst, ej deployad, 'Senast uppdaterad: 2026-10-18 (session 185)'; test_docs_storlek ska passera.
- pilotklart.py, sok_personnummer.py, kontrollera_integritet.py, spegla_docs.py. Servern stoppad. granska.py --session 185 --bas 2215af6 sist, rapporten efter. Skriv ordet granska.
