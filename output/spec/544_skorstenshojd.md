# Session 544 — Skorstenshojd: varningen sager 'uppfyller inte branschstandard' fast ritningen visar 1,06 m over taktackningen och 0,73 m over nock. Max 2026-11-15 16:46 (iPhone, produktion bd3da51). Pa main. Ingen deploy.

Underlag: output/spec/544_max_skarmbild.png (Max skarmbild), docs/regler/skorstenshojd_nvi3000.md, data/regler/skorstenshojd_nvi3000.json. Rapportera under AGM, AGN, AGO, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

Skarmbilden (fasadsteget, Lahall 12:9 Taby, befintlig skorsten, NVI 3000): gul ruta 'Skorstenen uppfyller inte branschstandard (minst 1,0 m over taktackningen)...'; 'Avstand cc skorsten-nock 0,77 m'; fasad B: 'Skorsten over taktackning 1,06 m', 'Skorsten over nock 0,73 m', 'Skorstenens topp 5,65 m', nock 4,92, takfot 2,70, lutning 27 grader, skorsten 0,25 m. ANMARKNINGAR: 'Befintlig skorsten: 1,0 m over taktackningen (uppmatt) ... Uppfyller inte kravet i NVI 3000'.
Regeln (fall 1, cc-avstand < 2,3 m): minst 1,0 m over taktackningen OCH minst 0,4 m over nock. 1,06 >= 1,0 och 0,73 >= 0,4 -> ska vara uppfyllt. Claude raknar: tak vid skorstenens uppstroms kant (0,77 - 0,125 = 0,645 m fran nock) = 4,92 - 0,645 x tan 27 = 4,59 -> 5,65 - 4,59 = 1,06 (ritningen). Tre olika varden (1,0 uppmatt / 1,06 ritat / beslut 'uppfyller inte') maste bli ett.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Inga mejl.
- Tillatna andringar: startklart/rules/ (skorstenshojd-berakningen), startklart/generators/fasadritning.py, static/js/eldstad.js (bara varningen i fasadsteget), cacheversion ?v= (till 20261115b om static andras), ny testfil tests/test_skorstenshojd_544.py. data/regler och docs/regler rors INTE. Faller ett befintligt test: STOPP for den delen och redovisa test + orsak (andra inte testet).
- HELA SVITEN KORS INTE.

## AGM — orsak
Krav output/ko/543/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
Aterskapa fallet lokalt (KUNDFLODE=1-server, API: Lahall 12:9 Taby, befintlig skorsten, varden sa att cc 0,77 m, 27 grader, nock 4,92, takfot 2,70; anvand samma indata som ger skarmbildens tal — redovisa indata). Redovisa i en tabell for VARJE stalle som raknar eller visar hojd over taktackning / over nock / beslut: fil:rad, formel, matpunkt (skorstenens mitt / uppstroms kant / nedstroms kant / anvandarens uppmatta varde), avrundning, jamforelse (>, >=, tolerans) och vardet i fallet. Hitta varfor beslutet blir 'uppfyller inte'.
Nyckelord: orsak.

## AGN — rattning
Om orsaken ar ett rent fel (t.ex. strikt '>' i stallet for '>=', avrundning, flyttal, fel fall, fel varde skickas till beslutet, varningen raknar med annat varde an ritningen): ratta sa att varningen, ANMARKNINGAR och ritningens matt anvander SAMMA varde och samma matpunkt som ritningen redan visar (uppstroms kant), jamforelse >= med 0,005 m marginal for avrundning. Visa i ANMARKNINGAR det beraknade vardet ('1,06 m over taktackningen') i stallet for '1,0 m (uppmatt)' nar vardet ar beraknat; star det verkligen ett uppmatt varde fran anvandaren, skriv det och anvand det konsekvent overallt.
Om orsaken i stallet ar en regeltolkning (vilken matpunkt NVI 3000 avser, eller att ±10 % galler/inte galler): ANDRA INGET i berakningen; redovisa alternativen med tal under Forslag och STOPP efter AGM (Claude fragar Max).
Tester tests/test_skorstenshojd_544.py: skarmbildens fall -> uppfyllt; 0,95 m over taktackning -> inte uppfyllt; 0,35 m over nock -> inte uppfyllt; varningstext, ANMARKNINGAR och ritningens matttext har samma varde. Kor ocksa tests/test_skorsten*.py, tests/test_fasad*.py, tests/test_nvi*.py och tests/test_cacheversion*.py med lokal server (KUNDFLODE=1). 0 failed, inga nya skipped.
Bild: iPhone (390x844) i riktigt flode till fasadsteget med samma fall: output/e2e_544/iphone_fasad.png. Oppna och beskriv varningen.
Commit + push main. STATUS.md '## Session 544 (2026-11-15) — Skorstenshojd: varning och ritning samma varde' overst, under 20000 byte; test_docs_storlek.
Nyckelord: samma varde.

## AGO — avslut
spegla_docs.py. Servern stoppad. granska.py --session 544 --bas <HEAD fran AGM, 40 tecken> sist; rapporten aven till output/korningar/544/rapport.md. Skriv ordet granska.
Nyckelord: granska.
