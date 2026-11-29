# Session 522 — Konstruktionshandling i kundflodet (KUNDFLODE=1): ingen uppladdning, gul paminnelse nar vikt saknas. Max 2026-11-13 (ca 11:00): 'Ta bort kravet pa uppladdad konstruktionshandling direkt efter valet av eldstad' och 'for samtliga eldstader som saknar vikt: gul paminnelse i sista steget att kunden ska bifoga konstruktionshandling till ansokan OM vikten ar mer an 400 kg'. Pa main. Ingen deploy (deploy = Max separat).

Underlag: output/korningar/521/rapport.md (kartlaggning, las hela). Las om den har filen efter varje kontextsammanfattning. Rapportera under ACY, ACZ, ADA, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Montorsflodet (KUNDFLODE=0) och servern (startklart/) oforandrade: regeln for nar konstruktionshandling kravs (resolver.py, produktdata.py, routes/eldstad.py) andras INTE. data/regler (inkl. _sparrar) och docs/regler rors inte.
- Ingen siffra 400 som ny literal i JS: tröskeln tas ur ELD_TUNG_ELDSTAD_KG (satts fran /api/produkter/eldstad/varumarken tung_eldstad_kg). EN 15250-raden i eldstad.js (kanda_forekomster) andras inte.
- Tillatna andringar: static/js/eldstad.js, static/index.html (?v= hojs till 20261113b enligt test_cacheversion_519), nya testfiler tests/test_kh_kundflode_522.py. Tillatna testandringar: inga befintliga. Faller ett befintligt test (t.ex. test_frontend_sektioner, test_frontend_eldstad_behavior): STOPP, redovisa test och orsak.

## ACY — regelexpert och andring
Krav output/ko/521/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Forst: lat underagenten regelexpert (.claude/agents/regelexpert.md) granska den nya kundtexten nedan och att den bara upprepar befintlig troskel; spara output/granskning_regel/522.md. Underkand: STOPP fore kodandring.
Andringar (bara nar _KUNDFLODE === true):
1. eldUpdateKonstruktionshandling: tidig retur som doljer #eld-konstruktionshandling-sec. Montorslaget exakt som i dag.
2. Sista steget, grenen kring #eld-banner-konstruktion (eldstad.js ca 2124-2140): befintliga tre texter oforandrade nar hasKonstruktion. NY gren: om !hasKonstruktion och resolveBody.vikt_kg == null och rokkanal inte utanpaliggande -> visa bannern (samma gula stil #b45309) med texten 'Om eldstaden väger mer än ' + ELD_TUNG_ELDSTAD_KG + ' kg måste du bifoga en konstruktionshandling till din ansökan till kommunen.' (unicode-escapes i koden; heltal utan decimal).
3. _eldRenderObservera: knappen 'Ladda upp konstruktionshandling' (saknade-nyckel konstruktionshandling) visas inte i kundflodet; varningstexten fran servern star kvar.
Hoj ?v= i index.html till 20261113b (alla).
Ny tests/test_kh_kundflode_522.py: (a) Playwright KUNDFLODE=1: tung eldstad (vikt 450) och utanpaliggande -> #eld-konstruktionshandling-sec dold; (b) KUNDFLODE=0: samma fall -> synlig (montor oforandrat); (c) KUNDFLODE=1 eldstad utan vikt (manuell, tomt viktfalt) genom riktigt flode till sista steget -> bannern synlig med exakt ny text (stavning a/o/a kontrolleras), farg #b45309; (d) KUNDFLODE=1 eldstad med vikt 120 -> ingen banner; (e) KUNDFLODE=1 tung -> ingen uppladdningsknapp for konstruktionshandling i Observera. Mocka unpkg/OSM via page.route som test_steg4_rader_414. Kor test_kh_kundflode_522, test_frontend_sektioner, test_frontend_kontrakt, test_frontend_eldstad_behavior, test_kh_en15250_201, test_eldstad_bristlista, test_cacheversion_519, test_docs_storlek (KUNDFLODE=1 och standard dar filen kraver). 0 failed, inga nya skipped.
Bilder: skarmbild av sista steget (iphone och dator) for fall (c) till output/e2e_522/ via riktigt flode; oppna och beskriv.
Nyckelord: ELD_TUNG_ELDSTAD_KG.

## ACZ — dokument
STATUS.md '## Session 522 (2026-11-13) — Konstruktionshandling i kundflodet' overst, 'Senast uppdaterad: 2026-11-13 (session 522)', under 20000 byte; test_docs_storlek. Notera i STATUS: 400 kg ar en kodkonstant (produktdata.TUNG_ELDSTAD_KG) utan kalla i data/regler.
Nyckelord: STATUS.

## ADA — avslut
Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 522 --bas <HEAD fran ACY, 40 tecken> sist; rapporten aven till output/korningar/522/rapport.md. Skriv ordet granska.
Nyckelord: granska.
