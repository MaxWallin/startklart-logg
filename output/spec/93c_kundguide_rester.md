# Session 93c — Kundguiden: rester efter 93a, och underlag om Contura i8

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna T1–T8, exakt de och inga andra.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII (unicode-escapes), enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 93a (kontrollerat i output/e2e_93/)
Bra: strukturen följer skissen, filnamnen följer innehållet, 'montören' är rättstavat, tabellerna ryms, den långa webbadressen är borta.
Kvar: punkterna T2–T5 nedan.

## T1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## T2 — Contura i8 och i1, underlag på disk (endast läsning)
Frågan: användaren valde Contura i8 och fick en prestandadeklaration som ser ut att gälla i1.
- SELECT ur produktregistret för varumärke Contura där modell eller soknamn innehåller 'i8' eller 'i1': id, modell, soknamn, en_standard, dop_nummer, status, dokumentnyckel, sha256. Visa raderna.
- Visa med grep hur eldstadsrouten väljer dokument för vald modell.
- Hämta dokumentet som i8 pekar på till output/e2e_93c/dop_i8.pdf och skriv dess text (pypdf) till output/e2e_93c/dop_i8.txt. Gör samma sak för i1 (dop_i1.pdf, dop_i1.txt).
- Visa sha256 för båda filerna och raderna i texterna som nämner modellnamn (grep -n -i 'contura').
- Slutsats i klartext: samma dokument eller olika, och nämner dokumentet för i8 modellen i8? Ändra ingenting i databasen.

## T3 — zip och uppladdningstabell
a) 0162: zip innehåller 'situationsplan.pdf' med internt namn, och guiden ber kunden ladda upp den i 'Övrigt' fast noten säger att situationsplan inte krävs. I session 87d innehöll zip för 0162 ingen separat situationsplan. Återställ det: en handling vars fält är ej_tillamplig ligger inte i zip och inte i guiden.
b) Ingen zip-medlem utöver handlingspaket.pdf och kundguide.pdf får sakna löpnummer. Test per kommun.
c) 0115: raden 'Fasadritningar med marklinjer — Saknas' är fel, fältet är valfritt. Valfria fält utan fil utelämnas. 'Saknas, kontakta din montör' visas endast för fält med lage kravs. Test per kommun mot lage i data.
d) Raden 'Saknas, kontakta din montör' ska synas: fet text i samma bärnstensfärg som .warn-box, inte grå.

## T4 — noterna till kunden
- Inga fält-id:n som '(OST-BYGG-PBL_1180)', inga rader med 'Källa: ...', ingen dubbel inledning som 'Obs: OBS:' eller 'Obs: Slutbesked:'. Källor och id:n stannar i data.
- Lägg vid behov en kundanpassad text per not i data (till exempel nyckeln kundtext) och en flagga för noter som inte ska visas för kunden.
- En not som bara upprepar uppladdningstabellen (vilken fil i vilket fält) visas inte.
- Noterna samlas i en ruta 'Bra att veta' efter stegen och före 'Vad händer sen?'. Ingen notruta före steg 1.
- Test för alla fem kommunerna: guidens text innehåller inte 'PBL_', 'Källa:' eller 'Obs: OBS'.

## T5 — utseende
a) Texten 'Skanna med mobilen' klipps i högerkanten. Lägg den under QR-koden, innanför marginalen.
b) Sidfoten visar 'Sida 1 av 1' på första sidan av två. Rätt totalantal på alla sidor.
c) 'Ta ca 10–15 minuter' ska vara 'Tar cirka 10–15 minuter'.
d) Sidhuvudet: 'StartKlart' överst, sedan rubriken, sedan raden 'Installation av eldstad · Täby kommun · Lahäll 12:9'. Kommunnamnet skrivs med stor första bokstav, inte versaler, och upprepas inte i fastighetsbeteckningen.
e) Ta bort den tomma ytan ovanför knappen i inloggningssteget.
f) Tidslinjen: fem numrerade cirklar förbundna med en vågrät linje, etiketter i mörk text. Inga lodräta streck.
g) Bocklistan: gröna bockar, filnamnen i mörk text.
h) Tabellrubriken 'Svar vid detta ärende' ska vara 'Skriv så här'.

## T6 — riktiga paket och kontroll
- Generera riktiga paket utan mockar för 0160, 0188, 0115, 0162, 0117 som i 93a, modell Contura i8.
- Kopiera till output/e2e_93c/: kundguide_{kod}.pdf och zip_{kod}.txt med hela utdata från unzip -l (med storlekar).
- Kontroll per kommun, visa utdata: varje zip-medlem utöver handlingspaket.pdf och kundguide.pdf har löpnummer och finns i guidens text; guidens text saknar 'PBL_', 'Källa:', 'Obs: OBS', 'Ovrig' och 'monter'; antal sidor; sidfoten på sida 1 anger rätt totalantal; rader med 'Saknas' finns endast för fält med lage kravs.
- Redovisa ls -la output/e2e_93c/.

## T7 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## T8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
