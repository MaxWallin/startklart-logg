# Session 117 — Tydligare texter: kundguiden, mejlet och pilotinformation på webbsidan. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna J1–J8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/eldstad_mejl.md och docs/ref/kommuner_byggr.md före J2, docs/ref/frontend.md före J4. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filen har å, ä, ö direkt.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte. Bara texter och data som skickas in till layouten ändras.
- Mejlets och guidens fält, filer och länk kommer även efter ändringen ur samma funktioner. Mejlets bilagor är exakt zip-filens medlemmar.
- Ingen ny migration och ingen ny miljövariabel. Inga fält i montörens formulär tas bort eller döljs i den här sessionen.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply. Rör inte Neon-vakten i tests/conftest.py.
- Tester bygger inte på påhittade dictar: texten hämtas samma väg som i produkten. Ett befintligt test får ändras bara när det prövar en text som den här filen uttryckligen ändrar. Lista varje sådant test med gammal och ny förväntan.
- Skriv orsaken bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av den skarpa körningen i session 113, Täby)
Kundguiden och mejlet fungerar men är otydliga på fem ställen:
1. Steget 'Sökanderoll' står som steg 5, före 'Fyll i uppgifter' och 'Ladda upp handlingar', fast texten själv säger att frågan kommer efter bilagesteget.
2. 'Välj åtgärd i listan (t.ex. Eldstad)' är vagt.
3. Guiden säger inte vem som gör vad efter inskick, och Täbys guide säger inte att man inte får elda före slutbesked.
4. Mejlet upprepar guidens åtta steg.
5. Webbsidan säger inte att kunden under piloten lämnar in själv.
Svaret 'Påverkas fasad: Nej' vid invändig rökkanal följer e-tjänstens hjälptext och ändras inte.

## J1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 99778c6, annars STOPP), pytest-slutrad med lokal server igång.
Redovisa också, utan att rätta: python3 scripts/gallra_lokalt.py utan --radera och den regel i skriptet som avgör vad som gallras (grep). Efter session 116 låg 21 körmappar kvar i output/ och skriptet raderade 0.

## J2 — kundguiden
a) Stegordning. Visa med grep var stegen byggs (steg_lista) och visa för var och en av 0160, 0188, 0115, 0117 och 0162 i vilken ordning sidorna kommer i e-tjänsten enligt startklart/data/byggr/{kod}.json. Guidens steg ska stå i samma ordning som e-tjänstens sidor. Där datan visar att sökanderollen kommer efter bilagorna flyttas steget dit, och orden '(efter bilagesteget)' tas bort. Visar datan inte ordningen för en kommun: lämna den kommunen orörd och skriv EJ FASTSTÄLLT.
b) Åtgärden. 't.ex.' tas bort. Finns alternativets exakta namn i data/byggr eller i docs/ref/kommuner_byggr.md skrivs det ut (Täby: 'Välj Eldstad i listan. Klicka Nästa.'). Annars: 'Välj alternativet för eldstad i listan. Klicka Nästa.'
c) Steg 1 får texten: 'Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.'
d) Bra att veta-rutan (noter) får för alla kommuner, före kommunens egna noter:
   - 'Installationen får inte börja förrän kommunen har gett startbesked. Skicka startbeskedet vidare till din montör.'
   - Bara när ärendet är en anmälan: 'Kommunen ska ge besked inom fyra veckor från att anmälan är komplett, och tar ut en avgift enligt sin taxa.'
   - Bara när ingen av kommunens egna noter innehåller ordet slutbesked: 'Elda inte förrän du har fått slutbesked.'
e) Tidslinjen: punkt 3 heter 'Montören installerar' och punkt 4 'Sotaren besiktar'. Punkt 1, 2 och 5 är oförändrade.
f) Guiden ska fortfarande vara en sida för alla fem kommuner. Tester genom de riktiga funktionerna: stegordningen per kommun, att 't.ex.' inte finns kvar, noterna enligt d, tidslinjens fem namn.

## J3 — mejlet
a) Avsnittet 'SÅ HÄR GÖR DU' med de numrerade stegen tas bort ur både text/plain och HTML. I stället, före länken till e-tjänsten: 'Öppna kundguide.pdf först och följ stegen där.'
b) Allt annat är oförändrat: hälsning och montörens meddelande, länken, BILAGOR med samma rader som guidens tabell, FRÅGOR?, avsändarraden och integritetslänken.
c) text_plain i /api/mejl/forhandsvisa och /api/mejl/skicka är fortfarande exakt mejlets text/plain. Test genom routerna: texten innehåller inte 'SÅ HÄR GÖR DU', innehåller 'kundguide.pdf' och har samma bilagerader som guiden.

## J4 — webbsidan
a) Pilotinformation. En ruta överst i den första vyn på webbsidan, före valet av ärende, i designsystemets befintliga färger (--blue-light). Rubrik: 'Pilot'. Text, ordagrant: 'Under piloten skickar kunden själv in anmälan till kommunen, med det underlag som StartKlart tar fram. I nästa fas blir StartKlart ombud och sköter hela ärendet åt kunden.' Rutan ska synas utan att rulla i 1280×800 och i 390×844 och går inte att stänga. Test med Playwright mot lokal server: rutan är synlig i båda storlekarna och texten är ordagrant den ovan.
b) Underrubriken i eldstadsflödet, 'Kontrollplan och situationsplan för din anmälan om installation av eldstad eller rökkanal.', byts mot 'Handlingar till kundens anmälan om installation av eldstad eller rökkanal.'
c) Villkorstexten står i dag både under knappen 'Skicka underlaget till kunden' och i rutan 'Bekräfta utskick'. Den ska stå en gång: i rutan 'Bekräfta utskick', intill knappen 'Skicka'. Villkorsversionen skickas som förut.
d) scripts/e2e_prod.py sparar också startsida.png (första vyn, 1280×800) innan flödet börjar.

## J5 — körning lokalt
Kör scripts/e2e_prod.py mot http://localhost:8000 (MEJL_AKTIV=1, utan --skicka) för 0160 LAHÄLL 12:9, 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4 och 0162 MENJA 6 till output/e2e_117/lokalt_<kod>/. Visa för var och en: hela mejl_fulltext.txt, antal sidor i kundguide.pdf (ska vara 1) och guidens text med pdftotext -layout. Visa ls -l output/e2e_117/lokalt_0160/.

## J6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, högst 1 skipped, och tiden ska synas), grep efter Neon-vaktens felsträng i loggen för körningen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## J7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 117 överst; raden om 'Slutbesked ansökan' tas bort ur Kända rester; under Nästa läggs 'Deploy av session 117' först. docs/ref/eldstad_mejl.md: mejlets nya uppbyggnad och guidens noter. docs/ref/frontend.md: pilotrutan. Visa head -20 STATUS.md.

## J8 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
