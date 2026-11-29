# Session 93d — Sista sidan: rester efter 93b, och kontroll av mejlets innehåll

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna U1–U7, exakt de och inga andra. Skiss: output/mockups/sista_sidan.png (läs den med Read före U4).

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- HTML: UTF-8. Python: ren ASCII, enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Använd designsystemet i static/css/main.css. Inget nytt CSS-ramverk, inga externa resurser.
- Inga riktiga mejl i den här sessionen. Ingen deploy, inga kommandon på VPS.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 93b (kontrollerat i output/e2e_93b/)
Bra: banner med märke, varningar, två kolumner, en rad per handling med PDF och PNG, zip-knapp, hopfälld sammanfattning, alternativblocken borta, rätt ordning på smal skärm, kvittot fungerar.
Kvar: punkterna U2–U4 nedan.

## U1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## U2 — mejlets innehåll
I output/e2e_93b/ är mejl.txt 234 bytes och innehåller endast montörens meddelande, och mejl.html är samma text i en pre-tagg. Det måste redas ut om det är hela mejlet som skickas.
- Bygg meddelandet för en riktig 0160-körning med den riktiga byggfunktionen, utan att skicka. Skriv text/plain-delen till output/e2e_93d/mejl_text.txt, text/html-delen till output/e2e_93d/mejl_html.html och bilagornas namn och storlek till output/e2e_93d/mejl_bilagor.txt. Visa antal bytes per fil.
- Mejlet ska innehålla, i både text- och HTML-delen och i denna ordning:
  1. montörens meddelande
  2. numrerade steg för kommunens e-tjänst, med länk till e-tjänsten
  3. bilagelistan: varje numrerad fil med fältet den laddas upp i, handlingspaket.pdf förklarad som samlad fil, kundguide.pdf förklarad som instruktion som inte laddas upp
  4. 'Bra att veta' med kommunens noter i kundanpassad form (inga fält-id:n, inga källadresser)
  5. kontaktuppgifter till montören
  6. sidfoten 'Skickat av StartKlart på uppdrag av {firma}' med länk till /integritet
- HTML-delen är riktig HTML med stycken och listor, inte en pre-tagg. Inline-CSS, samma färger som kundguiden, inga externa resurser, ingen spårning.
- Saknas något av detta: rätta. Allt är datadrivet ur samma källa som kundguiden.
- Tester för 0160, 0188, 0115, 0162, 0117: båda delarna innehåller e-tjänstens adress, varje numrerat filnamn och länken till /integritet. HTML-delen innehåller ingen pre-tagg. Meddelandet står först.

## U3 — standardmeddelandet
Dagens förifyllda text är inte den beställda. Den ska vara exakt:

Hej {förnamn},

Här kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommun} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.

Hör av dig om du undrar över något.
{montör}, {firma}

- Innan kundens namn är ifyllt står det 'Hej,' och inte 'Hej dig,'.
- Ordet 'eldstädsanmälan' får inte förekomma någonstans. Test.

## U4 — utseende på bred skärm
a) Resultatsteget får en bredare behållare: max-width 1120 px. Övriga steg är oförändrade. Vänsterkolumnen cirka 60 procent, högerkolumnen cirka 40 procent.
b) Fälten Kundens namn och Kundens e-post och textrutan använder samma fältstil som wizardens övriga fält: minst 44 px höga, text 15–16 px, rundade hörn. I dag har de webbläsarens standardutseende.
c) Textrutan har sidans typsnitt, inte fast bredd, visar minst 9 rader och går att dra större.
d) Rubriken 'Skicka till kunden' är en tydlig rubrik (20–22 px, fet) med en rad förklaring under: 'Kunden får handlingarna och en steg-för-steg-guide för {kommun} kommuns e-tjänst.' Kortet har blå ram, 2 px, runt hela kortet.
e) Raden med Avsändare, Kopia till dig och Bilagor visas som tre kolumner med liten grå etikett och fet värdetext, och syns redan innan förhandsvisningen. Bilagor anges med antal och MB.
f) Bockarna i listan över handlingar är gröna runda med vit bock.
g) Bekräftelsepanelen visas i vänsterkolumnen direkt under Skicka-kortet och rullas in i bild när den öppnas. Meddelandet visas i sidans typsnitt.
h) Uppdatera berörda tester.

## U5 — webbläsarkörning utan utskick
- Playwright-skript i Python som i 93b, lokal server med MEJL_AKTIV=1, hela wizarden för LAHÄLL 12:9 med Contura i8, kund 'Anna Andersson' info@startklart.ai, montörens e-post info@startklart.ai, firma 'Testfirma'.
- Öppna förhandsvisningen men tryck inte på Skicka. Inget mejl skickas.
- Spara i output/e2e_93d/: resultatsida.png (bredd 1600 px, hela sidan), resultatsida_tom.png (innan namn och e-post fyllts i), resultatsida_smal.png (bredd 390 px), bekraftelse.png.
- Redovisa ls -la output/e2e_93d/. Saknas någon fil: STOPP.

## U6 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## U7 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
