# Session 354 — Max justeringar 2026-11-01, del B: punkt 1 — valet av byggnad flyttas fran steg 3 till steg 1 med samma karta som rivningens steg 2. Dagtid pa main. Ingen deploy.

Max 2026-11-01: 'Jag gillar att man soker pa sin fastighet och direkt ser kartan.' GRUNDPRINCIP (Max 2026-10-21): ateranvand sa mycket som mojligt mellan floden. Kartlaggning: output/spec/352_kartlaggning_resultat.md avsnitt Punkt 1 (las hela). 353 (main a7e6577) har redan flyttat Fastighetstyp + Antal vaningar till eldp1 och infort ',' -> ':' — bygg vidare pa det.

Las om den har filen efter varje kontextsammanfattning. Rapportera under EC, ED, EE, EF, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och 352_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes; nya kundtexter med å/ä/ö och testa stavningen. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Rivningsflodet ska se ut och fungera exakt som i dag. Montorsflodet (KUNDFLODE=0) far samma steg 1. Serverns API (building_lat/building_lon som Form-falt) oforandrat. Tillatna testandringar (bara dessa, samma avsikt, inga borttagna kontroller utan ersattning, inga nya skip): tests/test_ordning_steg3_284.py, tests/test_byggval_272.py, tests/test_frontend_kontrakt.py, tests/test_frontend_sektioner.py, tests/test_steg1_353.py, tests/test_frontend_eldstad_behavior.py. Kraver annan testfil andring: STOPP och lista (grep efter id/text i tests/ forst). Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_354/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## EC — karta i steg 1
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. static/js/map.js: gor kartan parameterdriven (prefix 'rv' eller 'eld': data, kart-div, kort for vald byggnad, ortofotots fastighetsfalt) sa att SAMMA funktioner ritar bada flodenas kartor: flygbild/gra enligt kartbakgrund, fastighetsgrans, byggnader pa tomten gula, grannar vita, vald rod, kortet med typ + byggnadsarea (som 255/267/272). Rivningens anrop ger identiskt resultat som fore.
2. static/index.html eldp1, ordning: Kommun, Trakt, Nummer, knappen 'Sök fastighet'. Efter lyckad sokning stannar kunden i steg 1: kartan (#eld-map) visas direkt under sokningen, med samma rubrik/hjalptext som rivningens steg 2 och kortet for vald byggnad; darefter Fastighetstyp och Antal vaningar; sist knappen 'Nästa' till steg 2. Fore sokningen visas bara sokfalten. Ny sokning ersatter kartan. Ar bara en byggnad pa tomten: forvald som i rivningen (gor som rivningen gor i dag).
3. Validering vid 'Nästa': vald byggnad, Fastighetstyp och Antal vaningar kravs (samma felstil som ovriga tvingande falt; text for byggnad: 'Välj byggnaden där eldstaden ska installeras.').
4. static/js/eldstad.js: valet lagras (t.ex. eldSelectedBldg); eldGoToPlacering, eldInitCanvas, eldGenerate, fasadsteget och allt som i dag laser #eld-cv-bldg anvander den. #eld-cv-bldg-row / #eld-byggval tas bort ur eldp3 (steg 3 borjar med vaningsplan/rum).
Skriv KARTA.
Nyckelord: KARTA.

## ED — liten rattning fran 353
Rokkanal-kortet: badgen 'Kommer snart' ligger over rubriken 'Ny utanpåliggande skorsten' pa iPhone (390 px) — lagg badgen sa att rubriken syns hel (t.ex. pa egen rad under rubriken eller i slutet av undertexten). Flytta stilen check-row-soon till static/css (353 forslag 3). Skriv BADGE.
Nyckelord: BADGE.

## EE — tester, e2e och bilder
Nytt test tests/test_karta_steg1_354.py (Playwright mot lokal server, 1280x900 och 390x844): sok 0160 LAHÄLL '12:9' -> #eld-map synlig i eldp1, byggnader ritade, klick pa byggnad -> rod + kort med typ och area; 'Nästa' utan vald byggnad -> felet ovan; med vald byggnad + typ + vaningar -> steg 2; steg 3 saknar byggnadsval och ritar den valda byggnaden; building_lat/building_lon i generate-anropet = vald byggnad (fanga requesten). Samma for 0162 MENJA '6'. Rivningen: steg 2-kartan ritas och val fungerar som fore.
scripts/e2e_prod.py: efter sok klickas testfastighetens byggnad pa kartan i steg 1 (helst via kartans egen valfunktion), sedan typ, vaningar, 'Nästa'. Kor sedan HELA kundflodet (KUNDFLODE=1: Fastighet, Uppgifter, Planritning, Fasad, Handlingar) lokalt mot localhost med samma klickvag som e2e_prod.py (anvand dess URL-flagga om den finns, annars en kopia under output/e2e_354/) for 0160 LAHÄLL 12:9 och 0188 MARUM 8:32 — bada ska na Handlingar med dokumentlistan (minst en rad). 353:s kundflode.py fastnade for att den vantade pa .doc-item direkt efter steg 3 (Fasad-steget kom emellan) — gor inte om det.
Berorda tester med lokal server, -q -rs: test_karta_steg1_354.py, de sex tillatna, test_karta_byggnader_255.py, test_rivning_karta_236.py, test_rivning_karta_238.py, test_rivning_karttext_260.py, test_gra_karta_263.py (om den finns, annars motsvarande 263-test), test_inre_linje_ui_339.py, test_mobilzoom_331.py, test_planritning_rum_ui_316.py, test_rokror_0188_353.py, test_docs_storlek.py. Mal 0 failed; skipped bara redan kanda (visa -rs), nya skip = AVVIKELSE.
Bilder till output/e2e_354/: steg1_fore_sok_iphone.png, steg1_karta_iphone.png (vald byggnad rod + kort), steg1_karta_dator.png, steg1_fel_ingen_byggnad_iphone.png, steg3_iphone.png, rokkanal_badge_iphone.png, rivning_steg2_iphone.png, handlingar_0160.png, handlingar_0188.png. Oppna med Read och beskriv.
Skriv BILDER.
Nyckelord: BILDER.

## EF — avslut
STATUS.md: '## Session 354 (2026-11-01) — Byggnadsval med karta i steg 1' overst, 'Senast uppdaterad: 2026-11-01 (session 354)', under 20000 byte (rotera aldsta till docs/status_arkiv.md vid behov). Commit 'feat(session354): byggnadsval med karta i steg 1' + push main. spegla_docs.py. Servern stoppad. granska.py --session 354 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/354/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
