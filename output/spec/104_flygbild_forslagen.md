# Session 104 — Flygbilden i produktion, bindestreck i parsern, granskningssidan, hooken, ett skript för skarpa körningar. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna U1–U10, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före U2 och docs/ref/produktregister_dop.md före U3. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML- och JavaScript-filer under static/: UTF-8 med riktiga å, ä, ö i text som visas.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Mot servern och produktion görs bara det som står ordagrant under U2.
- Testadress är exakt info@startklart.ai.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_prod_103/ efter session 103)
Godkänt: produktion kör 45ac5cf, de 122 raderna i registret är skrivna exakt som granskat, kontroll 18 ger 0 FEL och 0 VARNING, knappen 'Skickat' fungerar i produktion, servern anropar inte Overpass.
Fem saker:
1. Den skarpa körningen för Vallentuna gav varningen 'Flygbilden kunde inte hämtas. Situationsplanen visas utan flygbild.' 2_Situationsplan.pdf i mejlet är 19 940 bytes. Samma fastighet gav lokalt 1 260 555 bytes i session 100. I session 99 fungerade flygbilden i produktion för Norrtälje. Orsaken är okänd.
2. 24 rader i registret saknar nu utgåvans nummer. För Jøtul F 105 står numret i dokumentet som 'Nr.  F105‐CPR‐150218', med två mellanslag och bindestrecket U+2010, som parsern inte läser.
3. Granskningssidan skriver 'Utgavans nummer' utan å.
4. Hooken har miljövariabeln STARTKLART_SKIP_STATUS_CHECK, som stänger av kontrollen av STATUS.md för vem som helst.
5. Varje skarp körning har fått ett nytt skript (e2e_prod_96, 99, 103). Det senaste skrev tomma filnamn i mejl_text.txt. Servern fick heller aldrig dokument-commiten i session 103 (git pull under T7 kördes inte).

## U1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 12ec6e2, annars STOPP), pytest-slutrad.

## U2 — flygbilden i produktion
Visa först med grep hur fetch_ortofoto hämtar bilden, var felet loggas och var varningen skapas.
a) Serverns logg, endast läsning. Kör exakt och spara i output/e2e_104/prod_logg_flygbild.txt:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 2026-10-07T14:10:00Z web 2>&1 | grep -i -B3 -A8 "ortofoto\\|flygbild\\|stac\\|rasterio\\|vsicurl"'
b) Upprepa i produktion utan utskick: generera för de fem testfastigheterna mot https://startklart.ai med samma anrop som scripts/e2e_97_curl.py gör (Contura i8 ur registret, invändig, inga filer, inget mejl). Behöver skriptet en bas-adress: lägg till den som miljövariabel. Spara per kommun i output/e2e_104/prod_{kod}/: observera.txt och zip.txt. Kör sedan kommandot i a) en gång till, med --since satt till tiden då körningarna började, och spara i output/e2e_104/prod_logg_flygbild_2.txt.
c) Samma fem lokalt till output/e2e_104/lokal_{kod}/.
Redovisa: för vilka kommuner flygbilden saknas i produktion och lokalt, situationsplanens storlek i varje körning, och felet ordagrant ur loggen. Skriv orsaken bara om loggraderna visar den. Annars: 'orsaken är inte fastställd' och vad som behövs för att fastställa den.
Åtgärd:
- Ligger felet i vår kod: rätta det, med ett test som faller utan rättningen.
- Oavsett orsak: hämtningen av flygbild försöker högst tre gånger med två sekunders paus. Varje misslyckat försök loggas med orsak. Varningen ges först efter tredje försöket. Test med ersatt hämtning: två fel och sedan en bild ger en bild och ingen varning; tre fel ger varningen.
- Ändra inget på servern.

## U3 — bindestreck och mellanslag i parsern
Regel: före läsning av utgåvans nummer byts tecknen U+2010 till U+2015 och U+2212 mot vanligt bindestreck, och flera mellanslag i rad blir ett. Övriga regler från session 102 gäller oförändrat.
- Skriv output/e2e_104/dop_textrader_rensade.txt med scripts/dop_textrader.py för de nio dokumenten f45a835ebd44, a355ba1ac070, 8b74f462a421, 749b768090f1, 950bd43937bb, b0d4ddc3cb93, 65cdda425aeb, 8085b8008396 och 47b2511db9bd: de 25 första textraderna och alla rader med 'CPR', 'Nr', 'No', 'DoP' eller 'Declaration'. Visa för varje dokument raden där numret står, eller 'inget nummer i texten'.
- Test mot den verkliga PDF-filen 8b74f462a421: numret 'F105-CPR-150218'.
- Kör python3 scripts/backfill_dop_nummer.py utan flaggor till output/e2e_104/dop_nummer_forslag.csv. Visa alla rader med FORSLAG och exakt N. Kör python3 scripts/kontrollera_integritet.py och visa kontroll 18 (förväntat 0 FEL, 0 VARNING).
- Lägg inte till fler format i den här sessionen. Står numret i ett annat format i något dokument: redovisa raden.

## U4 — granskningssidan
'Utgavans nummer' ska vara 'Utgåvans nummer'. Visa med grep att ingen annan visad text i static/js/admin_dop.js och static/admin_dop.html saknar å, ä eller ö (till exempel 'Varumarke', 'Rokgastemperatur', 'Godkann'). Rätta dem som finns. Kör scripts/e2e_102_admin_kallrad.py med utmappen output/e2e_104/ och visa admin_kallrad_text.txt.

## U5 — hooken
Miljövariabeln STARTKLART_SKIP_STATUS_CHECK gäller bara när PYTEST_CURRENT_TEST också är satt. Test: variabeln ensam stänger inte av kontrollen.

## U6 — ett skript för skarpa körningar
Nytt scripts/e2e_prod.py som ersätter behovet av ett nytt skript per deploy. Argument: bas-adress, kommunkod, trakt, block, enhet, utmapp, och --skicka (utan den trycks aldrig Skicka).
- Skriptet väljer kommun och väntar på svaret från /api/actions/kommunkrav/{kod} innan det söker fastighet. Får sökningen inte 200 avbryter det.
- Det sparar: resultatsida.png, forhandsvisning.png, resultatsida_text.txt (märke, Observera, raden 'Prestandadeklaration eldstad', BILAGOR före och efter), mejl_text.txt med filnamnen (visa med grep vilken nyckel svaret från /api/mejl/forhandsvisa använder), mejl_bilagor.txt, zip.txt, paket.zip, kundguide.pdf, och efter utskick efter_utskick.png och svar.json.
- Med --skicka trycks Skicka exakt en gång. Finns svar.json redan i utmappen vägrar skriptet att köra.
- De äldre skripten e2e_prod_96.py, e2e_prod_99.py och e2e_prod_103.py tas inte bort.
Kör det lokalt (MEJL_AKTIV=1, utan --skicka) för 0115 HACKSTA 1:14 till output/e2e_104/skript_0115/. Visa cat mejl_text.txt, cat resultatsida_text.txt och ls -la. Test: skriptet vägrar köra när svar.json finns.

## U7 — test för STATUS.md
tests/test_docs_storlek.py får två kontroller till: STATUS.md har minst tre rubrikrader som innehåller 'Session', och sessionen i raden 'Senast uppdaterad' har en egen rubrikrad.

## U8 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. I STATUS.md dessutom: under 'Kända rester' en rad om flygbilden med det U2 visade (orsak eller 'inte fastställd'), och att servern står på 45ac5cf medan dokument-commiten 12ec6e2 aldrig hämtades dit. Lägg till en arbetsregel i CLAUDE.md under 'Sessionens slut': 'Skarpa körningar görs med scripts/e2e_prod.py, inte med nya skript.' Visa head -40 STATUS.md och wc -c för CLAUDE.md och STATUS.md.

## U9 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## U10 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
