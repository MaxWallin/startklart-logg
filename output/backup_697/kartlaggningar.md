===== kartlaggning_0115_2026-10-15.md =====

# Kartläggning e-tjänst Vallentuna 0115 (Max BankID, 2026-10-15 ca 17:25, Claude i chatten). Inget skickat. Personuppgifter (lagfaren ägare) ej sparade.

URL: byggabo.vallentuna.se/VA-PBL. Efter inloggning börjar tjänsten direkt på "Välj fastighet för ditt ärende" (5 %), ingen sida Typ ansökan.
1. Välj fastighet (PageId=Fastighet): samma upplägg som Norrtälje; "Sök på fastighetsbeteckning" + autocomplete. HACKSTA 1:14 gav TVÅ likadana träffar i listan; första valdes och fungerade. Guiden bör säga "välj HACKSTA 1:14 i listan (finns den två gånger, välj den första)".
2. Information om fastigheten (PageId=propertyinfo, 8 %): Fastighetsbeteckning och "Omfattas fastigheten av detaljplan" låsta; "Om din fastighet har flera adresser markera rätt adress." med tabell Fastighetens adress(er); "Lagfarna ägare av fastigheten" visas låst (namn, adress); "Peka ut byggnaden/området på kartan *" (karta, punkt var redan vald: "Punkt vald, koordinat ..." med "Ta bort punkt" / "Gå till punkt i kartan"). Inga andra fält att fylla. Nästa fungerade direkt.
   Guidens text för 0115 ("fyll i det som är markerat med *") kan ersättas med: "Kontrollera adressen. Peka ut byggnaden på kartan om ingen punkt är vald. Klicka Nästa."
3. Vad ska du göra? (14 %): "Välj en åtgärd *" med bl.a. "Eldstad". Resten av eldstadsflödet är kartlagt sedan tidigare (0115.json).


===== kartlaggning_0117_2026-10-15.md =====

# Kartläggning e-tjänst Österåker 0117 (Max BankID, 2026-10-15 ca 17:35, Claude i chatten). Inget skickat. Personuppgifter (lagfarna ägare, sökande) ej sparade.

URL: minut.osteraker.se/OST-BYGG-PBL. Stegräknare "Steg N av 38".
1. Typ ansökan/anmälan (Steg 2, PageId=frivilligtLov): "Ange ärendetyp *": "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan". GUIDEN FEL: skriver "Åtgärd som kräver lov eller anmälan" — ska vara "Lov- eller anmälningspliktig åtgärd".
2. Välj fastighet (Steg 3): "Välj om du vill söka på adress, beteckning eller punkt på karta *": Sök på fastighetsbeteckning | Sök på adress | Sök på karta. Autocomplete visar "MARGRETELUND 13:4, ÖSTERÅKER" (listan kom först efter att sista tecknet skrevs om).
3. Information om fastigheten (Steg 4, PageId=propertyinfo): "Välj antingen adress(er) eller ange en kommentar." kryssruta per adress; "Kommentar om vilken del av fastigheten ärendet rör? *" (krävs om ingen adress kryssas); "Lagfarna ägare av fastigheten" visas låst; Karta: "Peka ut objektet på kartan eller markera kryssrutan nedan för att hoppa över detta steg", "Peka ut byggnaden/området på kartan *" eller kryss "Jag har inte möjlighet att ange punkt i kartan". Guiden bör säga: kryssa adressen och klicka på huset i kartan (eller kryssa att punkt inte kan anges).
4. Vad ska du göra? (Steg 7): radio "Eldstad".
5. Eldstad (Steg 15, PageId=eldstad_typeOfBuilding): "Vad vill du göra? *" Installation av eldstad eller rökkanal | Väsentlig ändring av eldstad eller rökkanal; "Påverkas fasad av installationen eller ändringen? *" Ja | Nej; "Beskriv ändring i fritext"; fritext (ej *): Märke och modell; Vikt; Vilken slags konstruktion eldstaden placeras på; Vem eller vilket företag som utför installationen; Hur förbränningsluft tillförs; Om det finns några tilluftsintag på grannhus. GUIDEN FEL: listar "byggnadstyp" — Österåker frågar INTE om byggnadstyp.
6. Bilagor (Steg 22): Planritning; Fasadritning; Fasad- och sektionsritning; Prestandadeklaration; Övriga filtyper; Övriga upplysningar. Inga obligatoriska (Nästa fungerade utan fil). Ingen rubrik för situationsplan eller kontrollplan (kontrollplan → Övriga filtyper).
7. Ansöker du som privatperson eller företag? (Steg 26) "*": Privatperson | Ombud för privatperson | Företag.
8. Uppgifter om sökande (Steg 28, PageId=DinaUppgifter): Personnummer * (ÅÅÅÅMMDD-XXXX), Förnamn *, Efternamn *, Adress *, Postnummer *, Ort *, E-post *, Mobil * (obligatorisk här), Projektnr./Fakturamärkning/GLN-nummer/Peppol-ID, Övrig information; "Fakturamottagare *" Samma person och adress som ovan | Annan fakturamottagare: privatperson | ...: företag; "Medsökande *" Ja | Nej. GLAPP i guiden: Fakturamottagare och Medsökande saknas.
Stannade på steg 28 av 38. Steg 29–38 (granska/skicka) ej kartlagda.


===== kartlaggning_0123_2026-11-19.md =====

# Kartläggning e-tjänst Järfälla 0123 (Max BankID, 2026-11-19 ca 20:40 lokal tid, Claude i Claude-appens webbläsare). Inget skickat, inget sparat. Personuppgifter (även lagfarna ägare) ej sparade.

Ingång: e-tjanster.jarfalla.se/oversikt/overview/679 "Bygglov - söka bygglov och anmälan" -> "Anmäl/ansök om lov" (oversikt/external/1602) -> bygglov.jarfalla.se/JA-BYGG-PBL "Söka bygglov och andra åtgärder" -> "Tryck logga in för att börja". Inloggning (twoday/Sirius): BankID | Telia e-legitimation | Freja eID+. Plattform som Danderyd/Östersund/Sollentuna (EServices/Common/BlockPage.aspx?eServiceName=JA-BYGG-PBL). Blankett-alternativ: bygglov@jarfalla.se / post Bygg- och miljöförvaltningen, Bygglovsavdelningen, 177 80 Järfälla.

1. Typ ansökan/anmälan (5 %): "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan".
2. Välj fastighet (7 %, PageId=Fastighet): "Sök på fastighetsbeteckning" | "Sök på adress" (INGEN kartsökning). "Du måste välja fastigheten från listan." Autocomplete ("VIKSJÖ 5:43, JÄRFÄLLA").
3. Information om fastigheten (PageId=propertyinfo): "Välj adress (er) eller skriv en kommentar"; adressen INTE förkryssad (kryssa SPADVÄGEN 5 osv.); lagfarna ägare visas; INGET kartsteg.
4. Vad ska du göra? (18 %): "Eldstad".
5. Eldstad (39 %, PageId=eldstad_typeOfBuilding): "Vad vill du göra? *" "Installation av eldstad eller rökkanal" | "Väsentlig ändring av eldstad eller rökkanal"; "Påverkas fasad av installationen eller ändringen? *" Ja | Nej; "Ev kommentar"; "I vilken typ av byggnad ska installationen/ändringen utföras? *" Enbostadshus | Flerbostadshus | Annat (INGET Tvåbostadshus/Fritidshus); "Uppgifter om eldstad eller rökkanalen" (valfria): Märke och modell på eldstaden eller rökkanalen; Vikt på eldstaden; Vilken slags konstruktion eldstaden placeras på; Hur förbränningsluft tillförs eldstaden; Om det finns några tilluftsintag på grannhus som kan störas av röken (INGET installatörsfält).
6. Bilagor (PageId=attachments_page): pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx. Rubriker: Situationsplan | Planritning | Fasadritning | Förslag till kontrollplan | Övriga filtyper | Övriga upplysningar. Inget obligatoriskt för att gå vidare. INGEN rubrik för prestandadeklaration (läggs under Övriga filtyper).
7. Privatperson/företag (68 %): Privatperson | Ombud för privatperson | Företag (+ "Mina ombud" Bolagsverket Ja | Nej).
8. Uppgifter om sökande: Personnummer *, Förnamn *, Efternamn *, Adress *, Postnummer *, Ort *, E-post *, Telefon, Mobil * (mobil obligatorisk, inte telefon), Projektnummer / Fakturamärkning, Övrig information, Fakturamottagare *.
Stannade här.

Att notera: Järfälla har rubriken "Situationsplan" (enda av de kartlagda förutom att Östersund vill ha "Karta som redovisar sökt byggnad"). Vår situationsplan/karta bör laddas upp där.


===== kartlaggning_0162_2026-10-15.md =====

# Kartläggning e-tjänst Danderyd 0162 (Max BankID, 2026-10-15 ca 17:45, Claude i chatten). Inget skickat. Personuppgifter ej sparade.

URL: bygg.danderyd.se/DAN_PBL.
1. Typ ansökan/anmälan (5 %, PageId=frivilligtLov): "Ange ärendetyp *": "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan". Guiden ska använda exakt denna text.
2. Välj fastighet (PageId=Fastighet): listar först sökandens egna fastigheter ("Du har inga fastigheter registrerade på ditt personnummer." om inga); "Annan fastighet" / "Sök fastighet"; "Hur många fastigheter gäller ärendet? *" (max 5); "Sök på fastighetsbeteckning" har autocomplete ("MENJA 6, DANDERYD" visas och väljs). GUIDEN FEL om den säger "inget autocomplete". Adressökning kräver exakt adress.
3. Information om fastigheten (10 %, PageId=propertyinfo): Fastighetsbeteckning och "Omfattas fastigheten av detaljplan" låsta (MENJA 6: Ja) med länk till detaljplan; "Gäller ärendet del av fastigheten? *" (visas när fastigheten har flera adresser; vid en adress: "Fastigheten har endast en adress." och adressen är förkryssad); "Kommentar om vilken del av fastigheten ärendet rör?"; Lagfarna ägare visas låst. Inget att fylla i vid en adress; klicka Nästa.
4. Vad ska du göra? (15 %): rullista "Ange åtgärd i listan": "Eldstad, installation eller ändring". Guiden stämmer.
5. Eldstad (36 %): "Vad vill du göra? *" "Installation av ny eldstad eller rökkanal" | "Väsentlig ändring av befintlig eldstad eller rökkanal"; "Påverkas fasad av installationen eller ändringen? *" Ja | Nej, hjälptext "Om rökröret eller skorstenen placeras utanpå fasaden och inte bara sticker upp genom taket så ska du svara ja."; "Beskriv ändring i fritext"; "På vilken typ av byggnad ska ändringen utföras? *" Enbostadshus | Flerbostadshus | Förråd | Garage | Komplementbyggnad | Carport | Tvåbostadshus | Annan byggnad (INGET Fritidshus — fritidshus måste mappas till Annan byggnad eller Enbostadshus, beslut krävs); enda fritextfält: "Om det finns några tilluftsintag på grannhus som kan störas av röken". Inga fält för märke/modell, vikt, installatör, konstruktion, förbränningsluft.
6. Handlingar (57 %): Planritning; Fasadritning; Kontrollplan; Broschyr; Övrigt; Övriga upplysningar. Kommunens text: "Endast en ritning per fil", ritningar ska vara "skalenliga" och "måttsatta". Inga obligatoriska för att gå vidare. Ingen rubrik för situationsplan (stämmer med Max beslut).
7. Ansöker du som privatperson eller företag? (68 %) "*": Privatperson | Ombud för privatperson | Företag. Privatperson är verifierat nu.
8. Uppgifter om sökande (71 %): Personnummer *, Förnamn *, Efternamn *, Adress *, Postnummer *, Ort *, E-post *, Telefon *, Mobil, Projektnummer/Fakturareferens, Övrig information; "Fakturamottagare *" (Samma person och adress som ovan | Annan: privatperson | Annan: företag); "Medsökande *" Ja | Nej. GLAPP i guiden som i övriga kommuner.
Stannade på 71 %.


===== kartlaggning_0163_2026-11-19.md =====

# Kartläggning e-tjänst Sollentuna 0163 (Max BankID, 2026-11-19 ca 21:00, Claude i Claude-appens webbläsare). Inget skickat, inget sparat. Personuppgifter (även lagfarna ägare som visas) ej sparade.

Ingång: sollentuna.se -> Bygga, bo & miljö -> Eldstad, installation eller ändring (checklista 5 steg: kontrollplan, prestandadeklaration, äldre ritningar, byggnadsritningar, skicka in) -> "Jag vill skicka in min anmälan via e-tjänst" = samhallsbyggnad.sollentuna.se/SOLL-BYGG-PBL ("Söka lov eller göra en anmälan"). Inloggning BankID | Freja eID (e-identitet). Plattform som Danderyd/Östersund (EServices/Common/BlockPage.aspx?eServiceName=SOLL-BYGG-PBL).
Kommunens sida: handlingar = anmälan via e-tjänst, plan- och fasadritning, prestandadeklaration, förslag på kontrollplan. Handläggning ca 2-4 veckor, kostnad ca 3000-4000 kr. Ny skorsten med stor påverkan på karaktären (t.ex. rökkanal utanpå fasad) = bygglov.

1. Typ ansökan/anmälan (5 %, PageId=frivilligtLov): "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan".
2. Välj fastighet (7 %, PageId=Fastighet): "Annan fastighet"/"Sök fastighet"; antal fastigheter; "Sök på fastighetsbeteckning" (autocomplete, "EREMITEN 20, SOLLENTUNA") | adress | karta.
3. Information om fastigheten (PageId=propertyinfo): beteckning/detaljplan låsta; "Fastigheten har endast en adress." adressen FÖRKRYSSAD; "Ev. kommentar om vilken del ..."; Lagfarna ägare visas; "Karta: Peka ut objektet på kartan eller markera kryssrutan" -> "Jag har inte möjlighet att ange punkt i kartan".
4. Vad ska du göra? (18 %, PageId=choosetypeofaction): radioknapp "Eldstad".
5. Eldstad (39 %, PageId=eldstad_typeOfBuilding): "Vad vill du göra? *" "Installation av eldstad eller rökkanal" | "Väsentlig ändring av eldstad eller rökkanal"; "Påverkas fasad av installationen eller ändringen? *" Ja | Nej; "Beskriv ändring i fritext"; "På vilken typ av byggnad ska ändringen utföras? *" Enbostadshus | Flerbostadshus | Tvåbostadshus | Annat (INGET Fritidshus); "Uppgifter om eldstad eller rökkanalen" (valfria): Märke och modell på eldstaden eller rökkanalen (ETT fält); Vikt på eldstaden; Vilken slags konstruktion eldstaden placeras på; Vem eller vilket företag som utför installationen; Hur förbränningsluft tillförs eldstaden; Om det finns några tilluftsintag på grannhus som kan störas av röken. Ingen kontrollpunkt-kryssruta.
6. Bilagor (PageId=attachments_page): Bilder jpeg/jpg/pdf/png, Dokument pdf/doc/docx, max 100 MB totalt. Rubriker: Planritning | Fasadritning | Kontrollplan | Prestandadeklaration | Övriga filtyper | Övriga upplysningar. Inget obligatoriskt för att gå vidare.
7. Privatperson/företag (68 %): Privatperson | Ombud för privatperson | Företag.
8. Uppgifter om sökande (73 %): som Danderyd/Östersund (Personnummer *, namn, adress, E-post *, Telefon *, Mobil, Projektnummer/Fakturareferens, Fakturamottagare *, Medsökande *).
Stannade på 73 %.

Jämförelse: närmast Danderyd 0162 (samma rubriker Planritning/Fasadritning/Kontrollplan + Prestandadeklaration), men Sollentuna har fälten om eldstaden (som Östersund) och Tvåbostadshus. Kontrollplan laddas upp (som pilotkommunerna).


===== kartlaggning_0180_publik_2026-11-19.md =====

# Stockholm 0180 — publik information (ej inloggad), 2026-11-19 ca 21:10 lokal tid. Inloggad kartläggning väntar (Max beslut).

Källa: bygglov.stockholm/nar-behovs-bygglov/andra-inomhus/eldstad-braskamin-och-skorsten/ (uppdaterad enligt PBL-ändringar 1 dec 2025).
- Anmälan + startbesked krävs för: installera eldstad, skorsten eller rökkanal; spisinsats/byte som ändrar eldningsförhållanden (t.ex. rökgastemperatur); byte till tyngre eldstad som kräver förstärkning; byte med ny anslutning till befintlig rökkanal (ny håltagning, murning); byte till annat bränsleslag.
- Ny utvändig skorsten/rökkanal: kan kräva bygglov (fasadändring); ska redovisas på fasadritning. Råd: samråd med skorstensfejarmästaren.
- Handlingar för startbesked: Ansökan och anmälan (e-tjänst); Fasadritning (skala 1:100, fasader rakt framifrån, material/kulör, befintliga och nya marknivåer, förhållande till grannfastigheter); Kontrollplan (kan lämnas senast vid tekniskt samråd); Planritning (skala 1:100, måttsatt, rumsindelning, dörrar, fönster, eldstad, rökgång och skorsten); Tillverkarens produktblad, specifikation eller detaljritning; Ytterligare handlingar vid behov.
- Handläggning: beslut inom 4 veckor från komplett anmälan (kan förlängas 4 veckor). Taxa enligt stadsbyggnadsnämnden.
- CE-märkt eldstad = krav på utsläpp och verkningsgrad uppfyllda.

E-tjänst: etjanster.stockholm.se/bygglov/ -> "Ansök eller gör en anmälan" (Bygglov/hem/ansokan). Egen plattform (inte minut/Open ePlatform). Inloggning privatperson eller företag (login001.stockholm.se): BankID och Mobilt BankID | Freja eID+ | tjänstekort/SITHS. Företag måste först registreras i stadsbyggnadskontorets kundregister (formulär). Inloggning giltig 120 min (60 min inaktiv). Ej inskickade uppgifter sparas 7 dagar. Kakor: valt "Godkänn nödvändiga kakor".

Att notera: Stockholm kräver skala 1:100 för både plan och fasad (vi ritar fasad 1:50) samt marknivåer och grannförhållande i fasaden.


===== kartlaggning_0186_2026-11-19.md =====

# Kartläggning e-tjänst Lidingö 0186 (Max BankID, 2026-11-19 ca 21:00 lokal tid, Claude i Claude-appens webbläsare). Inget skickat, inget sparat. Personuppgifter ej sparade.

Ingång: minasidor.lidingo.se/oversikt/overview/350 "Bygg - Bygglov och anmälningspliktiga åtgärder" -> Starta (oversikt/external/744) -> eservice.lidingo.se/PBL "Söka bygglov och andra åtgärder" -> Setup.aspx?Service=PBL&skipintro=true. Inloggning (grandid): BankID på denna enhet | BankID på annan enhet | Freja orgID | Freja eID+ | SITHS eID | Telia | Foreign eID. Plattform som Danderyd/Östersund/Sollentuna/Järfälla (BlockPage.aspx?eServiceName=PBL). Ärenden kan inte följas på Mina sidor (annat handläggningssystem).

1. Typ ansökan/anmälan: "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan".
2. Välj fastighet: beteckning (autocomplete, "JÄRVEN 3, LIDINGÖ") | adress (exakt) | karta.
3. Information om fastigheten: "Välj antingen adress(er) eller ange en kommentar." Adressen INTE förkryssad. Lagfarna ägare visas. Karta: peka ut eller "Jag har inte möjlighet att ange punkt i kartan".
4. Vad ska du göra?: "Eldstad" ("Nyinstallation eller ändring av eldstad/rökrör.").
5. Eldstad (PageId=eldstad_typeOfBuilding): "Vad vill du göra? *" Installation av eldstad eller rökkanal | Väsentlig ändring ...; "Påverkas fasad ...? *" Ja | Nej (hjälptext som Östersund); "Beskriv ändring i fritext"; "På vilken typ av byggnad ska ändringen utföras? *" Enbostadshus | Flerbostadshus | Tvåbostadshus | Annat (+ rullista med bl.a. Fritidshus, Komplementbyggnad); "Uppgifter om eldstad eller rökkanalen" (valfria): Märke och modell på eldstaden eller rökkanalen (ett fält); Vikt; Konstruktion; Vem eller vilket företag som utför installationen; Förbränningsluft; Grannars tilluftsintag. Ingen kontrollpunkt-kryssruta.
6. Bilagor: pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx. Rubriker: Situationsplan | Planritning | Fasadritning | Förslag till kontrollplan | Produktinformation | Övriga bilagor | Prestandadeklaration | Övriga upplysningar. Inget obligatoriskt.
7. Privatperson/företag: "Privatperson - ansöker åt mig själv" | "Ombud för privatperson - hjälper någon annan med ansökan" | "Företag - ansöker för egen räkning eller åt kund" (företag: företagets uppgifter, fakturaadress, kontaktperson; inloggad blir företagsombud) + "Mina ombud" Ja | Nej. Relevant för installatörer.
Stannade här (sökandesidan som övriga på plattformen).


===== kartlaggning_0188_2026-10-15.md =====

# Kartläggning e-tjänst Norrtälje 0188 (Max BankID, 2026-10-15 ca 17:15, Claude i chatten). Inget skickat. Personuppgifter ej lästa eller sparade.

URL: service.norrtalje.se/PBL (Sokigo). Login: "Logga in" med e-legitimation.

1. Typ ansökan/anmälan (PageId=frivilligtLov): "Ange ärendetyp *" radio: "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan". Guiden stämmer.
2. Välj fastighet för ditt ärende (PageId=Fastighet): ruta "Annan fastighet" / kryss "Sök fastighet"; "Hur många fastigheter gäller ärendet? *" (förifyllt 1); "Välj om du vill söka på adress eller fastighetsbeteckning *" radio "Sök på fastighetsbeteckning" | "Sök på adress"; "Ange fastighetsbeteckning *" med autocomplete (välj i listan).
3. Information om fastigheten (PageId=propertyinfo): Fastighetsbeteckning och "Omfattas fastigheten av detaljplan" visas låsta (MARUM 8:32: Nej). "Välj antingen adress(er) eller ange en kommentar." Tabell Fastighetens adress(er) med kryssruta per adress; "Kommentar om vilken del av fastigheten ärendet rör?" (* tills adress kryssats). Guiden: kryssa adressen.
4. Vad ska du göra? (PageId=choosetypeofaction): radio "Eldstad" ("Nyinstallation eller ändring av eldstad/rökrör."). Guiden stämmer.
5. Eldstad (PageId=eldstad_typeOfBuilding): "Vad vill du göra? *" Installation av eldstad eller rökkanal | Väsentlig ändring av eldstad eller rökkanal (+ "Beskriv ändring i fritext"); "På vilken typ av byggnad ska ändringen utföras? *" Enbostadshus | Flerbostadshus | Fritidshus | Tvåbostadshus | Annat; "Vilken typ av eldstad eller rökkanal gäller anmälan?" kryssrutor Bastukamin | Braskamin | Kassett i befintlig öppen spis | Kalekugn (stavat så i e-tjänsten) | Vedspis/köksspis | Värmepanna | Öppen spis (ej obligatoriskt, SAKNAS i guiden); fritext (ej *): Märke och modell; Vikt; Vilken slags konstruktion eldstaden placeras på; Vem eller vilket företag som utför installationen; Hur förbränningsluft tillförs; Om det finns några tilluftsintag på grannhus som kan störas av röken.
6. Bilagor (PageId=attachments_page): Situationsplan i skala 1:400, 1:500 eller 1:1000; Planritning i skala 1:100; Fasadritning i skala 1:100; Övriga bilagor; Övriga upplysningar. Inga uppladdningar obligatoriska för att gå vidare (Nästa fungerade utan fil). Filtyper pdf, gif, jpeg, jpg, png, tif, tiff, doc, docx.
7. Ansöker du som privatperson eller företag? (PageId=privatorforetag) "*": Privatperson | Ombud för privatperson | Företag.
8. Uppgifter om sökande (PageId=DinaUppgifter): Personnummer *, Förnamn *, Efternamn *, Adress *, Postnummer *, Ort *, E-post *, Telefon *, Mobil, Projektnummer/Fakturamärkning, Övrig information om sökande; "Fakturamottagare *": Samma person och adress som ovan | Annan fakturamottagare: privatperson | Annan fakturamottagare: företag; "Medsökande *": Ja, jag önskar registrera en medsökande | Nej. GLAPP: guiden säger bara "kontrollera e-post och telefon"; Fakturamottagare och Medsökande saknas.
Stannade på steg 8 (73 %). Inget sparat med Spara, inget skickat.


===== kartlaggning_2321_2026-11-23.md =====

# Kartlaggning Åre 2321 (Max BankID, 2026-11-23 ca 15:00, Claude i Claude-appens webblasare). Inget sparat, inget skickat.

Kalla 1 - e-tjanstens oversikt https://e-tjanster.are.se/oversikt/overview/213 (Open ePlatform, 'Bygglovsansökan m.m'), ordagrant:
'För åtgärder som omfattas av en anmälan så ska blanketten användas istället för e-tjänsten (se länk här till höger).'
Steg i e-tjansten: Fastighet, Area och material, Vatten och avlopp, Övriga upplysningar, Bilagor, Kontaktuppgifter, Förhandsgranska, Signera och skicka in. Inloggning Mobilt BankID eller Freja eID. Arendet kan overlatas (Spara -> Mina sidor -> Överlåt ärende).

Kalla 2 - inloggat (Max), steg 1 Fastighet: 'Sök via fastighet' hittar 'ÅRE LIEN 3:18'. 'Åtgärder' har bara Bygga nytt / Bygga om och bygga till / Markförändring / Rivning. Under 'Bygga om och bygga till': En- eller tvåbostadshus, Fritidshus, Komplementbyggnad, Industri- och lagerbyggnad, Flerbostadshus, Mur eller plank, Annan byggnad, Balkong, Skärmtak, Takkupa, Tillbyggnad, Ändrad användning, Ändra fasad och tak, Annan ändring, ... INGET val for eldstad/rokkanal. Slutsats: eldstadsanmalan gors pa BLANKETTEN, inte i e-tjansten.

Kalla 3 - kravsidan https://www.are.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/vad-ska-du-bygga/installation-eller-andring-av-eldstad-kamin (uppdaterad 2026-11-06): 'ansökan via e-tjänst eller med blankett' (motsager kalla 1 for eldstad; e-tjansten har inget eldstadsval). Handlingar: situationsplan/översiktskarta som visar vilken byggnad åtgärden avser; planritning; fasadritning om det handlar om installation av ny skorsten (det ska framgå att skorstenen mynnar ut 1m över taktäckningsmaterialet enligt BFS 2024:7); sektionsritning om rökrör/skorsten passerar flera plan; prestandadeklaration för eldstad och rökrör; förslag på kontrollplan - behövs ej för en- och tvåbostadshus. Fortsatt krav för flerbostadshus samt verksamheter. Handläggningstid ca 1-4 veckor. Kostnad: 4 784 kr. Om ny skorsten väsentligt påverkar byggnadens yttre utseende behövs även bygglov.

Kalla 4 - blanketten 'Ansökan om bygglov, anmälan m.m.' https://e-tjanster.are.se/oversikt/getflowform/897/344 (PDF 987 kB; aven are.se-lank fran kravsidan, 599 kB). 'Ärendet avser' har kryss 'Eldstad/rökkanal'. 'Bifogade handlingar': Situationsplan, Kontrollplan/rivningsplan, Sektioner, Markplaneringsritning, Fasadritningar med marklinjer, Planritningar, Färdigställandeskydd, Teknisk beskrivning, Verksamhetsbeskrivning, Foto. Inskicksadress/e-post: EJ VERIFIERAD (PDF-texten trasig; trolig byggenheten@are.se). Postadress kommunen: Åre kommun, Box 201, 837 22 Järpen. Kontaktcenter 0647-161 00, kontaktcenter@are.se.

Testfastighet (Max 2026-11-23): ÅRE LIEN 3:18.
Obs: PDF-blanketten oppnades i webblasaren och kan ha laddats ner till Max dator (Hämtade filer).


===== kartlaggning_2380_2026-11-19.md =====

# Kartläggning e-tjänst Östersund 2380 (Max BankID, 2026-11-19 ca 20:15, Claude i Claude-appens webbläsare). Inget skickat, inget sparat. Personuppgifter ej sparade.

Ingång: eservice.ostersund.se -> "Bygg 01 - Söka bygglov och andra åtgärder" (oversikt/overview/237, Starta = oversikt/external/312) -> inloggning BankID eller Freja eID+ -> minut.ostersund.se/EServices/Common/BlockPage.aspx?eServiceName=PBL (samma plattform som Danderyd).

1. Information (2 %, PageId=InfoPage): steg: Fastighet, Åtgärd, Ritningar/Handlingar, ev. kontrollansvarig, sökande, ev. fakturamottagare/medsökande, Signera.
2. Typ ansökan/anmälan (PageId=frivilligtLov): "Lov- eller anmälningspliktig åtgärd" | "Frivillig ansökan".
3. Välj fastighet (7 %, PageId=Fastighet): egna fastigheter listas; "Annan fastighet" / "Sök fastighet"; "Hur många fastigheter gäller ärendet? *" (max 5); "Sök på fastighetsbeteckning" (autocomplete, "MÅSEN 6, ÖSTERSUND") | "Sök på adress" (exakt adress) | "Sök på karta". Avregistrerade fastigheter ger "Denna fastighet är inte levande. Ansökningar och anmälningar kan inte göras." (ODENSALA 1:1, 1:5).
4. Information om fastigheten (10 %, PageId=propertyinfo): Fastighetsbeteckning och "Omfattas fastigheten av detaljplan" låsta (MÅSEN 6: Ja). Adressen är INTE förkryssad (skiljer från Danderyd): kryssa adressen, annars krävs "Kommentar om vilken del av fastigheten ärendet rör? *". "Klicka på aktuell byggnad/plats på kartan med handen *" (obligatorisk) eller kryssa "Jag har inte möjlighet att ange punkt i kartan". "Övrig information om fastigheten" valfri.
5. Vad ska du göra? (PageId=choosetypeofaction): radioknapp "Eldstad" ("Nyinstallation eller ändring av eldstad/rökrör.").
6. Eldstad (PageId=eldstad_typeOfBuilding):
   - "Vad vill du göra? *" "Installation av eldstad eller rökkanal" | "Väsentlig ändring av eldstad eller rökkanal"
   - "Påverkas fasad av installationen eller ändringen? *" Nej | Ja (hjälptext: skorsten/rökrör utanpå fasaden = Ja)
   - "Beskriv åtgärd i fritext"
   - "I vilken typ av byggnad ska eldstaden installeras/ändras? *" Enbostadshus | Flerbostadshus | Fritidshus | Rad/kedjehus | Annan byggnad (+ lång rullista). Fritidshus FINNS (skiljer från Danderyd).
   - "Uppgifter om eldstad eller rökkanalen" (valfria fritextfält): Märke och modell på eldstaden; Märke och modell på rökkanalen; Vikt på eldstaden ("måste anges för att veta om det krävs förstärkning"); Vilken slags konstruktion eldstaden placeras på; Vem eller vilket företag som utför installationen; Hur förbränningsluft tillförs eldstaden; Om det finns några tilluftsintag på grannhus som kan störas av röken.
   - "KONTROLLPLAN" "Kontrollpunkt *": kryssruta "Jag kommer att skicka in ett godkänt sotarprotokoll innan eldstaden tas i bruk." (slutbesked kräver godkänt sotarprotokoll). Ingen kontrollplan-uppladdning krävs.
7. Bilagor (PageId=attachments_page): PDF ensidiga, max 110 MB totalt, pdf/gif/jpeg/jpg/png/tif/tiff/doc/docx. Rubriker: PLANRITNING (placering av eldstad, våningsplan, funktioner/fönster/dörrar/fast inredning); FASADRITNING (alla berörda väderstreck, skorsten med mått mot tak och nockhöjd; kommunens text: "minst 1 meter över taktäckning samt lägst upp till nock"); FOTO/MONTAGE (befintlig skorsten: foto i stället för fasadritning); KARTA SOM REDOVISAR SÖKT BYGGNAD/OMRÅDE (markera byggnaden, Östersundskartan); PRODUKTBESKRIVNING (CE-intyg eldstad och rökrör); Övriga filtyper; Övriga upplysningar. Inga bilagor obligatoriska, men "Du måste antingen bifoga en bilaga eller skriva en kommentar".
8. Ansöker du som privatperson eller företag? (68 %, PageId=privatorforetag) "*": Privatperson | Ombud för privatperson | Företag (+ "Vill du hämta företag från Bolagsverkets tjänst 'Mina ombud' för byggärenden? *" Ja | Nej).
9. Uppgifter om sökande (73 %, PageId=DinaUppgifter): Personnummer * (ÅÅÅÅMMDD-XXXX), Förnamn *, Efternamn *, Adress *, Postnummer *, Ort *, E-post *, Telefon *, Projektnummer/Fakturareferens, Övrig information; faktura bara brev/Digital Post; "Fakturamottagare *" (Samma person | Annan: privatperson | Annan: företag); "Medsökande *" Ja | Nej.
Stannade på 73 %.

ATT BESLUTA (Max):
- Kommunens skorstenstext "minst 1 meter över taktäckning samt lägst upp till nock" är strängare än NVI 3000 fall 2 (under nock tillåtet). StartKlart ritar NVI-höjd (t.ex. 0,41-0,60 m under nock). Risk för komplettering i Östersund.
- KARTA SOM REDOVISAR SÖKT BYGGNAD är en egen rubrik: vår situationsplan/karta?
- PRODUKTBESKRIVNING = CE-intyg/DoP för eldstad OCH rökrör.


===== kartlaggning_2580_2026-11-19.md =====

# Kartläggning e-tjänst Luleå 2580 (Max BankID, 2026-11-19 ca 20:35, Claude i Claude-appens webbläsare). Inget skickat, inget sparat, inga filer uppladdade. Personuppgifter ej sparade (e-post ifylld som test@example.com, referens 'Kartlaggning').

Ingång: sjalvservice.lulea.se/eldstad -> "Eldstad och rökkanal - anmäla installation eller väsentlig ändring" (oversikt/overview/2625, Starta = oversikt/flow/11076). Egen eldstadstjänst (Open ePlatform, ej Bygg-tjänsten). Inloggning via "Norrbottens e-nämnd" (login.grandid.com): BankID på denna enhet | BankID på annan enhet | Telia | Freja eID+ | Foreign eID. Eldstad vid bygglov anmäls i bygglovsansökan i stället.
8 steg: Kontaktuppgifter, Anmälan, Fastighet, Eldstad, Rökkanal, Bilagor, Förhandsgranska, Signera och skicka in. Spara-knapp finns.

1. Kontaktuppgifter: "Gör du anmälan för privatperson eller företag?" Privatperson | Företag eller organisation. "Vill du att någon fler person ska vara kopplad till anmälan?" Jag vill lägga till en medsökande | Jag vill göra anmälan åt en annan person, som ett ombud | Nej. Dina kontaktuppgifter (Personnummer 12 siffror, Förnamn, Efternamn, Adress, Postnummer, Ort förifyllda från e-legitimation/profil), E-postadress * + Bekräfta, Mobiltelefon + Bekräfta, Telefon, Notifieringar e-post/SMS, "Uppdatera kontaktuppgifterna under mina uppgifter". "Är faktureringsadressen annan än ovan?" Nej | Ja. "Märkning av faktura" - Referens * (OBLIGATORISK). "Finns det någon annan kontaktperson ...?" Nej | Ja.
2. Anmälan: "Vad vill du anmäla? *" kryssrutor Eldstad | Rökkanal (minst 1). "Behöver du ett bygglov för din skorsten? *" Nej, huset omfattas inte av utökad lovplikt | Ja, ... och jag kommer att söka bygglov | Ja, ... och jag har sökt bygglov.
3. Fastighet: "Fastighetsbeteckning *" FRITEXT (ingen autocomplete, exempel 'HAMNEN 1:23'), "Fastighetens adress" fritext. "I vilken typ av byggnad ska eldstad/rökkanal installeras? *" kryssrutor: En- eller tvåbostadshus | Fritidshus | Komplementbyggnad | Industri- och lagerbyggnad | Flerbostadshus | Annat.
4. Eldstad: "Vilken typ av eldstad ska du installera?" kryssrutor: Byta befintlig eldstad | Braskamin | Eldstad | Bastuaggregat | Värmepanna | Annat. "På vilken våning i en- eller tvåbostadshuset ska eldstad placeras?" Övervåning | Entrévåning | Källarvåning; "Ange rum:" fritext.
5. Rökkanal: "Vilken typ av skorsten ska du installera eller ändra?" Befintlig skorsten | Ny skorsten.
6. Bilagor (PDF, max 100 MB, filnamn max 255 tecken; "döp filerna beskrivande"): Planritning * (OBLIGATORISK, skala 1:100); Fasadritning (skala 1:100 enligt Hjälp; "skorstenen ska vara minst 1 meter över taktäckningsmaterialet och bör mynna över husets nock"; ska visa skorstenens höjd över taknock; länk till exempelritning); Teknisk beskrivning och prestandadeklaration; Övriga bilagor. Ingen kontrollplan-uppladdning. Info: startbesked gäller två år; slutbesked kräver godkänt sotningsintyg.
Stannade på steg 6 (Planritning obligatorisk, inget laddades upp).

ATT BESLUTA (Max):
- Fasadritning skala 1:100 enligt Luleå (vi ritar 1:50 på A3). Godtas 1:50? Eller 1:100-variant för Luleå.
- "bör mynna över husets nock" (Luleå) / "lägst upp till nock" (Östersund) - strängare/annorlunda än NVI 3000 fall 2.
- Fastighetsbeteckning fritext: guiden ska ange exakt stavning.
- Fakturareferens obligatorisk.


