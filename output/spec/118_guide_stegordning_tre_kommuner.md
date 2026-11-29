# Session 118 — Guidens första steg i e-tjänstens ordning för Vallentuna, Österåker och Danderyd, och rätt hjälptext vid meddelandet. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna K1–K8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/eldstad_mejl.md och docs/ref/kommuner_byggr.md före K2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filen har å, ä, ö direkt.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte. Filerna i startklart/data/byggr/ ändras inte.
- Installera ingenting (ingen brew, ingen pip). Sidantal och text ur en PDF tas med pypdf.
- Ett alternativs namn, ett fälts namn eller ett id lånas aldrig från en annan kommun. Det som inte står i kommunens egen data skrivs inte ut som om det vore känt.
- Mejlets och guidens fält, filer och länk kommer även efter ändringen ur samma funktioner.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Inget skript körs med --apply. Rör inte Neon-vakten i tests/conftest.py.
- Tester bygger inte på påhittade dictar: de läser de riktiga json-filerna och går genom de riktiga funktionerna. Ett befintligt test får ändras bara när det prövar en text som den här filen uttryckligen ändrar. Lista varje sådant test med gammal och ny förväntan.
- Skriv orsaken bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades. En punkt som bara delvis är gjord är AVVIKELSE, inte OK.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning efter session 117)
Godkänt, kontrollerat i output/e2e_117/ för alla fem kommuner: en sida per guide, sökanderollen efter bilagorna, 'Enklast på en dator', Bra att veta-rutan, tidslinjen, mejlet utan stegen, pilotrutan, underrubriken och villkorstexten en gång.
Brister:
1. J2a krävde att guidens steg står i samma ordning som e-tjänstens sidor. Bara sökanderollen flyttades, och punkten fick ändå OK. I guiderna för 0115, 0117 och 0162 står 'Välj åtgärd' före 'Sök fastighet', fast data/byggr visar fastighetssidan före choosetypeofaction i alla tre. I 0117 och 0162 saknar guiden sidan frivilligtLov, som kommer först efter inloggningen. I 0115 och 0117 nämns inte sidan propertyinfo. Felet fanns före session 117 (guiderna i output/e2e_prod_103, e2e_prod_110 och e2e_prod_111).
2. Vallentuna: guiden skriver 'Eldstad, installation eller väsentlig ändring', men 0115.json har eldstad_text 'Eldstad'. Varifrån guidens namn kommer är inte visat.
3. Hjälptexten under 'Meddelande till kunden' säger fortfarande att stegen för e-tjänsten läggs till automatiskt. Det gör de inte sedan session 117.

## K1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 896ccfb, annars STOPP), pytest-slutrad med lokal server igång.

## K2 — stegordningen i 0115, 0117 och 0162
a) Visa för var och en av de tre: nycklarna under 'steg' i data/byggr/{kod}.json i ordning, med page_id och rubrik, och guidens stegrubriker i dag, hämtade ur de riktiga funktionerna.
b) Guidens navigeringssteg ska stå i datans ordning: först sidan frivilligtLov där datan har den (0117, 0162), sedan fastigheten, sedan åtgärden.
   - Steget för frivilligtLov får sidans rubrik ur kommunens data som rubrik, och texten: 'Välj det alternativ som gäller åtgärd som kräver lov eller anmälan. Klicka Nästa.' Alternativens namn står inte i datan för 0117 och 0162 och skrivs därför inte ut.
   - Fastighetssteget behåller sin rubrik och text. Där datan har sidan propertyinfo (0115, 0117) läggs den här meningen till sist i steget: 'På nästa sida, Information om fastigheten, fyller du i det som är markerat med * och klickar Nästa.'
   - Åtgärdssteget behåller sin text och står efter fastighetssteget.
c) 0160 och 0188 ändras inte. Visa deras stegrubriker före och efter: de ska vara lika.
d) Test som läser de riktiga json-filerna och går genom de riktiga funktionerna, för alla fem kommuner: guidens steg kommer i samma inbördes ordning som datans sidor (frivilligtLov, fastighet, åtgärd, uppgifter, bilagor, sökanderoll), och varje sida frivilligtLov i datan har ett eget steg i guiden. 0188 har en annan uppbyggnad i json (intro_steg): testet läser den som den är.

## K3 — åtgärdens namn i Vallentuna
Visa med grep och git log -S var texten 'Eldstad, installation eller väsentlig ändring' kommer ifrån och vilken källa som angavs när den skrevs. Åtgärdens namn i guiden ska hämtas ur eldstad_text i data/byggr/{kod}.json för de kommuner som har fältet, så att namnet har en enda källa. Har 0115.json 'Eldstad' och visar ingen nyare kartläggning något annat: guiden skriver 'Välj Eldstad i listan. Klicka Nästa.' Visar källan en nyare kartläggning med ett annat namn: ändra inte, redovisa. Visa namnet i guiden för alla fem kommuner efter ändringen.

## K4 — hjälptexten
Texten under 'Meddelande till kunden' byts till: 'Du kan ändra texten. Länken till e-tjänsten och listan över handlingar läggs till automatiskt.' Visa grep före och efter.

## K5 — körning lokalt
Kör scripts/e2e_prod.py mot http://localhost:8000 (MEJL_AKTIV=1, utan --skicka) för 0115 HACKSTA 1:14, 0117 MARGRETELUND 13:4, 0162 MENJA 6 och 0160 LAHÄLL 12:9 till output/e2e_118/lokalt_<kod>/. Visa för var och en av de fyra: antal sidor i kundguide.pdf (ska vara 1) och hela guidens text, båda med pypdf. Visa ls -l output/e2e_118/lokalt_0117/.

## K6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla, högst 1 skipped, och tiden ska synas), grep efter Neon-vaktens felsträng i loggen för körningen (ska vara 0), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## K7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 118 överst. Under Nästa står 'Deploy av session 117 och 118' först. Under Kända rester: 'Alternativens namn på sidan Typ av ansökan/anmälan (0117, 0162) och vad sidan Information om fastigheten kräver (0115, 0117) är inte kartlagda. Det kräver inloggning med BankID.' docs/ref/eldstad_mejl.md: stegens ordning och varifrån åtgärdens namn hämtas. Visa head -20 STATUS.md.

## K8 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/gallra_lokalt.py --radera, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
