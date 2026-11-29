# Session 445 — Rattning: rivningens avgiftsmening tillbaka (togs bort av misstag i 443). Dagtid pa main. Ingen deploy.

Bakgrund: deploy 441 stoppade (ratt) i sviten pa tests/test_rivning_avgift_228.py::test_rivning_js_har_tre_avgiftsmeningar: 'Avgift tas ut enligt kommunens taxa.' ska finnas 3 ganger i static/js/rivning.js men finns 0 ganger efter 443. Max beslut 2026-10-20 (224-forslagen inkl. avgiftstexten) galler fortfarande; 2026-11-07 09:30 tog Max bort BARA 'Handlaggningstid ... 4 veckor' och 'giltigt i 2 ar'. Meningen om avgift ska alltsa tillbaka. Testet ANDRAS INTE.

Las om den har filen efter varje kontextsammanfattning. Rapportera under QZ, RA, RB, exakt de och inga andra.

## Regler
Som 443 ## Regler (las output/spec/443_rivning_bedomning_ui.md), men inga testandringar alls. Ror bara static/js/rivning.js (och static/index.html om texten bor dar). Inga handlaggningstider eller giltighetstider tillbaka. Inga regeltexter (lagrum, paragrafer) i JS (regelsparren). HELA SVITEN KORS INTE. Nekas ett verktyg: STOPP.

## QZ — baslinje och kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 53a0301 eller senare). Baslinje. Visa de tre stallen dar meningen fanns: git show 368fe6f^:static/js/rivning.js | grep -n 'Avgift tas ut' (och vid behov 53a0301^). Las tests/test_rivning_avgift_228.py (alla tester i filen) och visa exakt vad de kraver. grep i tests/ efter 'Avgift tas ut' och 'kommunens taxa'. Skriv BASLINJE.

## RA — rattning
Lagg tillbaka 'Avgift tas ut enligt kommunens taxa.' i de nasta-steg-texter (raden under bedomningsrutan) som motsvarar de tre gamla stallena, for de fall dar kunden ska lamna in nagot (rivningslov, rivningsanmalan, och det tredje fall som 368fe6f^ visar; finns inte motsvarande fall langre: lagg den i den text som ligger narmast och redovisa). Inte i 'Ingen ansokan kravs' eller 'Kontakta kommunen'. Nyckelord: avgift.

## RB — prov och avslut
Kor tests/test_rivning_avgift_228.py, tests/test_rivning_ui_439.py, tests/test_rivning_bedomning_227.py, tests/test_rivning_default_223.py, tests/test_rivning_lagrum_436.py, tests/test_regelgaranti_434.py, tests/test_frontend_kontrakt.py, test_docs_storlek med lokal server: 0 failed, 0 skipped. grep efter fler tester som laser rivning.js-texter (grep 'rivning.js' i tests/) och kor dem. Bild via riktigt flode (output/e2e_445/): 60 kvm utanfor och inom plan, dator; oppna med Read och beskriv. Commit med STATUS.md i SAMMA commit ('## Session 445 (2026-11-07) — Rivningens avgiftsmening tillbaka' overst, 'Senast uppdaterad: 2026-11-07 (session 445)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 445 --bas <HEAD fran QZ> sist; rapporten aven till output/korningar/445/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
