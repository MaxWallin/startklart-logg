# Session 529b — Skorstensbredd ur data + justerbar i fasadsteget + tydliga 'Justera ...'-rubriker. Max B-bredd 2026-11-14 08:15: 'Riktigt matt dar det finns, annars visa ett standardmatt som anvandaren kan justera likt ovriga matt som anvandaren kan justera. Overvag att fortydliga vad anvandaren kan justera, t.ex. Justera skorsten, Justera tak.' Pa main. Ingen deploy.

Underlag: output/korningar/527/rapport.md och output/kartlaggning_527/rapport_matt.md + matt.csv (las hela), output/korningar/526/rapport.md. Las om den har filen efter varje kontextsammanfattning. Rapportera under ADS, ADT, ADU, ADV, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler (inkl. _sparrar), docs/regler, data/byggr, hooken och .claude/ rors inte. Kommunkrav och brandregler andras inte.
- Neon: bara SELECT, utom ADT --apply som kors ENDAST om filen output/ko/529b/DEPLOY_GODKAND finns. Saknas den: bara --dry-run, redovisa.
- Tillatna andringar: startklart/generators/fasadritning.py, startklart/ (resolver/routes/produkter) for att fora yttermattet och anvandarens justerade bredd till generatorn, static/js/ + static/css/ (hoj ?v= i index.html enligt test_cacheversion_519), scripts/yttermatt_529.py, nya testfiler tests/test_skorsten_bredd_529.py. Inga befintliga tester andras, tas bort eller skippas, utom tests/test_fasad_bredd_526.py (fran session 526, ej deployad) som far anpassas. Faller annat befintligt test: STOPP, redovisa.
- HELA SVITEN KORS INTE.

## ADS — kod
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Krav: output/ko/528/KLAR. (529 avvisades av kon 08:56: forsta raden saknade Deploy; ingen kod korts.)
1. Bredd per modell: specs-nycklar yttermatt_form ('rund'/'rektangular'), yttermatt_bredd_m, yttermatt_djup_m, kalla_falt.yttermatt_bredd_m (utgivare, dokument, sida, citat). Resolvern/fasad-API:t skickar yttermatt_bredd_m nar den finns.
2. Fasadritningen: ALLA direktreferenser till _SKORSTEN_BREDD_M i ritfunktionerna ersatts med _skorsten_bredd_matt_m(d) sa att kontur och mattext alltid stammer. Prioritet: anvandarens justerade bredd > produktens yttermatt > standardmatt. Standardmatt = ny konstant SKORSTEN_BREDD_STANDARD_M = 0.25 (typiskt for isolerad stalskorsten enligt de tva kallorna 0,224/0,265 m); 0.5-literalen tas bort.
3. Fasadsteget (bada floden): skorstenens bredd visas och kan justeras med samma kontroll som ovriga justerbara matt i fasadsteget (anvand befintlig komponent; finns - / + dar: samma steg som det befintliga, annars 0,01 m). Startvarde = produktens yttermatt eller standardmatt; vid standardmatt texten 'Standardmått – justera till verkligt mått'. Varde skickas till servern och ritas.
4. Rubriker: kartlagg alla justerbara varden i fasadsteget (och steg 3 planen). Gruppera under tydliga rubriker 'Justera skorsten' (hojd over nock/tak, bredd, avstand) och 'Justera tak' (taklutning, takfot, nock, takform) — bara rubriker/gruppering, inga befintliga etiketter tas bort; tester som letar etiketttext ska fortsatt hitta dem. Lista fore/efter i rapporten.
Ny tests/test_skorsten_bredd_529.py: (a) NVI 3000 med yttermatt 0,224 -> kontur och mattext '0,22 m' i bada bladen; (b) modell utan yttermatt -> 0,25 m + 'Standardmått'-text i UI; (c) anvandaren justerar till 0,40 -> ritningen visar 0,40 och konturen ar 0,40 bred; (d) rubrikerna 'Justera skorsten' och 'Justera tak' syns (Playwright KUNDFLODE=1 iphone + dator, mocka unpkg/OSM som test_steg4_rader_414); (e) inga textkrockar. Kor test_skorsten_bredd_529, test_fasad_bredd_526, tests/test_fasad*.py, tests/test_skorsten*.py (utan server), test_frontend_sektioner, test_frontend_kontrakt, test_cacheversion_519, test_docs_storlek. 0 failed, inga nya skipped.
Bilder: fasadsteget (iphone + dator) och fasad-PDF blad 1+2 for Lahall 12:9 med NVI 3000 till output/e2e_529/. Oppna och beskriv.
Nyckelord: Justera skorsten.

## ADT — data
scripts/yttermatt_529.py med --dry-run (default) och --apply --bekrafta 2: skriver bara specs-nycklarna for exakt tva rader: NVI 3000 (0,224 rund, RISEFR 120-0264 s.2) och NVI 2000 T450 Combi (0,265 rund, RISEFR 120-0232 s.2), med citat ur matt.csv. fore.json/efter.json + --aterstall till output/korningar/529b/. --apply bara om output/ko/529b/DEPLOY_GODKAND finns. Diff efter: bara specs for de 2 id:na.
Nyckelord: yttermatt_bredd_m.

## ADU — dokument
STATUS.md '## Session 529 (2026-11-14) — Skorstensbredd ur data, justerbar, Justera-rubriker' overst, 'Senast uppdaterad: 2026-11-14 (session 529)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## ADV — avslut
Commit + push main. spegla_docs.py. granska.py --session 529b --bas <HEAD fran ADS, 40 tecken> sist; rapporten aven till output/korningar/529b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
