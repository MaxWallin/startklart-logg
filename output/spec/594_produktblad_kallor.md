# 594 — Produktblad steg 1b: hitta tillverkarnas produktblad (eldstad + skorsten) och matcha filer mot modeller. Inget mot Neon. Ingen deploy.

Dagsession 2026-11-22. Max: 'Fortsatt leta efter produktblad.' 592 (e5321be) hittade 0 produktblad: contura_produktblad gav 404, schiedel_produktblad-filtret 0 traffar; 131 monteringsanvisningar finns i output/produktinfo/. Gren main. Ingen deploy, inga mejl, inget mot produktionen eller VPS. MOT NEON INGENTING. data/regler, docs/regler, data/byggr och startklart/data/kommuner rors inte. Natverk: bara GET mot tillverkarnas publika webbplatser (robots.txt, minst 1 s mellan anrop, katalog.py:s User-Agent). Startar efter deploy 593.

## ARE — Hitta kallor
1. git status ren, git pull --ff-only. Las katalog.py (_KALLOR, hamta_anvisningar, hamta_produktblad) och scripts/skorda_produktinfo.py.
2. Lista tillverkarna som finns i registret ur lokala kallor (katalog.py _KALLOR, startklart/rules/produktdata.py, lokala DoP-filer/listor i repo eller output/; ALDRIG Neon). Redovisa listan.
3. For varje tillverkare: hitta pa tillverkarens webbplats var produktblad/produktdatablad/broschyrblad/'Product sheet'/'Datablad'/'Teknisk data'-PDF:er ligger (startsida -> produktsida -> nedladdningar). Rakna produktsidans PDF-lankar och klassa dem pa lanktext/filnamn: produktblad, monteringsanvisning, bruksanvisning, DoP, ovrigt. Redovisa per tillverkare: URL-monster, antal per klass, 1 exempel-URL per klass.
4. Ratta contura_produktblad (riktig URL eller produktsidornas lankar) och schiedel_produktblad (ratt filter). Lagg till kallor for ovriga tillverkare dar produktblad finns publikt. Klassningen ska skilja produktblad fran bruksanvisning och DoP.

## ARF — Skorda och matcha
1. Kor scripts/skorda_produktinfo.py bara for doktyp produktblad (monteringsanvisningar finns redan; ladda inte ner filer med samma sha256 igen). Tak: 300 filer och 300 MB for denna korning; nas taket: STOPP for resten, redovisa.
2. Modellmatchning utan Neon: bygg data/produkt_modeller_lokal.json (tillverkare, modell, typ) ur samma lokala kallor som ARE 2 och matcha manifestets filer (produktblad + de 131 monteringsanvisningarna) pa normaliserat modellnamn i filnamn/lanktext/forsta sidans rubrik. Redovisa matchningsgrad per tillverkare och 10 stickprov (fil -> modell, ratt/fel efter att ha last forsta sidan).
3. Tester tests/test_produktblad_kallor_594.py (mockat natverk): klassning produktblad vs bruksanvisning vs DoP pa 6 lanktexter, matchning pa 5 filnamn.

## ARG — Avslut
output/produktinfo/ committas inte; manifest.json kopieras till output/korningar/594/manifest.json. Kor tests/test_katalog.py, tests/test_skorda_produktinfo_592.py och den nya filen. Commit 'Produktblad: kallor + lokal modellmatchning (594)' + push main. granska.py --session 594 --bas <HEAD fore>. Rapport output/korningar/594/rapport.md: ARE-ARF, tabell per tillverkare (produktblad / monteringsanvisning / matchade modeller), stickprov, forslag till steg 2 sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
