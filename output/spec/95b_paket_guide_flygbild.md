# Session 95 — Handlingspaketet bort, kundguiden enligt skissen på en sida, flygbilden fyller kartan

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Z1–Z8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit. Filer som ska kopieras oförändrade kopieras med cp, inte med Write.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Bakgrund (Max har läst testmejlet från produktion 2026-10-06)
1. handlingspaket.pdf förvirrar: kunden laddar upp filerna var för sig och paketet laddas aldrig upp.
2. Kundguiden ser inte ut som skissen (output/mockups/kundguide.png): Helvetica, grå lådor, fyrkantiga siffror.
3. I situationsplanens PDF täcker flygbilden bara mitten av kartan. Grannhus ritas på vit bakgrund i kanterna.

## Z1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## Z2 — handlingspaketet tas bort ur eldstadsflödet
- Visa först med grep var handlingspaket.pdf skapas och används i eldstadsflödet: zip, mejlets bilagor, mejlets text, resultatsidans lista, räknaren 'N handlingar klara', guiden.
- Visa om data för någon av 0160, 0188, 0115, 0162, 0117 anger att handlingspaketet laddas upp i ett fält i e-tjänsten. Gör den det: STOPP på punkten och redovisa.
- Regel för eldstadsflödet: handlingspaket.pdf skapas inte, läggs inte i zip, bifogas inte, visas inte på resultatsidan och nämns inte i mejl eller guide.
- startklart/merge.py och övriga flöden (attefall, solceller, rivning) rörs inte.
- Regeln 'mejlets bilagor = zip-filens medlemmar' gäller oförändrad. Zip: kundguide.pdf och de numrerade filerna.
- Resultatsidan: raderna är de numrerade handlingarna och kundguiden. Räknaren räknar de numrerade handlingarna ('4 handlingar klara').
- Mejlets bilagelista slutar med raden för kundguide.pdf.
- Tester för de fem kommunerna: zip saknar handlingspaket.pdf, mejlets text och HTML saknar ordet 'handlingspaket', resultatsidans svar saknar raden.

## Z3 — kundguiden ritas med den färdiga layoutmodulen, på en sida
Färdiga filer finns i output/spec/95b_guide/:
- kundguide_layout.py (17536 bytes): ritar guiden med reportlab. Testad, ren ASCII.
- fonts/Inter-Regular.ttf, Inter-Medium.ttf, Inter-SemiBold.ttf, Inter-Bold.ttf och OFL.txt (licensen).
- ref_sida1.png och ref_taby.pdf: så ska Täby-guiden se ut, på en sida. Läs bilden med Read.
- exempel.py: visar exakt hur datat till rita_kundguide ser ut. Endast som förlaga, läggs inte i repot.

Så fungerar modulen: rita_kundguide(sokvag, d) returnerar {'sidor', 'skala', 'textskala'}. Den krymper avstånd och text stegvis tills allt ryms på en sida (lägst skala 0.82, då är texten 91 %). Räcker inte det delar den på två sidor i stället för att göra texten oläslig.

Gör så här:
- Kontrollera storleken: ls -la output/spec/95b_guide/kundguide_layout.py ska visa 17536 bytes. Annars STOPP.
- cp kundguide_layout.py till startklart/generators/kundguide_layout.py och fonts/ till startklart/generators/fonts/. Ändra inte modulen. Hittar du ett fel i den: redovisa det, rätta det inte tyst.
- Visa att typsnitten följer med i Docker-bilden (Dockerfile och .dockerignore).
- generate_kundguide behåller namn och signatur men bygger nu en dict och anropar rita_kundguide(sokvag, d). All gammal layoutkod (platypus-tabeller, stilar, QR-ritning) tas bort ur kundguide.py.
- Dictens nycklar: rubrik, undertext (lista: ärendetyp, kommun, fastighet), piller (lista med tre texter som i dag), filer (de numrerade zip-medlemmarna), montor (namn, firma, telefon, epost), etjanst_url (ur etjanst_lank), steg, noter (kommunens noter, kan vara tom), tidslinje (dagens fem punkter), fotnot (dagens text).
- Varje steg: rubrik, text (får innehålla <b>), och för inloggningssteget lank: True. Steget 'Fyll i uppgifter' får tabell med huvud och rader (fråga, svar). Steget 'Ladda upp handlingar' får tabell med rader (fält, [filnamn]) eller (fält, [saknas-texten], 'saknas'). Raderna kommer ur samma funktion som mejlet använder sedan 93g.
- Innehållet ändras inte: samma steg, samma texter, samma fält och filer som i dag.
- Befintliga tester ska gälla: länken i PDF är lika med etjanst_lank (PDF-filen har nu även tel: och mailto:, jämför http-länken), ingen ZapfDingbats, 'Täby kommun', verkliga filnamn, ingen fil i två fält.
- Nya tester för de fem kommunerna: PDF-filens typsnitt innehåller 'Inter', guiden är en sida, alla stegrubriker finns i texten, och de fyra typsnittsfilerna finns på plats.
- Blir någon kommuns guide två sidor: redovisa skalan och vad som tar plats. Ändra inte modulen och korta inte innehållet.

## Z4 — flygbilden fyller hela situationsplanen
- Visa hur kartans utsnitt bestäms i situationsplanens PDF (A4 liggande, skala 1:500) och för vilket utsnitt flygbilden hämtas. Redovisa båda utsnitten i meter för LAHÄLL 12:9.
- Regel: flygbilden hämtas för hela kartramens utsnitt, så att den fyller ramen i både PDF och PNG. Skalan 1:500 ändras inte. Upplösningen i meter per pixel behålls. Tillåter tjänsten inte en så stor bild sänks upplösningen så lite som krävs.
- Kan flygbilden ändå inte täcka ramen beskärs kartan till flygbildens utsnitt, så att inget ritas på vit bakgrund.
- Test med ersatt hämtfunktion: det begärda utsnittet täcker kartramens gränser.
- Redovisa storleken på 1_Situationsplan.pdf före och efter.

## Z5 — resultatsidans undertext
Raden 'Prestandadeklaration eldstad' visar 'Contura i8 · EN 16510 · 2025-10-15' (varumärke, modell, standard, utgåvans datum). I dag saknas datumet. Playwright-test som läser radens text i sidan.

## Z6 — riktiga körningar, utan utskick
- Webbläsarkörning som scripts/e2e_93g.py (LAHÄLL 12:9, Contura i8 vald i gränssnittet, kund 'Anna Andersson' info@startklart.ai, montör 'Test Montör', 070-000 00 00, info@startklart.ai, firma 'Testfirma'). Tryck inte på Skicka.
- Spara i output/e2e_95/: resultatsida.png, mejl_text.txt, mejl_html.html, mejl_bilagor.txt, zip.txt, kundguide.pdf, situationsplan.pdf (zip-medlemmen 1_Situationsplan.pdf) och situationsplan.png.
- Riktiga paket för 0188, 0115, 0162 och 0117 med curl-flödet (search, sedan generate) som i session 93a. Spara kundguide_{kod}.pdf och zip_{kod}.txt i output/e2e_95/.
- Kontroller, visa utdata: cat mejl_text.txt, cat zip.txt, antal sidor, skala och typsnitt per guide, sha256 för prestandadeklarationen i zip jämfört med output/e2e_93c/dop_i8.pdf, summan av bilagornas storlek.
- Redovisa ls -la output/e2e_95/. Saknas någon fil: STOPP.

## Z7 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inga tester får hoppas över för att servern saknas), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## Z8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
