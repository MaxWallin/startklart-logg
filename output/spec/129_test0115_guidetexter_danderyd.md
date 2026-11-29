# Session 129 — Regressionen i test_a7_0115, kvarvarande montörstexter i guiden, Danderyds situationsplan som notis. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna W1–W6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/eldstad_mejl.md, docs/ref/frontend.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML och JS: riktig UTF-8.
- All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. startklart/generators/kundguide_layout.py ändras inte. Texter i den byts via d['texter'] som i session 128.
- Kommunernas krav och startklart/data/byggr/*.json ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas, inte heller tester du skriver i sessionen. Det gäller särskilt tests/test_frontend_eldstad_behavior.py.
- Montörsflödet (KUNDFLODE=0) ska se ut och fungera exakt som i dag.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav).
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE, även när orsaken verkar ofarlig. 'Flakigt' är ingen orsak: visa varför testet faller.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar gick igenom i session 127 men föll i varje hel svit i 128 och när filen kördes ensam (1 failed, 31 passed). Det går igenom när testet körs ensamt. Session 128 lade till eldKundflodeSidtexter() på DOMContentLoaded i static/js/eldstad.js, som hämtar /api/mejl/status. Trolig orsak, inte bevisad.
Guiden har kvar montörstexter med KUNDFLODE=1: 'Fil från mejlet', 'Saknas — kontakta din montör', 'Skicka startbeskedet vidare till din montör.', 'Montören installerar'.
Danderyds guide visar Situationsplan som en rad under 'Fält i e-tjänsten', och rubriken säger '4 filer att ladda upp' fast 3 ska laddas upp.

## W1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head dc973d9 (BASLINJE OK, annars STOPP). git log --oneline -3.

## W2 — test_a7_0115
a) Servern startad med server.sh. Kör testfilen tests/test_frontend_eldstad_behavior.py och testet ensamt. Visa felet i sin helhet.
b) Hitta orsaken: kör testfilen på 2e6c3fc (git stash eller git worktree i tmp, inte i arbetskatalogen) och på dc973d9, och visa skillnaden. Visa vilken ändring i 128 som gör att testet faller, med fil och rad.
c) Rätta koden, inte testet. Testfilen ska gå igenom tre gånger i rad. Visa alla tre slutrader.

## W3 — montörstexter i guiden med KUNDFLODE=1
a) Byt, bara när KUNDFLODE=1:
- 'Fil från mejlet' blir 'Fil i zip-filen'.
- För Fasadritning: 'Saknas — kontakta din montör' blir 'Saknas — du behöver ta fram en fasadritning. Fråga <firma> om du behöver hjälp.'
- 'Skicka startbeskedet vidare till din montör.' blir 'Skicka startbeskedet vidare till <firma>.'
- 'Montören installerar' blir '<firma> installerar'.
<firma> är Företagsnamn ur steg 2, eller 'firman' om fältet är tomt.
b) Andra rader med 'Saknas — kontakta din montör' (andra handlingar än fasadritning): ändra inte, lista dem som AVVIKELSE med kommun och handling.
c) Test: med KUNDFLODE=1 innehåller guidens text (pypdf, riktig körning mot lokal server) för alla fem kommuner inte orden 'montör', 'mejlet' eller 'mejl'. Med KUNDFLODE=0 är guidens text oförändrad (jämför med output/e2e_128/montor_0160/kundguide.pdf).

## W4 — Danderyds situationsplan som notis
a) En handling med lage=ej_tillamplig som finns i zip står inte som rad i tabellen 'Fält i e-tjänsten'. Den står bara som notis under tabellen med texten från session 128.
b) '<N> filer att ladda upp' räknar bara filer som har ett fält i e-tjänsten. För 0162 med befintlig skorsten blir det 3.
c) Övriga kommuner oförändrade: diff av guidens text för 0160, 0188, 0115 och 0117 mot output/e2e_128 visar bara ändringarna i W3.
d) Mejlet (KUNDFLODE=0) följer samma källa. Visa mejl_fulltext.txt för 0162 med KUNDFLODE=0.

## W5 — körning, hela sviten och dokumenten
a) Servern med KUNDFLODE=1 MEJL_AKTIV=0. e2e_prod.py --bas http://localhost:8000 --rokkanal befintlig --ut output/e2e_129/<kod> för alla fem. Spara guidens text som guide_text.txt per kommun. Visa guide_text.txt för 0160 och 0162 i sin helhet.
b) Servern med KUNDFLODE=0 MEJL_AKTIV=1. e2e_prod.py --bas http://localhost:8000 --rokkanal befintlig --ut output/e2e_129/montor_0162 för 0162 (inget utskick).
c) pytest-slutrad med servern igång (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern.
d) Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 129 överst), docs/ref/frontend.md, docs/ref/eldstad_mejl.md, docs/ref/tester.md. head -20 STATUS.md.

## W6 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short. bash scripts/server.sh status. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 129 --bas dc973d9, visa FALLNA KOMMANDON och SKIPPADE ur output/granskning/129.md. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
