# Session 532 — Innervagg: 'vanster/hoger' sett framifran + vaderstreck pa planritningen. Max B-sidnamn 2026-11-14 12:00: alternativ 1 ('Vanster/Hoger raknas som nar man star framfor eldstaden och tittar pa den. Pa ritningen anges dessutom vaderstreck, t.ex. Innervagg 0,60 m norr om eldstaden.'). Pa main. Ingen deploy.

Underlag: output/korningar/530/rapport.md (tabellen over riktningar: i dag hoger = eldstadens egen hoger, t.ex. rg 180: hoger = soder) och output/korningar/531/rapport.md. Las om den har filen efter varje kontextsammanfattning. Rapportera under AEJ, AEK, AEL, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler, docs/regler, hooken och .claude/ rors inte. Brandregler och 1 m-zonen oforandrade.
- Tillatna andringar: static/js/eldstad.js (eldSidesVec, _ELD_SIDO_NAMN och texter), static/index.html (?v= hojs enligt test_cacheversion_519), startklart/rules/placering_zoner.py (riktning_vektorer och sidtext), startklart/generators/planritning_inomhus.py (textraden under ritningen), ny tests/test_sidnamn_532.py. Befintliga tester som hardkodar den GAMLA betydelsen av hoger/vanster far andras (Max beslut) — varje andrat test redovisas med fil, rad, fore/efter. Andra befintliga tester andras inte; faller nagot annat: STOPP.
- HELA SVITEN KORS INTE.

## AEJ — andring
Krav output/ko/531/KLAR eller AVBRUTEN. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
1. Ny betydelse, samma i JS och Python: 'framfor' = luckans riktning, 'bakom' = motsatt, 'vanster'/'hoger' = vanster/hoger for en person som star framfor eldstaden och tittar pa den. Exempel rg 180 (lucka oster): vanster = soder, hoger = norr. rg 0 (lucka vaster): vanster = norr, hoger = soder. Bara vanster/hoger byter plats; framfor/bakom oforandrade.
2. Steg 3: under fragan 'At vilket hall?' en kort hjalptext 'Vänster och höger räknas när du står framför eldstaden och tittar på den.' Knapparna oforandrade i ovrigt.
3. Planritningen: textraden under ritningen blir per vald sida 'Innervägg <avstand> m <väderstreck> om eldstaden (<sida> sett framifrån).' t.ex. 'Innervägg 0,60 m norr om eldstaden (höger sett framifrån).' Vaderstreck ur sidans varldsvektor: narmaste av norr/oster/soder/vaster (vid exakt diagonal: tva vaderstreck, t.ex. 'nordost'). Saknas avstand: '< 1 m'. Flera sidor: en rad per sida.
Ny tests/test_sidnamn_532.py: (a) rg 0/90/180/270: vanster/hoger-vektorerna enligt punkt 1, lika i JS (Playwright evaluate eldSidesVec) och Python; (b) exempel_530-indata med sida 'hoger' 0,60 -> innervaggen norr om eldstaden och PDF-text 'Innervägg 0,60 m norr om eldstaden (höger sett framifrån).'; (c) hjalptexten syns i steg 3 (KUNDFLODE=1 iphone). Kor test_sidnamn_532, test_pil_etikett_531, test_innervagg_knappar_528b, test_innervagg_matt_528, tests/test_plan*.py, tests/test_placering*.py, test_frontend_sektioner, test_frontend_kontrakt, test_frontend_eldstad_behavior, test_cacheversion_519, test_docs_storlek. 0 failed, inga nya skipped.
Bild: exempel_530-indata med sida 'hoger' 0,60 m till output/exempel_532/Planritning_exempel_innervagg_Lahall_12_9.pdf + PNG (samma generatorvag som output/exempel_530/bild.py). Oppna och beskriv: varje pil med etikett, textraden.
Nyckelord: sett framifrån.

## AEK — dokument
STATUS.md '## Session 532 (2026-11-14) — Innervagg: sidnamn sett framifran + vaderstreck' overst, 'Senast uppdaterad: 2026-11-14 (session 532)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## AEL — avslut
Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 532 --bas <HEAD fran AEJ, 40 tecken> sist; rapporten aven till output/korningar/532/rapport.md. Skriv ordet granska.
Nyckelord: granska.
