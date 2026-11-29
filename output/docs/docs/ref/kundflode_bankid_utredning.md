# Utredning — fastighetsägaren lämnar in själv med eget BankID (session 149)

Datum: 2026-10-15. Källa: huvudgren main (commit `a5efe93`). Produktion kör `806185e` (session 148) med `KUNDFLODE=1`.

Ingen kod är ändrad i denna session. Allt nedan är läsresultat ur koden och verifierade e2e-körningar.

## 1. Dagens kundflöde (KUNDFLODE=1)

### 1.1 Delar som är gemensamma för alla fem kommuner

**Webb (startklart.ai, KUNDFLODE=1 i produktion sedan session 141):**

| Steg | Vad kunden/firman gör | Fält som faktiskt sparas |
|------|-----------------------|--------------------------|
| 1 Fastighet (`#eldp1`, `static/index.html:378`) | Väljer kommun, trakt, block, enhet, inom detaljplan ja/nej | `kommun_kod`, `trakt`, `block`, `enhet`, `inom_plan` |
| 2 Uppgifter (`#eldp2`) | Åtgärd, byggnadstyp, antal våningar, eldstadstyp, märke/modell, vikt, rökrörsdiameter, konstruktion (ej 0162), förbränningsluft (ej 0162), fasadritning (skiss eller egen), **Entreprenör: Företagsnamn + Kontaktperson + Telefon (obligatoriska) + Org.nr/E-post/Foton (dolda i KUNDFLODE=1)** | `atgard`, `byggnadstyp_etjanst`, `antal_vaningar`, `marke`, `modell`, `vikt_kg`, `rokror_diameter_mm`, `barande_konstruktion`, `forbranningsluft`, `montor_firma`, `montor_namn`, `montor_telefon` (`startklart/routes/eldstad.py:321-325, 543-548`) |
| 3 Planritning (`#eldp3`) | Rum, våningsplan (när byggnaden har mer än en våning), ritar in eldstad på kartan | `rum`, `eldstad_vaning` |
| 4 Handlingar (resultatsidan) | Zip genereras. Mejlsektionen till kund är `hidden` (`static/js/eldstad.js:1232-1270`) och kolumnen får `single-col`. Zip-knapp `Ladda ner allt (zip) ↓` (`static/index.html:938`) |  |

**POST `/api/eldstad/skicka` tar emot formuläret.** Servern kräver `montor_firma`, `montor_namn`, `montor_telefon` oavsett `KUNDFLODE` (`startklart/routes/eldstad.py:543-548`). `OMBUDSMODELL='ingen'` (`startklart/config.py:33-35`) så ingen fullmakt genereras (`startklart/routes/eldstad.py:869, 1042`).

**Zip-filen (6 medlemmar, alla kommuner utom 0162 som har 5):**

1. `1_<första bilagans namn>.pdf`
2. `2_<nästa>.pdf`
3. `3_<nästa>.pdf`
4. `4_Prestandadeklaration_eldstad.pdf`
5. `5_Kontrollplan.pdf`
6. `kundguide.pdf`

Bilagornas ordning styrs av `bilagelagen` i respektive `startklart/data/byggr/<kod>.json`. Nedladdningslänken i mejlet är inte aktuell — mejlsteget är avstängt i `KUNDFLODE=1` (`startklart/routes/mejl.py:52-54, 89-90, 173-174`).

**Kundguiden (`startklart/generators/kundguide.py`):**

Guiden heter `kundguide.pdf` och ligger med i zip:en. Den innehåller i KUNDFLODE=1:

- Rubrik `Så lämnar du in din anmälan`, undertext `Anmälan om eldstad / rökkanal · <kommun> · <beteckning>`.
- Pillerraden: `Tar cirka 10–15 minuter`, `Du behöver BankID`, `<N> filer att ladda upp`.
- `Det här finns i zip-filen du laddade ner` + filer.
- `Frågor? Kontakta <firma>` + firmakontakt (namn + telefon ur steg 2) — texten sätts i `generate_kundguide` när `kundflode=True` (`startklart/generators/kundguide.py:260-262`).
- 1–9 numrerade steg per kommun (se nedan).
- `Bra att veta`-ruta: `Installationen får inte börja förrän kommunen har gett startbesked. Skicka startbeskedet vidare till <firma>.` (`startklart/generators/kundguide.py:176-183`). + 4-veckorsrad + slutbeskedsrad.
- Tidslinje (fem punkter): `Anmälan inlämnad · Startbesked · <firma> installerar · Sotaren besiktar · Slutbesked` (`startklart/generators/kundguide.py:235-240`).
- Fotnot: `Guiden är ett hjälpmedel från StartKlart. Kommunernas e-tjänster kan ändras — StartKlart garanterar inte att e-tjänsten ser ut exakt så här.`

Mejlleverans sker inte i KUNDFLODE=1. `/api/mejl/forhandsvisa` och `/api/mejl/skicka` returnerar 404 med `Mejlsteget ar ej aktivt i kundflodet`.

### 1.2 Per kommun — e-tjänst, inloggning, steg

Källor: `startklart/data/byggr/<kod>.json`, kundguiden ur `output/e2e_prod_148/<kod>/kundguide.pdf`. Sidor som inte går att nå utan BankID-inloggning är markerade `okänt (kräver BankID-inloggning)`.

**0160 Täby — Lahäll 12:9**
- E-tjänst: `service.taby.se/TAB-BYGG-PBL` (Sokigo ByggR). Status i `startklart/data/byggr/0160.json:_meta`: `verifierad — eldstad+rivning ombudsflöde session 54; privatpersonsflöde session 59`.
- Inloggning: `eid-connect.funktionstjanster.se`, BankID samma/annan enhet, Freja eID+ (`startklart/data/byggr/0160.json:login`). Utloggning via `idp2.taby.se/wa/_prelogout.html`.
- Guidens steg (`output/e2e_prod_148/0160/kundguide.pdf`): 1 Logga in → 2 Välj fastighet (visas automatiskt) → 3 Peka ut byggnad på kartan → 4 Välj åtgärd `Eldstad` → 5 Fyll i uppgifter (åtgärd, byggnadstyp, märke/modell, vikt, installatör, tilluftsintag, fasadpåverkan) → 6 Ladda upp handlingar (Situationsplan, Planritning, Fasadritning, Övriga filtyper) → 7 Sökanderoll `Privatperson` → 8 Granska och skicka in.
- Kartlagda `steg`-nycklar: `1_fastighet, 2_fastighetsinfo, 3_atgardval, sokanderoll, sokande_privatperson, eldstad` (`startklart/data/byggr/0160.json`).
- `sokande_privatperson.falt` är kartlagd (session 59).

**0188 Norrtälje — Marum 8:32**
- E-tjänst: `service.norrtalje.se/PBL` (Sokigo ByggR). Status i `0188.json:_meta`: `None`. `_meta.login_url` saknas; `_meta.steg = []` (ej kartlagt).
- Inloggning: inte dokumenterad i `0188.json` — okänt (kräver BankID-inloggning), men samma Sokigo-plattform som 0160 gör BankID via `eid-connect.funktionstjanster.se` sannolikt.
- Guidens steg (`output/e2e_prod_148/0188/kundguide.pdf`): 1 Logga in → 2 Typ av ansökan `Lov- eller anmälningspliktig åtgärd` → 3 Sök fastighet (fastighetsbeteckning MARUM 8:32 → kryssa adress) → 4 Vad ska du göra? `Eldstad` → 5 Fyll i uppgifter (samma spalt som 0160, utan `Påverkas fasad?`) → 6 Ladda upp (Situationsplan 1:400/1:500/1:1000, Planritning 1:100, Fasadritning 1:100, Övriga bilagor) → 7 Sökanderoll privatperson + dina uppgifter → 8 Granska och skicka in.
- Sidor som saknas i kartläggningen: `0188.json:_meta.steg = []`. Alternativens namn på sidan `Typ av ansökan` och sidan `Information om fastigheten` är inte dokumenterade i repot — guiden skriver dem fritt. Okänt (kräver BankID-inloggning) om alternativen stämmer bokstav för bokstav i e-tjänsten.

**0115 Vallentuna — Hacksta 1:14**
- E-tjänst: `byggabo.vallentuna.se/VA-PBL`. Status: `verifierad — eldstad privatperson + ombudsflöde` (`0115.json:_meta`).
- Inloggning: `login_url` = `https://byggabo.vallentuna.se/VA-PBL`; `login`-nyckeln i `0115.json` sätts inte, men privatpersons-flödet är kartlagt (`6_sokanderoll` + `7_sokande_ombud`).
- Guidens steg: 1 Logga in → 2 Sök fastighet (beteckning/adress → `Information om fastigheten` fyll i allt med \*) → 3 Välj åtgärd `Eldstad` → 4 Fyll i uppgifter → 5 Ladda upp (Fasad/planritning, Övrigt, Förslag till kontrollplan) → 6 Sökanderoll Privatperson + dina uppgifter → 7 Granska och skicka in.
- Sidor som saknas i kartläggningen: sidan `Information om fastigheten` — guiden säger bara `fyll i det som är markerat med *` eftersom fält-id:n inte är dokumenterade (`CLAUDE.md Kända rester`: `vad sidan Information om fastigheten kräver (0115, 0117) är inte kartlagda. Det kräver inloggning med BankID`). Okänt (kräver BankID-inloggning) vilka fält som är obligatoriska där.

**0117 Österåker — Margretelund 13:4**
- E-tjänst: `minut.osteraker.se/OST-BYGG-PBL`. Status: `verifierad — eldstad privatperson, fastighetssökning autocomplete` (`0117.json:_meta`).
- Inloggning: `login_url` = `https://minut.osteraker.se/OST-BYGG-PBL`. BankID via Sokigo. `7_sokande.obs` säger `copyDinaUppgifter (ombud) hoppades för privatperson-flödet — ej kartlagd`.
- Guidens steg: 1 Logga in → 2 Typ ansökan/anmälan `Åtgärd som kräver lov eller anmälan` (fritt formulerat) → 3 Sök fastighet + `Information om fastigheten` (fyll i det som är markerat med \*) → 4 Välj åtgärd `Eldstad` → 5 Fyll i uppgifter (byggnadstyp, märke/modell, vikt, installatör, tilluftsintag, fasadpåverkan) → 6 Ladda upp (Planritning, Fasadritning, Prestandadeklaration, Övriga filtyper) → 7 Sökanderoll Privatperson + dina uppgifter → 8 Granska och skicka in.
- Sidor som saknas i kartläggningen: `7_sokande.falt` ej kartlagd; alternativens exakta namn på `Typ ansökan/anmälan` och `Information om fastigheten` saknas (CLAUDE.md Kända rester). Okänt (kräver BankID-inloggning).

**0162 Danderyd — Menja 6**
- E-tjänst: `bygg.danderyd.se/DAN_PBL`. Status: `verifierad — eldstad ombudsflöde` (`0162.json:_meta`).
- Inloggning: `login_url` = `https://bygg.danderyd.se/DAN_PBL`. Privatpersons-flödet är inte explicit kartlagt (`6_sokande_ombud` finns, inte `6_sokande_privatperson`).
- Guidens steg: 1 Logga in → 2 Typ av ansökan/anmälan (fritt formulerat) → 3 Sök fastighet (fastighetsbeteckning eller adress, inget autocomplete) → 4 Välj åtgärd `Eldstad, installation eller ändring` → 5 Fyll i uppgifter → 6 Ladda upp (Planritning, Fasadritning, Kontrollplan, Broschyr) → 7 Observera `Situationsplan finns i zip-filen men behöver inte laddas upp. Danderyds e-tjänst har inget fält för den.` → 8 Sökanderoll Privatperson + dina uppgifter → 9 Granska och skicka in. (Guiden går över två sidor.)
- Sidor som saknas i kartläggningen: alternativens exakta namn på `Typ av ansökan/anmälan`. Sökanderoll privatperson för Danderyd är inte verifierad — guiden utgår från Vallentunas/Täbys mönster. Okänt (kräver BankID-inloggning).

## 2. Montörens kvarvarande roll i KUNDFLODE=1

Allt nedan förutsätter fortfarande att en montör (eller någon annan med firmauppgifter) matar in webbformuläret åt kunden. Det är inte fastighetsägaren som själv öppnar startklart.ai och klickar sig igenom — åtminstone inte utan att veta montörens företagsnamn, kontaktperson och telefon.

- **Steg 2: Entreprenör-kortet** (`static/index.html:758-788`, `static/js/eldstad.js:1189-1219`). Fälten `#eld-montor-firma`, `#eld-montor-namn`, `#eld-montor-telefon` är kvar och markerade med `required` i HTML. I KUNDFLODE=1 döljs bara `#eld-montor-orgnr-wrap`, `#eld-montor-epost-wrap` och `#eld-ovrigt-wrap` (`static/js/eldstad.js:1206-1208`). Firma/namn/telefon visas och behövs för att gå vidare.
- **Serverns validering i `/api/eldstad/skicka`** (`startklart/routes/eldstad.py:543-548`): `montor_firma`, `montor_namn`, `montor_telefon` är obligatoriska. Oavsett `KUNDFLODE`. Logik, inte text.
- **Kundguidens kontaktruta** (`startklart/generators/kundguide.py:258-262`): `Frågor? Kontakta <firma>` + kontaktperson + telefon ur steg 2. Visar bara firmans namn — kundens eget namn finns inte med. Text.
- **Kundguidens `Bra att veta`** (`startklart/generators/kundguide.py:176-180`): `Skicka startbeskedet vidare till <firma>.`. Förutsätter att kunden mejlar vidare startbeskedet till montören innan arbetet får börja. Text.
- **Kundguidens tidslinje** (`startklart/generators/kundguide.py:235-238`): `<firma> installerar` som punkt 3 av 5. Text.
- **Kundguidens tabell `Fyll i uppgifter` → `Vem/vilket företag som installerar`** (`startklart/routes/eldstad.py:915-919`, raden byggs av `montor_firma` + `montor_namn` i parentes). Instruerar kunden att skriva in firman som fylldes i steg 2 i kommunens e-tjänst. Logik + text.
- **Fasadritning: skiss vs uppladdning** (`static/index.html:690-733`). I KUNDFLODE=1 visas skiss-fliken (StartKlart ritar), uppladdningsalternativet är dolt — så fasadritningen antas vara klar utan montörens hjälp. Logik.
- **Egenkontroll / kontrollplanen** (`startklart/generators/kontrollplan_eldstad.py`): Kontrollplanen genereras automatiskt i zip:en. Den fylls i av montören/installatören efter montering — det är `kontrollansvarig = ingen` + utförare = installatören. Kundguiden säger inget om att kunden ska göra något själv i kontrollplanen före inlämning. Text + logik.
- **Sotarbesiktning / slutbesked** (kundguidens `Bra att veta`-ruta): Kunden ska beställa sotarbesiktning själv efter installation. Inte en montörsroll — men guiden säger `<firma> installerar` före sotaren besiktar, vilket pekar ut montören som obligatorisk aktör även när fastighetsägaren annars gör allt själv.
- **Mejl-mottagare** (`startklart/routes/mejl.py:52-54, 173-174`): Mejlsteget är avstängt i KUNDFLODE=1. Här finns ingen kvarvarande montörsroll — detta är fixat.
- **Fullmakt**: `OMBUDSMODELL='ingen'` → `startklart/routes/eldstad.py:869, 1042` hoppar fullmaktsgenereringen. Ingen fullmakt skapas. Fixat.

**Avstämning STATUS vs beslutslogg:** STATUS `## Nästa 1` säger `Session 120 deployas inte; flödet byggs om så att fastighetsägaren själv lämnar in med eget BankID.` Arkivet (`docs/status_arkiv.md:46`) och nuvarande `CLAUDE.md:210` säger att session 120–147 kör i produktion med `KUNDFLODE=1` sedan session 141 (deploy 2026-10-14). Rätt bild: ombygget till `KUNDFLODE=1` har deployats, men ombygget är inte klart — texter och fält som ovan säger `montören` finns kvar. `## Nästa 1` behöver skrivas om.

## 3. Glapp mot målet — vad kunden måste göra efter nedladdningen som guiden inte täcker

Mål: fastighetsägaren gör allt själv och lämnar in med eget BankID, utan att montören behöver vara med. Mått: startbesked utan komplettering.

**Gemensamt för alla fem kommuner:**

- **Firmauppgifter i steg 2 i startklart.ai.** `Entreprenör`-kortet kräver firma + kontaktperson + telefon. En kund som inte vet montörens kontaktperson eller telefonnummer kommer inte fram till resultatsidan. Risk för komplettering: hög (0 av 5 kundguider genereras utan firma).
- **Guidens text antar en montör.** `Frågor? Kontakta <firma>`, `<firma> installerar` och `Skicka startbeskedet vidare till <firma>` saknar helt mening om det är kunden som gör allt själv. Risk: låg för komplettering (texterna läses av kunden, inte av kommunen), hög för förvirring och felaktig användning.
- **Fasadritning**: StartKlarts skiss används som default. Fastighetsägare som har en egen fasadritning kan ladda upp sin — men i KUNDFLODE=1 är den fliken dold (`static/index.html:733`). Okänt om varje kommun godkänner skissen i verkliga ärenden.
- **Egenkontroll och kontrollplan**: Kontrollplanen är ett `Förslag till kontrollplan` som kommunen godkänner i startbeskedet. Kunden fyller i egenkontrollen efter installation. Guiden täcker inte `Vad gör jag med kontrollplanen efter startbesked?`. Risk för komplettering: medel.
- **Startbesked och slutbesked**: Guiden säger `Du får en bekräftelse via e-post från kommunen` efter inlämning, men guidar inte kunden efter startbesked (hur beställer kunden sotarbesiktning? vart skickas sotarintyget?). Risk för komplettering: medel.

**Per kommun:**

**0160 Täby.** Guiden täcker alla kända steg. Sökanderollen `Privatperson` är verifierad (session 59). Sidan `Fyll i uppgifter` innehåller `Påverkas fasad av installationen eller ändringen? Nej` + `Om det finns några tilluftsintag på grannhus...`. Okänt (kräver BankID-inloggning): om `Vem eller vilket företag som utför installationen` är obligatoriskt för privatperson (lika många fält i Täbys privatpersonflöde som i ombudsflödet är inte bekräftat). Risk för komplettering: låg.

**0188 Norrtälje.** `startklart/data/byggr/0188.json:_meta.steg = []`. Guidens alternativtexter (`Lov- eller anmälningspliktig åtgärd`, `Eldstad`, `Privatperson`) är gissningar byggda på Sokigo-mönstret. Okänt (kräver BankID-inloggning). Risk för komplettering: medel-hög tills alternativens exakta namn verifierats.

**0115 Vallentuna.** Sidan `Information om fastigheten` är inte kartlagd — guiden säger bara `fyll i det som är markerat med *`. Om fälten innehåller något som bara en montör vet (byggår, byggnadsarea, planbestämmelse) riskerar kunden att behöva komplettera. Okänt (kräver BankID-inloggning). Risk för komplettering: medel.

**0117 Österåker.** Dubbelt okänt: sidan `Typ ansökan/anmälan` (alternativtexter) och `Information om fastigheten` (obligatoriska fält) saknas i kartläggningen. `7_sokande.obs` säger `copyDinaUppgifter (ombud) hoppades för privatperson-flödet — ej kartlagd`. Risk för komplettering: medel-hög.

**0162 Danderyd.** Sökanderoll privatperson är inte verifierad separat (`6_sokande_ombud` är det kartlagda). Sidan `Typ av ansökan/anmälan` alternativtexter saknas. Guiden lägger till en extra `Observera`-ruta om att situationsplanen inte ska laddas upp — den är korrekt enligt dagens `bilagelagen`. Risk för komplettering: medel.

## 4. Förslag

Numrering = prioritet. S/M/L = ungefärlig storlek. `Kräver Max` = ändrar flödet, texten kunden ser, vad som lämnas in eller personuppgifter; `Claude` = inom gränsen (ingen deploy utan Max OK). `Kön` = kan köras i kön utan BankID-inloggning.

1. **Gör Entreprenör-kortet valfritt i KUNDFLODE=1.** Firma/namn/telefon ska inte vara `required` i HTML + inte obligatoriskt i serverns validering (`startklart/routes/eldstad.py:543-548`) när `KUNDFLODE=1`. Varför: utan den här ändringen är det omöjligt för en kund att slutföra steg 2 själv. S. Kräver Max (ändrar vad som lämnas in till e-tjänsten — fältet `Vem/vilket företag som installerar` i kundguiden). Kön ja.
2. **Byt ut texterna i kundguiden när `firma` saknas.** `Frågor? Kontakta <firma>` → `Frågor? Kontakta kommunens bygglovsexpedition`; `<firma> installerar` → `Installation`; `Skicka startbeskedet vidare till <firma>` → `Vänta med installation tills du har fått startbesked från kommunen.`. Alla tre finns i `startklart/generators/kundguide.py:161-180, 235-240, 258-262`. S. Kräver Max (texter kunden ser). Kön ja.
3. **Kartlägg `Typ ansökan/anmälan` och `Information om fastigheten` i 0115, 0117, 0162, 0188.** Det kräver BankID-inloggning + Playwright MCP med levande session — gör den en gång och spara exakt alternativtext + fält-id. Minskar risken för komplettering i tre av fem kommuner. M. Kräver Max (BankID-session, personuppgifter). Kön nej.
4. **Lägg till en `Guiden efter startbesked`-sida i `kundguide.pdf`.** Fyra rader: `När startbeskedet kommer, meddela kommunens sotare och boka besiktning`, `Spara kvittot på anmälan`, `Lämna in sotarintyget för slutbesked`, `Elda inte förrän slutbesked är klart`. Täcker en lucka alla fem kommuner har. S. Kräver Max (texter kunden ser). Kön ja.
5. **Verifiera `sokande_privatperson`-flödet för 0117 och 0162.** `0117.json:7_sokande.obs = ej kartlagd` + `0162.json:5_sokanderoll` saknar privatpersons-sidor. Utan verifiering vet vi inte om kundguidens `Välj Privatperson. Kontrollera e-post och telefon och klicka Nästa.` räcker eller om det finns fler obligatoriska fält. M. Kräver Max (BankID-session). Kön nej.
6. **Pilotbox-text på resultatsidan.** `#pilot-info` på view-cats byts från `Under piloten skickar du själv in anmälan till kommunen...` till en version som lyfter fram vad som är klart i zip:en och vad kunden ska göra härnäst. Fastighetsägare som laddar ner zip:en behöver se nästa steg prominent på sidan — inte bara i guidens PDF. S. Kräver Max (text kunden ser). Kön ja.
7. **Byt namn i steg 2 från `Entreprenör` till `Installatör (om du har valt en)`.** Och gör det tydligt att detta är valfritt när KUNDFLODE=1. Ligger ihop med förslag 1 men är enbart texträttning. XS. Kräver Max (texter kunden ser). Kön ja.
8. **Lägg till test att KUNDFLODE=1 inte kräver `montor_firma` i `/api/eldstad/skicka`.** `tests/test_eldstad_kundflode.py` — bygger på förslag 1. S. Claude. Kön ja.
9. **Lägg in riktig flödestext för 0162:s `Observera`-ruta i webb-UI:n.** Danderyd skickar inte situationsplan — det står i kundguiden men kunden ser det först efter nedladdningen. Lägg till en informationsruta i steg 1 när `0162` väljs. XS. Kräver Max (texter kunden ser). Kön ja.
10. **Logga `montor_firma == ''` i serverloggen för KUNDFLODE=1-körningar.** För att följa upp hur ofta kunder faktiskt lämnar firman tom när förslag 1 är deployat. S. Claude. Kön ja.
11. **Byt `Du behöver BankID` i kundguidens pillerrad till `Du behöver eget BankID — fastighetsägarens eget`.** Tydliggör för kunden att det är hens eget BankID som gäller, inte montörens. XS. Kräver Max (texter kunden ser). Kön ja.
12. **Ett tydligt stöd för `Jag har inte BankID`-fallet.** Om fastighetsägaren inte har eget BankID kan ingen i hushållet lämna in anmälan själv — då behövs ombudsflödet. Lägg en informationsruta i steg 1 som berättar vart kunden då ska vända sig (tills piloten blir ombud). S. Kräver Max (text + policy). Kön ja.

## 5. Övrig observation

- `STATUS.md ## Nästa 1` är inaktuell: säger att session 120 inte är deployad, men commit `806185e` i produktion sedan session 148 innehåller session 120–147. Bör skrivas om till t.ex. `Fastighetsägaren lämnar in själv med eget BankID — flödet är deployat (KUNDFLODE=1), texter och fält som förutsätter montören fasas ut; se docs/ref/kundflode_bankid_utredning.md`.
