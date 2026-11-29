# Session 366 — Kartlaggning (ingen andring): pilar till innervagg, pil = rad, steg 3 pa dator, planritningens rester, natt-grenar. Dagtid pa main. Ingen deploy, ingen kodandring.

Underlag: session 365 (output/korningar/365/rapport.md, bilder i output/e2e_prod_365/extra/ och presentation/). Max 2026-11-03: punkt 1 Godkanns, materialfragan (brannbart) behalls, radering av grenarna natt/2026-10-27..29 Godkanns (gors i byggsessionen, inte har).

Punkter som ska byggas i 367 och framat:
1. Max Godkanns: nar innervagg framfor/bakom/vanster/hoger ar vald gar avstandspilen at det hallet till INNERVAGGEN (inte genom den till ytterväggen). Skarm (steg 3) och planritningens PDF.
2. Pilen och raden 'Yttervägg inom 1 m: ...' ska visa samma varde. 365: pilar '0,0 m'/'0,0 m' men raden 'bakom 5 cm; vänster 28 cm' (steg3_dra_iphone.png); pil '0,6 m' men raden 'bakom 66 cm' (0,66 ska bli 0,7 om det ar samma matning). Hitta orsaken: hornpunkt vs sidomitt (_eldSnapRektTillInre, tva_narmasta_m, eldTvaNarmastaVaggar, eldStralavstand/_eldByggKandText), avrundning nedat eller olika vaggar.
3. Steg 3 pa dator (1440x900, deviceScaleFactor 2, pres_steg3_placering.png): flamman ritas bredvid eldstadens orange markering i stallet for ovanpa, bokstaven A star mitt i huset langt fran omradet, omradet syns knappt. iPhone 390x844 ar ratt. Hitta orsaken (skala, viewBox, devicePixelRatio, mobilzoom-lage, CSS for etiketter).
4. Planritningens PDF: rumsnamnet ritas over ytterväggen vid notch (0160 LAHÄLL 12:9 nara vastra vaggen); en vald innervagg som klipps helt syns inte; etiketten '0,6 m' ligger over pilens start och eldstaden (pres_planritning.png).
5. Grenar natt/2026-10-27, natt/2026-10-28, natt/2026-10-29: finns de lokalt och pa origin, ar de helt ihopslagna i main (git branch --merged main, git log main..<gren>).

Denna session kartlagger bara. Las om den har filen efter varje kontextsammanfattning. Rapportera under FW, FX, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och output/korningar/365/rapport.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/366_kartlaggning_resultat.md. Bilder far tas mot LOKAL server (bash scripts/k.sh bash scripts/server.sh start|stop) med egna hjalpskript under output/kartlaggning_366/; oppna dem med Read och beskriv allt, aven det som ser fel ut. Inga tester behover koras, hela sviten kors inte. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Ingen gren raderas. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## FW — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa, ska vara 6f8be85 eller senare). Baslinje enligt CLAUDE.md. For VARJE punkt 1-5, med grep och lasning (visa kommandona):
- filer och funktioner i static/ (index.html, js/*.js, css) och startklart/ (routes, rules/placering_zoner.py, planritning_inomhus.py, handlingstexter) som beror punkten (fil:rad, funktionsnamn);
- orsaken (punkt 2, 3, 4) med siffror: kor berakningen for 365:s placeringar (se steg3_*_info.txt) och visa vardena fran JS-logiken och Python-logiken sida vid sida; for punkt 3 bilder dator 1440x900 dsf 2 och 1280x900 dsf 1 samt iPhone mot lokal server;
- testfiler i tests/ som lasar nuvarande beteende (grep efter funktionsnamnen, 'Yttervägg inom 1 m', pil-texter, tva_narmasta_m, innervagg-falt), typ: (a) fyller/klickar UI, (b) kontrollerar varde/text/synlighet, (c) beror inte. Kom ihag test_frontend_kontrakt.py;
- for punkt 5: git branch -a, git branch --merged main, git log --oneline main..<gren> for varje gren.
Skriv resultatet till output/spec/366_kartlaggning_resultat.md: en tabell per punkt (fil | rad | typ a/b/c | vad som maste andras), orsaken per punkt i klartext, sedan forslag pa byggsessioner om hogst 5 beteckningar vardera med beroenden och ordning, och per session exakt rad 'Tillatna testandringar: <filer, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## FX — avslut
STATUS.md: '## Session 366 (2026-11-03) — Kartläggning: pilar, steg 3 på dator, planritningens rester' overst, 'Senast uppdaterad: 2026-11-03 (session 366)', under 20000 byte (rotera aldsta sessionen till docs/status_arkiv.md vid behov), test_docs_storlek passerar. Commit 'docs(session366): kartlaggning pilar och steg 3' + push main. spegla_docs.py. bash scripts/server.sh status (stoppad). granska.py --session 366 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/366/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
