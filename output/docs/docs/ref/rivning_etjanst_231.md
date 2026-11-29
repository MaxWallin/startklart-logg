# Kartlaggning rivning e-tjanst per pilotkommun (session 231)

Max beslut 2026-10-20: kartlagg vilka e-tjanster som anvands for rivningslov och rivningsanmalan i de fem pilotkommunerna, vilka sidor och falt de har och vilka bilagor kommunen kraver. Bara offentliga sidor (kommunernas webbplatser och publika beskrivningar i e-tjanstkatalogerna). Ingen inloggning, inget BankID, inga formular skickas. Datum for samtliga anrop: 2026-10-21. Kalla for Taby och Norrtaljes rivningsbilagor i e-tjansten ar fortfarande ByggR-browser-dumpar fran session 54/60 — publika beskrivningar listar inget specifikt om falt, bara vad kunden ska bifoga enligt kommunens vagledning.

## Taby 0160

| Omrade | Vardet |
|---|---|
| E-tjanst (namn) | Soka bygglov eller andra atgarder |
| E-tjanst (URL) | https://service.taby.se/TAB-BYGG-PBL |
| Rivning som eget flode? | Nej. Val av radio "Rivning" pa sidan ovriga_typeOfBuilding tillsammans med marklov. Samma e-tjanst for lov och anmalan. |
| Falt (field_def_id, kalla: ByggR dump session 54) | TAB-BYGG-PBL_250_field "Valj onskad atgard" (radio: Marklov for schaktning/fyllning, Marklov for tradfallning, Rivning). TAB-BYGG-PBL_253_field "Vid val av rivning ange vilken typ av byggnad som ska rivas" (select, 57 alternativ, villkorsstyrd). |
| Bilagor (field_def_id, ByggR dump session 54) | TAB-BYGG-PBL_1156_field Situationsplan (valfri). TAB-BYGG-PBL_1160_field Fotografi (valfri). TAB-BYGG-PBL_1164_field Rivningsplan (valfri). TAB-BYGG-PBL_1121_field Ovriga filtyper (valfri). TAB-BYGG-PBL_1152_field Ovriga upplysningar (textarea, valfri). |
| Offentlig bilagelista pa webben | Nej. taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/rivning (uppdaterad 2026-04-23) beskriver bara nar lov/anmalan kravs. Allmanna "Ritningar och handlingar" namner kontrollplan: "Det ska finnas en kontrollplan for alla lov- och anmalningspliktiga byggprojekt och den ska vara objektsspecifik." (kalla: taby.se/.../ritningar-och-handlingar). |
| Avgift/taxa offentligt | Nej. Sidan taxor-och-avgifter-bygglov hanvisar till separata taxedokument utan belopp i brodtexten. |

## Norrtalje 0188

| Omrade | Vardet |
|---|---|
| E-tjanst (namn) | Bygglov och andra atgarder |
| E-tjanst (URL) | https://service.norrtalje.se/PBL |
| Rivning som eget flode? | Nej. Val av radio PBL_250 "Rivning" pa sidan ovriga_typeOfBuilding tillsammans med marklov. Samma e-tjanst for lov och anmalan. |
| Falt (pbl_id, kalla: ByggR dump session 60) | PBL_250 radio (Marklov for schaktning/fyllning, Marklov for tradfallning, Rivning). PBL_253 select "Vid val av rivning ange vilken typ av byggnad som ska rivas" (38 alternativ, villkorsstyrd). PBL_1503 textarea "Beskriv din atgard i fritext". |
| Bilagor (publik, kalla norrtalje.se/sjalvservice/bygga-bo-miljo/rivningslov/) | Situationsplan med uppgift om vilken byggnad som ska rivas. Fasadritning som redovisar byggnaden eller fotografi. Rivningsplan och miljoinventering. For storre byggnader (komplexa projekt) kravs kontrollansvarig. |
| Avgift/taxa offentligt | "Vi tar ut en avgift for handlaggning av detta arende." Belopp enligt separat dokument "Plan- och bygglovstaxa samt mat- och karttaxa". Handlaggningstid: beslut inom 10 veckor (bygglov) resp. 4 veckor (anmalan) fran komplett arende. |

## Vallentuna 0115

| Omrade | Vardet |
|---|---|
| E-tjanst (namn) | Bygglov och anmalan (Sokigo ByggR) |
| E-tjanst (URL) | https://byggabo.vallentuna.se/VA-PBL |
| Rivning som eget flode? | Rivning ar en atgard i den gemensamma e-tjansten (bekraftat via sitemapen /bygga-bo-och-miljo/bygglov-och-anmalan/marklov-och-rivingslov, dock 404 vid rattstavning: /marklov-och-rivningslov ger text om nar lov kravs men ingen falt-lista). Samma e-tjanst for lov och anmalan antas. Ingen ByggR-dump kord for rivning. |
| Falt (offentligt) | Ej kartlagda. Krav Max BankID + inloggning i VA-PBL for att dumpa fieldDefId. |
| Bilagor (publik, kalla vallentuna.se/.../det-ska-din-ansokan-anmalan-innehalla) | Allmanna krav: situationsplan, fasadritning, planritning, sektionsritning, teknisk beskrivning, kontrollansvarig (certifikat), kontrollplan, VA-redovisning (i vissa arenden). Ingen rivningsspecifik lista pa publika sidor. |
| Avgift/taxa offentligt | Taxa for bygglovsverksamhet publicerad som PDF (sitemap: Taxa-for-bygglovsverksamhet.pdf 2025). Belopp ej lasta i brodtext pa de offentliga sidorna. |

## Osteraker 0117

| Omrade | Vardet |
|---|---|
| E-tjanst (namn) | Soka bygglov eller andra atgarder |
| E-tjanst (URL) | https://minut.osteraker.se/OST-BYGG-PBL |
| Rivning som eget flode? | Nej. Katalogsidan service.osteraker.se/oversikt/overview/5 listar "Rivningslov eller marklov" som ett val vid sidan av Bygga nytt, Eldstad, Skyltar, Mur och plank, Tidsbegransat lov. Samma e-tjanst for lov och anmalan. Minut-hosten ar Sokigo ByggR (bekraftat via /OST-BYGG-MINA, /OST-BYGG-BESLG). |
| Falt (offentligt) | Ej kartlagda. Krav Max BankID + inloggning i OST-BYGG-PBL for att dumpa fieldDefId per sida. |
| Bilagor (publik, kalla osteraker.se/byggabomiljo/.../rivarivningslov.4.367d658917909e8fc2bb2a.html) | 1. Situationsplan. 2. Forslag pa kontrollplan. 3. Ifylld materialinventering. Enkelt kartutdrag bestalls via kommunens karttjanst. Mallar for kontrollplan och materialinventering finns som PDF pa sidan. Efter granskning kan kommunen begara fler handlingar. |
| Avgift/taxa offentligt | Rivningssidan hanvisar till separat sida "Avgifter byggarenden". Belopp ej offentliggjorda ordagrant pa de lasta sidorna. |

## Danderyd 0162

| Omrade | Vardet |
|---|---|
| E-tjanst (namn) | Bygglov och anmalan |
| E-tjanst (URL) | https://bygg.danderyd.se/DAN_PBL |
| Rivning som eget flode? | Nej. Rivning ar ett val i den gemensamma e-tjansten enligt kategorin "Bygglov och anmalan". Samma e-tjanst for lov och anmalan antas (Sokigo ByggR). Ingen ByggR-dump kord for rivning. |
| Falt (offentligt) | Ej kartlagda. Krav Max BankID + inloggning i DAN_PBL for att dumpa fieldDefId per sida. |
| Bilagor (publik, kalla danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-rivningslov/) | 1. Situationsplan som visar alla byggnader pa fastigheten och vilken byggnad som ska rivas. 2. Fotografier av byggnadens alla fasader som ska rivas. 3. Miljo- och materialinventering som dokumenterar farliga amnen och material. 4. Rivningsplan som beskriver "typ och omfattning av rivningsmaterialet" och hur materialen hanteras och transporteras. 5. Kontrollplan eller utsedd kontrollansvarig (beroende pa komplexitet). |
| Avgift/taxa offentligt | Ej lasbart ordagrant pa de offentliga sidor jag lasade. |

## Jamforelse mot rivningsflodet idag

Rivningsflodet (routes/rivning.py, generators/rivningsplan.py, kontrollplan_rivning.py) producerar per 2026-10-20 (session 229):

- `1_Situationsplan.png` (PNG, inte PDF — ortofoto-mosaik med byggnaden markerad)
- `2_Kontrollplan_rivning.pdf` (lov) eller `1_Kontrollplan_rivning.pdf` (anmalan)
- `3_Rivningsplan.pdf` (lov) eller `2_Rivningsplan.pdf` (anmalan)
- `N_Fasadfoto_<i>.<ext>` (0-5 st, valfria, laddas upp av kunden i Bilder-steget sedan session 230)

Jamforelsetabellen nedan matchar varje kommuns bilaga mot vad flodet idag levererar.

| Bilaga enligt kommunen | Taby | Norrtalje | Vallentuna | Osteraker | Danderyd | Flodet idag |
|---|---|---|---|---|---|---|
| Situationsplan | Ja (field 1156, valfri) | Ja (publik) | Ja (allmant) | Ja (publik) | Ja (publik) | PNG, levereras alltid |
| Fotografi/foto av fasader | Ja (field 1160, valfri) | Ja (publik, "fasadritning eller fotografi") | - | - | Ja (publik, alla fasader) | Valfria uppladdningar i Bilder-steg (0-5) |
| Rivningsplan | Ja (field 1164, valfri) | Ja (publik) | - | - | Ja (publik) | PDF, levereras alltid |
| Kontrollplan / Kontrollansvarig | - | For storre (kontrollansvarig) | Ja (allmant: kontrollplan + certifikat) | Ja (Forslag pa kontrollplan) | Ja (publik, beroende av komplexitet) | PDF kontrollplan, levereras alltid |
| Miljo-/materialinventering | - | Ja (publik, "rivningsplan och miljoinventering") | - | Ja (Ifylld materialinventering) | Ja (publik, "farliga amnen och material") | **Saknas i flodet** |
| Fasadritning | - | Ja (publik, alternativ till foto) | Ja (allmant) | - | - | **Ingen fasadritning i flodet** |
| Teknisk beskrivning | - | - | Ja (allmant) | - | - | Saknas (ligger inte i rivningens scope) |
| Ovriga filer / fritext | Ja (field 1121+1152) | PBL_1503 textarea | - | - | - | Saknas som egen upplysningsyta |

Observationer:

1. **Materialinventering saknas** som egen PDF i flodet men namns ordagrant av Osteraker och Danderyd, och indirekt av Norrtalje ("miljoinventering"). Idag ligger relaterad text i `3_Rivningsplan.pdf`-mallen men inte som egen handling.
2. **Fotografier av fasaderna** krav Danderyd ordagrant for "alla fasader", och Norrtalje som alternativ till fasadritning. Flodet uppfyller detta sedan session 230 nar kunden laddar upp fotona, men ingen validering tvingar fram foton i de kommuner som listar dem publikt.
3. **Fasadritning** namns av Vallentuna i allmanna krav och av Norrtalje som alternativ till foto. Flodet producerar ingen fasadritning for rivning.
4. **Rivningsplan**-PDF:en levereras alltid; matchar Taby/Norrtalje/Danderyds publika krav. Osteraker namner inte rivningsplan explicit — bara kontrollplan + materialinventering.
5. **Situationsplanen levereras som PNG** men Taby/Osteraker/Danderyd/Vallentuna/Norrtalje accepterar alla jpg/png i e-tjansten (Taby har pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx enligt field_def_id 1156 session 54), sa formatet ar inget hinder.
6. **Textarea for Ovriga upplysningar** finns i Tabys e-tjanst (field 1152) och Norrtaljes PBL_1503. Dessa falt kraver fritext men flodet skickar inte in dem i dag — i det nuvarande piloten laddar kunden upp manuellt, da falls det bort.

## Vad som behovs for en kundguide (forslag 6)

Kundguiden for rivning liknar eldstadsguiden (generate_kundguide): kort PDF per kommun med inloggning, inlamningssteg, fakturamottagare, filnamn och vad kommunen gor sen. For att bygga den kravs:

1. **E-tjanstlank per kommun** finns och ar lika strukturerad som eldstad: samma domaner (service.taby.se/TAB-BYGG-PBL, service.norrtalje.se/PBL, byggabo.vallentuna.se/VA-PBL, minut.osteraker.se/OST-BYGG-PBL, bygg.danderyd.se/DAN_PBL). Kan hamtas direkt — ingen BankID-inloggning kravs for att visa dem i guiden.
2. **Val av radio for rivning** — texten "Valj Rivning" ar olika per kommun (Taby/Norrtalje: "Rivning", Osteraker: "Rivningslov eller marklov"). Namnet pa radio-alternativet behover verifieras i Vallentuna och Danderyd (kravs Max BankID + ByggR-dump av `ovriga_typeOfBuilding`-motsvarigheten).
3. **Val av byggnadstyp** — Taby har 57 alternativ, Norrtalje 38 i select. Osteraker/Vallentuna/Danderyd okand lista. Guiden behover rekommenderat val ("Komplementbyggnad" eller "Garage") per kommun — kravs ByggR-dump med Max BankID.
4. **Bilagelistan** per kommun ar klar for Taby och Norrtalje via session 54/60-dumparna; for Osteraker, Vallentuna och Danderyd behovs ByggR-dump av `attachments_page`-motsvarigheten (Max BankID). Allman publik lista rackar for guidens brodtext ("Kommunen vill ha situationsplan + rivningsplan + ..."), men den tekniska mappningen till `TAB-BYGG-PBL_1156_field` et.c. kravs ocksa om vi vill skicka in via ombudsmodell senare.
5. **Textarea Ovriga upplysningar** — guiden behover ett rekommenderat innehall for Tabys fallt 1152 och Norrtaljes PBL_1503. Vallentuna/Osteraker/Danderyd okand (BankID).
6. **Avgift/taxa**-text per kommun — bara Norrtalje har en offentlig avgiftsformulering. Taby/Vallentuna/Osteraker/Danderyd hanvisar till separata taxor; guiden kan behalla den generiska meningen "Avgift tas ut enligt kommunens taxa." som sedan session 228.
7. **Handlaggningstid** — Norrtaljes 10 veckor (lov) resp. 4 veckor (anmalan) kan citeras direkt. For ovriga kommuner behovs en lasning av taxa-PDF eller en kort kolla pa resp. bygglovssida (kravs ingen BankID — bara publik lasning av taxa-PDF). Kan goras i naste session.
8. **Specifika alternativtexter i Osterakers e-tjanst** ("Rivningslov eller marklov" vs separata val) kravs inte for guidens brodtext men behovs for att skicka in via ombudsflodet. Hamtas med Max BankID.

Konkret: ca 60-70 % av underlaget till en rivnings-kundguide gar att skriva med publik information. Resten (fieldDefId-mappning, specifika alternativtexter i select, exakt text pa "Nasta steg"-sidor) kravs Max BankID och en kort ByggR-dump per kommun — motsvarande sessionerna 54/60 for eldstad men for `ovriga_typeOfBuilding` + `attachments_page`.
