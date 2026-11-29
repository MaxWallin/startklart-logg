# 580 — Rattningar efter 577 (genomforing i tak som eget steg). Main, ingen deploy.

Bakgrund: Claude last 577:s bilder (output/korningar/577/bilder/, iPhone 375x812). Fynd:
1. Stegmataren visar '5' bade for Fasad och Handlingar - ska vara 5 och 6 (nar fasadsteget finns; annars 5).
2. Sidan ar bredare an 375 px: stegmataren (6 steg) och kanvasen i genomforingssteget sticker ut till hoger (horisontell rullning, 'Handlingar' och byggnaden klipps).
3. Genomforingskanvasen (eld-canvas-g) ar inzoomad sa att byggnaden klipps; saknar norrpil och skalstock som eld-canvas har.
4. Valt Ja/Nej syns svagt (ljus bakgrund + kant). Spec 577: fylld bakgrund + bock.
5. Gummibandslinjen (streckad fran eldstad till genomforing) syns inte tydligt i bild 2.
6. Hjalptexten 'Dra genomforingsmarkoren...' visas aven i Ja-laget.

## APN — andringar
- git status, git log --oneline -3 (main 18eb61a eller senare).
- 1: ratta dotetiketterna i eldStegmatareSynka (static/js/wizard.js) sa numren loper 1..n utan dubbletter i alla lagen (kundflode med/utan fasad, icke-kundflode).
- 2: stegmataren och alla kanvaser far max-width:100%; ingen horisontell rullning vid 375 px (document.documentElement.scrollWidth <= 375). Stegmataren far krympa (mindre text/avstand eller kortare etiketter) men alla 6 etiketter ska synas hela.
- 3: eld-canvas-g visar hela byggnaden som eld-canvas (samma skalning/zoomlogik som innan zoom), med norrpil och skalstock. Ingen inzoomning i genomforingssteget.
- 4: valt alternativ: fylld bakgrund i primarfarg, vit text, bock fore texten; ovalt: vit med kant. Samma for bada knapparna. Fortfarande min 48 px, nowrap.
- 5: gummibandslinjen ritas streckad, minst 2 px, i samma farg som genomforingsmarkoren, fran eldstadens mitt till genomforingens mitt, ovanpa byggnaden.
- 6: hjalptexten och A-matt-raden visas bara i Nej-laget.
- Hoj ?v= till 20261121c for andrade js/css i static/index.html.
- Inget annat andras (NVI, ritningar, PDF, kommunprofiler, backend).

## APO — tester, bilder, avslut
- Utoka tests/test_genomforing_steg_577.py med: h) dotetiketterna ar unika och i foljd; i) scrollWidth <= 375 i steg 3 och genomforingssteget vid 375x812; j) valt alternativ har annan bakgrundsfarg an ovalt och innehaller bock; k) hjalptexten dold i Ja-laget.
- Kor tests/test_genomforing_steg_577.py, test_cacheversion_519, test_a_matt_562, test_genomforing_410, test_steg4_rader_414, test_kommunprofil_572 och alla filer under tests/ som innehaller 'eldStegmatareSynka' eller 'eldWizStep' (grep -l). HELA SVITEN KORS INTE. Befintliga tester som faller pa grund av nya numreringen: andra inte, redovisa och STOPP for den delen.
- Skarmbilder 375x812, deviceScaleFactor 2, full sida, till output/korningar/580/bilder/: 1) steg 3; 2) genomforingssteget Ja; 3) Nej 1,5 m mot nordost. Oppna med Read och beskriv (ingen horisontell rullning, hela byggnaden, numren).
- Commit 'Genomforingssteget: numrering, bredd, valt lage, gummiband (580)' och push pa main. Rapport output/korningar/580/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
