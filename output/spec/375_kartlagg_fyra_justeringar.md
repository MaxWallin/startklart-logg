# Session 375 — Kartlaggning (ingen andring): Max fyra justeringar i eldstadsflodet 2026-11-03. Dagtid pa main. Ingen deploy, ingen kodandring.

Max 2026-11-03 (byggs i 376 och framat):
1. Pa eldstadens forstasida ('processoversikten', stegen som visas innan kunden borjar) syns fyra steg; steget Fasadritning saknas. Lagg till det (samma ordning som flodet: Fastighet, Uppgifter, Planritning, Fasad(ritning), Handlingar).
2. Steget 'Uppgifter' (steg 2): sektionen 'Fastighet' tas bort — den tillfor inget och ar ett spar fran tidigare versioner.
3. Steget Planritning (steg 3): bokstaven 'A' i det markerade omradet tas bort; texterna refererar till 'det markerade området' (t.ex. 'Finns det en innervägg inom det markerade området?').
4. Steg 3 pa dator: samma inzoomning som pa iPhone (mobilzoom 331: klick pa eldstaden/omradet zoomar in, 'Zooma ut'); det ar for smatt pa datorn.

Las om den har filen efter varje kontextsammanfattning. Rapportera under HA, HB, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. INGEN fil andras utom STATUS.md, docs/status_arkiv.md (rotation) och output/spec/375_kartlaggning_resultat.md. Bilder far tas mot LOKAL server (bash scripts/k.sh bash scripts/server.sh start|stop) med hjalpskript under output/kartlaggning_375/; oppna dem med Read. Inga tester behover koras, hela sviten kors inte. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## HA — kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Bilder (lokal server, KUNDFLODE som i produktion): forstasidan for eldstad (dator 1280x900 + iPhone 390x844), steg 2 Uppgifter (hela sidan), steg 3 med eldstaden placerad (dator 1440x900 och iPhone) — beskriv vad som syns. For VARJE punkt 1-4, med grep och lasning (visa kommandona):
- filer och funktioner i static/ (index.html, js/*.js, css) och startklart/ (routes, generators/planritning_inomhus.py, handlingstexter, guide) som beror punkten (fil:rad, funktionsnamn). Punkt 2: vad sektionen 'Fastighet' innehaller, vilka falt den skickar (fd.append / routes) och om nagot av det anvands i handlingar, mejl, guide eller kommunkrav — det far inte forsvinna nagot som behovs; visa var samma uppgift redan finns (steg 1). Punkt 3: alla stallen dar 'A'/'område A' finns i UI, i planritningens PDF och i handlingstexter. Punkt 4: hur mobilzoomen (331) ar villkorad till mobil (_eldMobil, media query) och vad som kravs for dator.
- testfiler i tests/ som lasar nuvarande beteende (grep efter id, klasser, texter 'område A', 'eld-zbl', stegtexter pa forstasidan, sektionen Fastighet i steg 2, _eldMobil, 'Zooma ut'), typ: (a) fyller/klickar UI som flyttas eller forsvinner, (b) kontrollerar text/synlighet/antal, (c) beror inte. Kom ihag test_frontend_kontrakt.py och scripts/e2e_prod.py (falt_steg2).
Skriv resultatet till output/spec/375_kartlaggning_resultat.md: tabell per punkt (fil | rad | typ a/b/c | vad som maste andras), forslag pa byggsessioner om hogst 5 beteckningar vardera med ordning, och per session exakt rad 'Tillatna testandringar: <filer, kommaseparerade>'. Skriv KARTLAGGNING.
Nyckelord: KARTLAGGNING.

## HB — avslut
STATUS.md: '## Session 375 (2026-11-03) — Kartläggning: fyra justeringar i eldstadsflödet' overst, 'Senast uppdaterad: 2026-11-03 (session 375)', under 20000 byte (rotera aldsta sessionen vid behov), test_docs_storlek passerar. Commit 'docs(session375): kartlaggning fyra justeringar' + push main. spegla_docs.py. Server stoppad. granska.py --session 375 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/375/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
