# Session 319 — Steg 3 (kundflödet): dra eldstaden, vrid, kända ytterväggar inom 1 m, frågor om innervägg i område A/B/C, planritningen visar avstånd till vägg. Dagtid på main. Ingen deploy.

Max beslut 2026-10-29 (beslutsloggen 16:30-17:20): koncept Godkänns, gräns 100 cm fast, områden A/B/C, prototypen Godkänns UTAN zoom. Prototyp (referens för utseende och logik, kopiera inte rakt av): output/spec/318_prototyp_placering.html — öppna den i Playwright och läs koden.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under AA, AB, AC, AD, AE, exakt de och inga andra.

## Vad som ska byggas (bara KUNDFLODE=1; montörsflödet KUNDFLODE=0 exakt som i dag)
1. Placering: eldstaden (symbol 0,6 x 0,5 m, pil = lucka) dras med pekare/finger (pointer events, touch-action none); klick placerar som i dag. Den kan inte hamna utanför den inre linjen (0,3 m innanför konturen, från 316). Baksidan vänds automatiskt mot närmaste vägg (normal till närmaste kant av den inre polygonen) tills kunden tryckt 'Vrid 90°'; Vrid vrider 90 grader i taget relativt den kanten. Måste fungera för vridna byggnader (0117, 51 grader) och oregelbundna (0160 LAHALL 12:9).
2. Avstånd: från mitten av baksidan, vänster sida och höger sida (sett framifrån, mot luckan) räknas avståndet rakt ut till den inre linjen (strålskärning mot polygonen). Avstånd <= 100 cm = känd yttervägg: visas med mått och texten 'Mätt på ritningen', ingen fråga. Framsidan frågas aldrig.
3. Områden: åt de håll där ytterväggen är längre bort än 100 cm ritas skuggade områden 1 m ut: A bakom (bredd = baksidan + 1 m åt varje sida), B vänster, C höger, klippta mot den inre polygonen, med bokstaven i mitten. Färg: obesvarad accent, Ja lila, Nej grå (som prototypen).
4. Frågor (kort per område som i prototypen): 'Finns det en innervägg i område A?' + undertext 'Bakom eldstaden, inom 1 m'. Ja/Nej OBLIGATORISK för att gå vidare. Vid Ja: 'Avstånd ungefär [ ] cm' (heltal 0-100, obligatoriskt) och 'Är väggen brännbar (trä, gips på regel)?' Ja/Nej/Vet ej (frivilligt). Vid Ja ritas en kort vägg (1,5 m) på angivet avstånd. Finns minst en känd yttervägg: en fråga 'Vad är ytterväggen gjord av?' Trä / Puts / sten / Vet ej (frivillig). Svaren nollställs när eldstaden flyttas eller vrids.
5. Ingen zoom. Den gamla väggvarningsrutan #eld-nara-vagg (Max beslut 2026-10-16) behålls OFÖRÄNDRAD och visas som i dag; den nya panelen läggs under den. (318 stannade på att dölja rutan; det görs inte.)
6. Backend: nya FormData-fält, t.ex. eld_riktning_grad, vagg_bak_finns/cm/brannbar, vagg_vanster_..., vagg_hoger_..., ytterv_material. Servern räknar själv om ytterväggens avstånd ur polygonen (litar inte på klienten) med samma regel som frontend; en test jämför JS och Python för samma fall (högst 2 cm skillnad).
8. Servern klampar placeringen: ligger object_pos utanför den inre polygonen (deploy 317 visade eldstaden ritad över ytterväggen för 0117 när placeringen kom från e2e-skriptet) flyttas den till närmaste punkt innanför den inre linjen (eldstadens halva storlek medräknad) och en INFO-rad loggas. Test i test_placering_zoner_319.py. Kontrollera också att planritningens rubrik inte klipps i överkant i A4-PDF:en (317:s PNG visar avskuren rubrik); rätta om den klipps.
7. Planritningen (PDF och PNG): eldstaden ritad med luckans riktning; måttlinjer till kända ytterväggar (<= 1 m); innerväggar från svar som kort vägg (1,5 m) med texten 'vägg (uppgift från kund)'; under ritningen en textrad per håll, t.ex. 'Avstånd till vägg: bakom yttervägg 12 cm (trä); vänster innervägg ca 30 cm (brännbar, uppgift från kund); höger ingen vägg inom 1 m'. Pilen till närmaste vägg från 316 tas bort (ersätts). Inre linje, rumsnamn och övervåningstext från 316 kvar.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/ko.md, docs/ref/frontend.md och output/korningar/316/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python/JS med unicode-escapes för å/ä/ö, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas (ingen rad Tillatna testandringar finns); nya tester i nya filer. HELA SVITEN KÖRS INTE: bara berörda testfiler + test_docs_storlek. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. kundguide_layout.py, data/byggr/*.json, rivningsflödet och montörsflödet (KUNDFLODE=0) orörda. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## AA — baslinje och kartläggning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Output/ko/317/KLAR ska finnas (annars STOPP, bara AE). Baslinje enligt CLAUDE.md. Visa med rg var placeringsklicket, väggvarningen, eldNearestWall, FormData och planritningens avståndspil finns. Lista ALLA befintliga tester som skulle behöva ändras av punkterna 1-7 (rad + nuvarande förväntan). Finns minst ett: STOPP efter AA och AE (Claude frågar Max). Skriv BASLINJE.
Nyckelord: BASLINJE.

## AB — backend
Punkt 6, 7 och 8 (startklart/rules/, generators/planritning_inomhus.py, routes/eldstad.py). Tomma nya fält = ritningen som efter 316 men utan avståndspilen. Nya tester i tests/test_placering_zoner_319.py: strålavstånd rak och vriden byggnad, känd yttervägg <= 1 m, områdesklippning, textraden för tre fall, PDF A3/skala oförändrad.
Nyckelord: stralavstand.

## AC — frontend
Punkt 1-5 i static/index.html + static/js/eldstad.js (eller ny static/js/eldstad_placering.js som laddas). Nya Playwright-tester i tests/test_placering_zoner_ui_319.py: dra (pointer) flyttar och klampar, automatisk riktning, Vrid, 0 frågor i hörn mot ytterväggar, tre områden mitt i rummet, Ja kräver avstånd, Nästa spärrad tills Ja/Nej besvarats, FormData-fälten, KUNDFLODE=0 oförändrat, iPhone-bredd 390 utan sidledes rullning.
Nyckelord: omrade.

## AD — bevis
Lokal server. 0117 MARGRETELUND 13:4 (vriden) och 0160 LAHALL 12:9: tre fall vardera (hörn mot två ytterväggar, mot en yttervägg, mitt i rummet med A Ja 30 cm brännbar, B Nej, C Nej). Skärmbilder av steg 3 dator och iPhone + planritningens PDF renderad till PNG (via routen) i output/e2e_319/. Berörda tester: de nya + test_planritning_rum_316.py, test_planritning_rum_ui_316.py, test_placering.py, test_skala_pdf.py, test_avstand_yttervagg.py, test_steg3_nara_yttervagg.py, test_max_justeringar_273.py, test_montor_tilluft.py + de i AA funna + test_docs_storlek. Mål 0 fel.
Nyckelord: e2e_319.

## AE — avslut
Commit med STATUS.md i SAMMA commit ('## Session 319 (2026-10-29) — Steg 3: dra eldstaden, väggområden A/B/C' överst, 'Senast uppdaterad: 2026-10-29 (session 319)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 319 --bas <HEAD från AA> sist; rapporten även till output/korningar/319/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
