# Session 453 — Detaljrutan 'Visa detaljer för branschstandard': mobilfotot ersatts av StartKlarts egen ritning (SVG) med samma innehall. Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-08 11:05: 'Vi ska inte lagga upp ett mobilfoto. Rita om sjalv med samma innehall och gor det proffsigt.' Claude har ritat output/utkast_453/skorstenshojd_branschstandard.svg (26701 B inkl. C2PA-metadata, + .png forhandsvisning, generator gen.py) ur docs/regler/skorstenshojd_nvi3000.md, data/regler/skorstenshojd_nvi3000.json och fotot docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg. Max veckograns ar nastan slut: kort session.

Las om den har filen efter varje kontextsammanfattning. Rapportera under SI, SJ, SK, exakt de och inga andra.

## Regler
Som 449 ## Regler (output/spec/449_skorsten_fasad_bransch_rivning_ko.md). data/regler och docs/regler rors INTE (fotot ligger kvar som kalla i docs/regler). Teständringar bara i filerna pa promptens rad och bara bildens sokvag/filtyp. Nekas ett verktyg eller spärras en åtgärd av en hook: STOPP, ingen omvag.

## SI — baslinje och regelgranskning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Las SVG:en. Regelexperten (.claude/agents/regelexpert.md) jamfor VARJE pastaende och matt i SVG:en mot docs/regler/skorstenshojd_nvi3000.md, json-filen och fotot (grundkrav 1,0 m, ±10 %, beslutstradet 2,3 m / 25°, fall 1-3, lathunden 27/34/45° -> 1 200/1 550/2 300 mm, utanfor fasad 10 m / 0,6 m, kallraden) och sparar output/granskning_regel/453.md. Avviker nagot fran kallan: ratta i output/utkast_453/gen.py (generera om med python3) och redovisa; tveksamt: STOPP efter SI med listan. grep i static/ och tests/ efter 'nvi3000_skorstenshojd.jpg'. Skriv BASLINJE.

## SJ — byt bild
Kopiera output/utkast_453/skorstenshojd_branschstandard.svg till static/img/skorstenshojd_branschstandard.svg. Detaljrutan visar den i stallet for fotot (img med alt 'Skorstenens höjd över tak enligt branschstandard (NVI 3000)', width 100 %, height auto, klickbar for att oppnas i full storlek i ny flik). Ta bort static/img/nvi3000_skorstenshojd.jpg ur git (git rm; originalet finns kvar i docs/regler). Texten i rutan (fall 1-3 ur registret) och 'Referens'-raden oforandrade; dubblerar SVG:en texten ar det OK. Nyckelord: svg.

## SK — tester, bilder, avslut
Uppdatera/lagg tester: serverad /static/img/skorstenshojd_branschstandard.svg 200 med image/svg+xml; ingen referens till nvi3000_skorstenshojd.jpg i static/; test_dockerbild_422 omfattar filen. Kor test_hojdreglage_449 + test_dockerbild_422 + test_frontend_kontrakt + test_regelgaranti_434 + nya + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_453/ via riktigt flode (som 450 steg3_dator_utan_1m_detaljer): detaljrutan oppen dator + iPhone. Oppna med Read och beskriv; ar texten i bilden lasbar pa iPhone? Nyckelord: facit.
Commit med STATUS.md i SAMMA commit ('## Session 453 (2026-11-08) — Egen ritning for skorstenshojd' overst, 'Senast uppdaterad: 2026-11-08 (session 453)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 453 --bas <HEAD fran SI, alla 40 tecken> sist; rapporten aven till output/korningar/453/rapport.md. Skriv ordet granska.
