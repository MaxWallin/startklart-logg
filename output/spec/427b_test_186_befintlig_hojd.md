# Session 427 (version b, ersatter 427) — test_handlingar_spinner_kundflode_186 fyller i befintlig-hojden (efter 424). Dagtid pa main. Ingen deploy.

Bakgrund: deploy 426 STOPP i OG: svit 3379 passed, 9 skipped, 1 failed — tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan (rad 61), aven vid omkorning. Sedan 424 ar faltet 'Skorstenens höjd över taket vid skorstenen (m)' tvingande i kundflodet vid befintlig rokkanal, och testet gar igenom flodet med befintlig utan att fylla i det. Fragat till Max 2026-11-06 18:0x: testet fyller i hojden 1,5 m innan Handlingar klickas, inga assert-rader andras. Korningen startas bara efter Max Godkanns i chatten.

Las om den har filen efter varje kontextsammanfattning. Rapportera under OL, OM, ON, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE. Ingen produktkod andras. tests/test_handlingar_spinner_kundflode_186.py far andras (raden 'Tillatna testandringar') BARA genom att fylla i befintlig-hojden 1,5 (samma satt som tests/test_rattning_425.py gor i riktigt flode) fore klicket pa Handlingar; inga assert-rader andras, inga tester tas bort eller skippas. Ovriga befintliga tester andras inte. Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## OL — baslinje och orsak
Krav output/ko/426/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Kor testet med lokal server KUNDFLODE=1 och visa felet (rad 61) och att orsaken ar den spärrade Handlingar-knappen (skarmbild till output/e2e_427/). grep i tests/ efter andra Playwright-tester som i kundflodet valjer befintlig och klickar Handlingar (eldGoToHandlingar, '#eld-btn-handlingar' e.d.) — lista dem; de gick igenom i 426:s svit, men forklara varfor (mockar/invandig). Skriv BASLINJE.

## OM — rattning
Fyll i hojden 1,5 i testet fore Handlingar-klicket. Visa git diff (inga assert-rader andrade). Kor testet tre ganger i rad + tests/test_rattning_425.py + tests/test_befintlig_skorsten_424.py + test_docs_storlek med lokal server: 0 failed, 0 skipped. Nyckelord: Handlingar.

## ON — avslut
Commit med STATUS.md i SAMMA commit ('## Session 427 (2026-11-06) — Test 186 fyller i befintlig-höjden' overst, 'Senast uppdaterad: 2026-11-06 (session 427)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 427 --bas <HEAD fran OL, alla 40 tecken> sist; rapporten aven till output/korningar/427/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
