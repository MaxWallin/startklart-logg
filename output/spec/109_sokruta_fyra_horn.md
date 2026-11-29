# Session 109 — Flygbildens sökruta räknas från kartans fyra hörn. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna A1–A6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före A2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv aldrig ett påstående om Lantmäteriets data som utdata inte visar.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_108/ efter session 108)
Godkänt: mosaiken (Norrtälje har nu flygbild över hela kartan utom en remsa), förnyelsen före rasterio.open (401-vägen prövad med en ogiltig token: båda bilderna kom), rättningarna i STATUS.md. Bilderna för Täby, Vallentuna och Österåker är granskade och rätt.
Kvar: situationsplanen för MARUM 8:32 har en mörkgrå remsa längs nederkanten till höger (täckning 0,98).
Rapporten påstod att det hörnet saknas i alla Lantmäteriets rutor. Det visar utdata inte. Mina beräkningar på siffrorna i z2_fore.txt pekar på en annan förklaring, som inte är fastställd:
- Rutan som borde täcka hörnet heter rimligen o66375_7250_25_mr25.tif (N 6637500–6640000, E 725000–727500). Den finns inte bland de 50 träffarna i sökningen.
- Sökningen görs med 'kartram wgs84=(19.01292, 59.83629, 19.01858, 59.83807)'. Den lägsta latituden 59.83629 stämmer med kartans sydvästra hörn (E 724845, N 6639991).
- Kartans sydöstra hörn (E 725150, N 6639991) ligger lägre, ungefär 59.8361, eftersom SWEREF 99 TM:s nät lutar mot latitudlinjerna så långt öster om 15 grader. Räknas sökrutan bara från två hörn missas det.
- Punkten E 725000, N 6640000 ligger på latitud 59.83628 (gemensamt hörn för o66400_7225 och o66400_7250 i träffarna). Rutan o66375_7250 når därför högst till ungefär 59.83628, alltså under sökrutans 59.83629, och kommer inte med.

## A1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara a9adff7, annars STOPP), pytest-slutrad.

## A2 — orsaken (endast läsning)
Visa koden som räknar 'kartram wgs84' för sökningen. För MARUM 8:32: räkna om kartans fyra hörn till WGS84 och skriv dem. Gör sökningen i stac-bild med en ruta som omfattar alla fyra hörnen, och skriv om o66375_7250_25_mr25.tif finns bland träffarna, med sin bbox. Skriv orsaken bara om utdata visar den.

## A3 — rättning
- Sökrutan i WGS84 räknas från kartans alla fyra hörn och får en marginal på 0,0005 grader åt alla håll.
- Delar av kartan som ändå saknar bild ritas vita, inte mörka.
- Test med riktiga koordinater (MARUM 8:32:s kartram): sökrutan innehåller alla fyra hörnen omräknade.
Kör diagnosen från session 108 Z2 c igen för LAHÄLL 12:9, MARUM 8:32, HACKSTA 1:14 och MARGRETELUND 13:4 till output/e2e_109/z2_efter.txt: antal rutor, täckning, bildens form och tiden. Förväntat: täckning 1,00 för alla fyra. Blir det inte så: skriv vad utdata visar.
Kör scripts/e2e_prod.py lokalt (http://localhost:8000, utan --skicka) för 0188 till output/e2e_109/lokalt_0188/. Visa situationsplanens rad i zip.txt. paket.zip ska ligga kvar: bilden granskas i chatten efteråt.

## A4 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## A5 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 109 överst. Ta bort påståendet att hörnet saknas i alla rutor hos Lantmäteriet, där det står (STATUS.md, docs/ref/lantmateriet.md och avsnittet om session 108), och skriv i stället vad A2 och A3 visade. Raden om att produktion kör 128ac36 står kvar. Visa head -24 STATUS.md.

## A6 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
