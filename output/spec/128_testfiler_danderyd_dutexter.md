# Session 128 — Testfiler till tests/fixtures, SKIPPADE på sista hela sviten, Danderyds guidetext, pilotklart enligt fasadbeslutet, texterna till 'du' i kundflödet. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna V1–V8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md, STATUS.md, docs/ref/eldstad_mejl.md, docs/ref/frontend.md och docs/ref/tester.md först. Hitta filer med grep.
- Sessionen körs av kön utan fönster. Ingen svarar på frågor.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML och JS: riktig UTF-8.
- All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Högst 60 rader per Write eller Edit. startklart/generators/kundguide_layout.py ändras inte.
- Kommunernas krav och startklart/data/byggr/*.json ändras inte. Ett namn, fält-id eller alternativ lånas aldrig från en annan kommun.
- Ett befintligt test får inte ändras så att det förväntar sig något annat, tas bort eller skippas, inte heller tester du skriver i sessionen. Enda undantag: de förväntningar som V5 och V6 räknar upp. Går ett test inte att få grönt: AVVIKELSE med utdata.
- Montörsflödet (KUNDFLODE=0) ska se ut och fungera exakt som i dag.
- Installera ingenting. Inga riktiga mejl. Ingen deploy. Ingenting mot produktion. Mot Neon endast SELECT. Inget skript med --apply eller --skicka.
- Varje fallet kommando redovisas i rapporten med tid, kommando och utdata (Fallkrav).
- Ett STOPP är ett stopp. OK bara när det prövades. Delvis gjort är AVVIKELSE, även när orsaken verkar ofarlig. EJ KÖRD med orsak. Orsaker visas med utdata, de antas inte.
- Gör inget utöver det som står här. Fel du hittar redovisas, de rättas inte.
- Commit och push utan fråga. Avsluta efter rapporten.

## Bakgrund
Beslut av Max 2026-10-12:
1. De 18 prestandadeklarationerna som tests/test_parser_dop_pdf.py läser flyttas från output/e2e_102/pdfs/ till tests/fixtures/dop_pdfs/, så att gallring aldrig tar dem.
2. Rubriken SKIPPADE i granska.py bedömer bara sista hela sviten.
3. Danderyds guide: ingen påhittad rubrik 'Övrigt'. I stället texten 'Situationsplanen finns i zip-filen men behöver inte laddas upp. Danderyds e-tjänst har inget fält för den.'
4. Fasadritning krävs i alla fem kommuner även vid befintlig skorsten. scripts/pilotklart.py och dess test ska följa det.
5. Med KUNDFLODE=1 är det kunden själv som läser sidan och guiden. Texterna skrivs till 'du'.

## V1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py --head 2e6c3fc (BASLINJE OK, annars STOPP). git log --oneline -3.

## V2 — testfilerna
a) Flytta output/e2e_102/pdfs/*.pdf till tests/fixtures/dop_pdfs/. Lägg tests/fixtures/dop_pdfs/ i .gitignore (filerna är tillverkarnas dokument och checkas inte in).
b) tests/test_parser_dop_pdf.py läser från tests/fixtures/dop_pdfs/. Det är en ändring av sökvägen, inte av vad testet förväntar sig. Visa diffen.
c) scripts/hamta_test_dop.py skriver till tests/fixtures/dop_pdfs/.
d) Gallringen (scripts/gallra_lokalt.py och scripts/gallra_126.py) rör aldrig tests/. Visa var det framgår.
e) python3 -m pytest tests/test_parser_dop_pdf.py -q -rs: 0 skipped.

## V3 — SKIPPADE på sista hela sviten
I scripts/granska.py: en hel svit är en pytest-slutrad med minst 1000 passed. 'FLER AN 1 SKIPPAD' gäller bara sista hela sviten. Finns ingen hel svit i loggen: raden 'INGEN HEL SVIT'. Tester för båda. Kör granska.py --session 127 --bas 44ecee2 --logg output/korningar/127/k.log och visa rubriken SKIPPADE (förväntat: ingen FLER AN 1 SKIPPAD).

## V4 — Danderyds guidetext
a) Ta bort fallbacken med rubriken 'Övrigt (ingen egen rubrik för situationsplan)' i startklart/mejl/upload.py.
b) För en handling med lage=ej_tillamplig som ändå finns i zip visar guiden och mejlet texten '<Etikett> finns i zip-filen men behöver inte laddas upp. <Kommunnamn>s e-tjänst har inget fält för den.' Etikett och kommunnamn ur datan. Samma källa för guide och mejl.
c) Raden 'Situationsplan krävs ej.' i Danderyds text får stå kvar om den kommer ur 0162.json, men visa var den kommer ifrån.
d) Hela texten ur kundguide.pdf (pypdf) för alla fem kommuner före och efter, med befintlig skorsten och KUNDFLODE=1. Visa diff per kommun. Bara 0162 får skilja sig i V4.
e) tests/test_zip_i_guide_och_mejl.py ska fortsatt gå igenom.

## V5 — pilotklart enligt fasadbeslutet
scripts/pilotklart.py: fasad_rokkanal_typer för 0160 får även 'befintlig'. tests/test_pilotklart.py: test_matris_taby_fasad_ej_befintlig ersätts av test_matris_alla_fasad_befintlig som kräver 'befintlig' för alla fem. Detta är den enda tillåtna ändringen av en befintlig förväntan i V5. Visa diffen och python3 scripts/pilotklart.py.

## V6 — texterna till 'du' med KUNDFLODE=1
a) Skriv först output/e2e_128/texter_fore.txt: varje text kunden ser med KUNDFLODE=1 på sidan (steg 1–4 och sista sidan), i guiden, i pilotrutan och i resultatsida_text.txt, med fil och rad där texten finns. Visa filen.
b) Regler för omskrivningen, bara när KUNDFLODE=1:
- 'kunden', 'kundens', 'fastighetsägaren' blir 'du', 'din', 'ditt'.
- 'montören', 'din montör', 'installatören' blir firmans namn ur fältet Företagsnamn. Saknas namnet: 'firman'.
- Inga hänvisningar till mejl ('har du fått i mejlet' och liknande). I stället: 'finns i zip-filen du laddade ner'.
- 'Frågor?' i guiden pekar på firman: firmans namn, kontaktperson och telefon ur steg 2.
- Inga andra ändringar i sak. Korta meningar. Ingen ny information som inte redan finns.
c) Text som bara finns i startklart/generators/kundguide_layout.py ändras inte: lista den som AVVIKELSE med fil och rad.
d) Med KUNDFLODE=0 är alla texter oförändrade. Test som jämför texterna med KUNDFLODE=0 före och efter (läst ur sidan och guiden i riktig körning).
e) Skriv output/e2e_128/texter.md: tabell med varje ändrad text, före och efter, fil och rad. Visa filen.
f) Befintliga tester som läser exakt text och som nu får 'du'-text med KUNDFLODE=1: räkna upp dem med den gamla och nya förväntan innan de ändras. Bara texten får ändras, inget annat i testet.

## V7 — körning, hela sviten och dokumenten
a) Servern med KUNDFLODE=1 MEJL_AKTIV=0. e2e_prod.py --rokkanal befintlig --ut output/e2e_128/<kod> för alla fem. Visa resultatsida_text.txt och de första 40 raderna ur kundguidens text för 0160 och 0162. Spara skärmbild av sista sidan för 0160.
b) Servern med KUNDFLODE=0 MEJL_AKTIV=1. e2e_prod.py --rokkanal befintlig --ut output/e2e_128/montor_0160 för 0160 (inget --skicka). Visa att texterna är som i output/e2e_120/lokalt_0160 i sak (diff av resultatsida_text.txt och mejl_fulltext.txt).
c) pytest-slutrad med servern igång (inget fel, högst 1 skipped, tiden syns), grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log (0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Stoppa servern.
d) Dokumenten enligt 'Dokumentregler' i CLAUDE.md: STATUS.md (session 128 överst), docs/ref/frontend.md (du-texterna), docs/ref/eldstad_mejl.md (Danderyd), docs/ref/tester.md. head -20 STATUS.md.

## V8 — commits, granskning, spegling
Kod + push. Dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. git show --stat HEAD och git status --short (tests/fixtures/dop_pdfs ska inte synas). bash scripts/server.sh status. python3 scripts/spegla_docs.py. git rev-parse HEAD origin/main. Sist av alla kommandon: python3 scripts/granska.py --session 128 --bas 2e6c3fc, visa FALLNA KOMMANDON och SKIPPADE ur output/granskning/128.md. Skriv därefter rapporten, med ett avsnitt Förslag. Ingen deploy.
