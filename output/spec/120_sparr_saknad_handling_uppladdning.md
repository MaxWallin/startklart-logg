# Session 120 — Inget ofullständigt underlag till kunden av misstag: uppladdning direkt i Observera-rutan och bekräftelse före utskick. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna M1–M8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/eldstad_mejl.md och docs/ref/frontend.md före M2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filen har å, ä, ö direkt.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte. Filerna i startklart/data/byggr/ ändras inte.
- Ingen ny migration och ingen ny miljövariabel. Inga fält i steg 1–3 tas bort eller döljs.
- Installera ingenting. Sidantal och text ur en PDF tas med pypdf.
- Vilka handlingar som saknas, och om de är 'kravs' eller 'valfri', kommer ur samma funktion som i dag (saknade_handlingar). Ingen egen lista byggs på sidan eller i routen. Resultatsidan, mejlet, guiden och spärren ska alltid visa samma sak.
- Uppladdade filer kontrolleras med validera_uppladdning innan något skrivs till disk. Kundens namn och e-post lagras inte.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply. Rör inte Neon-vakten i tests/conftest.py.
- Tester bygger inte på påhittade dictar: underlaget skapas genom de riktiga routerna, med filerna i tests/_pdf_hjalp.py. Ett befintligt test får ändras bara när det prövar ett beteende som den här filen uttryckligen ändrar. Lista varje sådant test med gammal och ny förväntan.
- Varje kommando som faller redovisas med sin utdata, även när ett nytt försök lyckas, och antalet försök anges.
- Ett STOPP i den här filen är ett stopp. Bedöm inte själv att det går att fortsätta.
- Skriv orsaken bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades. En punkt som bara delvis är gjord är AVVIKELSE, inte OK.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 119)
Deployen är godkänd: produktion kör e767a0f, guiderna för alla fem kommuner är rätt i output/e2e_prod_119/, och exakt ett mejl gick ut.
Tre avvikelser i session 119:
1. L1 fann en ändring i startklart/config.py (STARTKLART_OUTPUT_DIR från session 115). Specifikationen sa STOPP, men sessionen fortsatte på egen bedömning.
2. Körningen för 0160 mot produktion föll fyra gånger, inte en: trakten skrevs 'LAHu00c4LL' i skalet. Rapporten skrev en gång.
3. Rapportens steglistor för 0160 och 0188 saknade steg som finns i guiderna.
Det som byggs nu: i alla skarpa körningar hittills har kunden fått 'Fasadritning: saknas, kontakta din montör'. Montören ska kunna rätta det på sista sidan, och ska inte kunna skicka ett ofullständigt underlag utan att ha sett det.

## M1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara e0afc27, annars STOPP), pytest-slutrad med lokal server igång.

## M2 — uppladdning i Observera-rutan
a) Visa med grep hur Observera-raderna byggs på resultatsidan och hur filerna från steg 2 skickas till /api/generate/eldstad.
b) Varje rad i Observera som gäller en handling montören kan ladda upp (fasadritning, prestandadeklaration skorsten, och konstruktionshandling när den saknas) får en knapp på raden: 'Ladda upp fasadritning', 'Ladda upp prestandadeklaration' och så vidare. Det gäller både krävda och valfria handlingar. Fasadritning tar flera filer, som i steg 2.
c) När montören har valt fil genereras handlingarna om med samma uppgifter som förut plus filen, utan att något fylls i igen, och sista sidan visas på nytt. Raden försvinner då ur Observera, och filen står bland handlingarna, i mejlets bilagor och i guidens tabell.
d) Godkänns filen inte av servern visas serverns feltext vid raden, och ingenting annat på sidan ändras.
e) Test med Playwright mot lokal server: en giltig PDF laddas upp som fasadritning via knappen, raden försvinner och förhandsvisningens fillista innehåller fasadritningen. En ogiltig fil ger feltexten och raden står kvar.

## M3 — bekräftelse före utskick när en krävd handling saknas
a) /api/mejl/forhandsvisa lämnar ut 'saknas_kravs': etiketterna för de krävda handlingar som saknas, ur saknade_handlingar. Valfria ingår inte.
b) /api/mejl/skicka svarar 400 med texten 'En handling som kommunen kräver saknas. Bekräfta att du vill skicka ändå.' när minst en krävd handling saknas och fältet 'bekraftat_saknas' inte är true. Saknas ingen krävd handling har fältet ingen betydelse. Kontrollen görs före räknarna och före utskicket, och ingenting loggas i mejl_utskick för ett avvisat försök.
c) Rutan 'Bekräfta utskick': när saknas_kravs inte är tom visas en varning överst i rutan, 'Fasadritning saknas. Kommunen kräver den, och kunden kan inte lämna in en komplett anmälan utan den.' (handlingens etikett först, en rad per handling), och en kryssruta: 'Skicka ändå. Jag ordnar det som saknas med kunden.' Knappen 'Skicka' är inaktiv tills rutan är ikryssad. När inget krävt saknas ser rutan ut som i dag.
d) Tester genom routerna: krävd saknas utan bekraftat_saknas ger 400 och ingen rad i loggen (logg-funktionerna ersatta och räknade); med bekraftat_saknas går utskicket vidare (transporten ersatt); bara valfri saknas ger utskick utan fältet. Playwright: kryssrutan styr knappen.

## M4 — scripts/e2e_prod.py
a) Kryssar i rutan från M3 när den finns, och skriver raden SAKNAS_BEKRAFTAT: ja, nej eller ingen ruta i resultatsida_text.txt.
b) --trakt, --block och --enhet blir valfria. Utelämnas de hämtas fastigheten för --kommun ur config/testfastigheter.csv. Anges de gäller de som i dag. Test: fastigheten för var och en av de fem kommunerna läses rätt ur filen, med Ä i LAHÄLL.

## M5 — körning lokalt
Kör scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_120/lokalt_0160 (MEJL_AKTIV=1, utan --skicka, fastigheten ur filen) och samma för 0117. Visa för båda: cat resultatsida_text.txt och ls -l på mappen. Spara dessutom, från Playwright-testerna i M2 och M3, skärmbilderna output/e2e_120/observera_knapp.png, output/e2e_120/efter_uppladdning.png och output/e2e_120/bekrafta_saknas.png.

## M6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, högst 1 skipped, och tiden ska synas), grep efter Neon-vaktens felsträng i loggen för körningen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## M7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 120 överst. Under Nästa står 'Deploy av session 120' först. docs/ref/eldstad_mejl.md: uppladdningen i Observera, saknas_kravs och bekraftat_saknas. docs/ref/tester.md: e2e_prod.py utan --trakt. Visa head -20 STATUS.md.

## M8 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
