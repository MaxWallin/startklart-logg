# 567 — Skorstenshojd: ta bort ALLT gammalt (nock + 1,0 m). Enda kalla = NVI 3000-kravet. Bara main, ingen deploy.

Max 2026-11-19 ca 14:30 efter bilden output/korningar/565g/bilder/lahall_sadeltak_utan_genomforing_F-02.png: skorstenen ritas AGAIN med gamla regeln (topp 5,92 = nock 4,92 + 1,00; 'Skorsten över nock 1,00 m', 2,80 over takbelaggning) fast anmarkningen sager 'Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen'. Max: 'Säkerställ att det inte kan hända. Ta bort allt gammalt.' Tidigare forsok: 559/559b (forvalet bort, sparrtest test_skorsten_hojd_559), 562b. Gamla vagen lever kvar via ett uttryckligt varde (t.ex. skorsten_over_nock_m=1.0) i fixtures/skript/API. Max har godkant att allt gammalt tas bort, aven i tester och fixtures.

Regel efter 567: skorstenens topp = lagsta hojd som uppfyller NVI 3000 for den aktuella geometrin (fall 1/fall 2, avstand skorsten-nock, taklutning, verklig skorstensbredd), med samma avrundning som i dag. Enda undantaget: BEFINTLIG skorsten med uppmatt hojd (falt eld-befintlig-hojd-m); da ritas uppmatt hojd och en varning visas om den ar lagre an NVI-kravet. Ingen annan parameter far styra hojden.

## ALX — kartlaggning av allt gammalt
- grep i startklart/, static/, scripts/, tests/, data/ (ej data/regler, ej data/byggr) efter: skorsten_over_nock, over_nock_m, 'nock + 1', 'nock+1', 'NOCK_MARGINAL', '1.0' i narheten av skorstenshojd, 'skorsten_hojd' med standardvarde, gamla konstanter (_SKORSTEN_FOTAVTRYCK_TAK_M, defaultfallet i _takbelaggning_hojd, se backlog 548 forslag 1), reglage/falt i eldstad.js for skorsten over nock. Redovisa ALLA traffar fil:rad med en rad om vad de gor.
- Forklara exakt vilken vag som gav 5,92 i 565g-bilden (fil:rad).

## ALY — ta bort
- Ta bort parametern for skorsten over nock (och alla synonymer) ur generatorerna (fasadritning, planritning, eldstad-regler), API:t (preview/generate: ett inskickat varde ignoreras och loggas en gang som 'ignorerat gammalt falt'), frontend och skript (scripts/bilder_*.py, e2e_prod.py). Ta bort dod kod och konstanter for gamla regeln.
- Hojden beraknas pa ETT stalle (en funktion, t.ex. i rules/nvi3000 eller motsvarande) som alla ritningar och texter anropar. Ingen ritning far berakna egen hojd.
- Fixtures och tester som anger skorsten_over_nock_m eller forvantar nock + 1,0: andra dem till NVI-regeln (forvantat varde fran samma NVI-funktion eller uttryckligt NVI-varde). Redovisa varje andrad fil och rad.

## ALZ — sparr sa det aldrig aterkommer
- Ny fil tests/test_skorsten_bara_nvi_567.py:
  a) kallkodssparr: startklart/ och static/js innehaller inte 'over_nock_m' eller 'nock + 1' (regex, kommentarer inkluderade);
  b) for VARJE fasad-fixture i tests/ (lista dem dynamiskt, bl.a. lahall_sadeltak, lahall med/utan genomforing, pulpettak, platt tak): ritad skorstenstopp = NVI-funktionens krav +-0,05 m, och 'Skorsten över nock' i PDF-texten motsvarar samma varde;
  c) generate-flodet (testklient) med ett inskickat gammalt falt skorsten_over_nock_m=1.0 ger samma topp som utan faltet;
  d) befintlig skorsten med uppmatt hojd ger uppmatt hojd + varning om under kravet.
- test_skorsten_hojd_559 behalls och ska ga igenom.

## AMA — tester, bilder, avslut
- Kor grupperna: tests/test_fasad*.py, tests/test_planritning*.py, tests/test_pil*.py, tests/test_skorsten*.py, tests/test_a_matt_562.py, tests/test_nvi3000_407.py, tests/test_genomforing_410.py, tests/test_pdf_layout_370.py, tests/test_etiketter_overlapp_362.py, tests/test_innervagg*.py samt varje annan andrad testfil. Krav 0 failed. HELA SVITEN KORS INTE.
- Bilder ur riktiga generate-flodets zip, 150 dpi, till output/korningar/567/bilder/: lahall_sadeltak utan genomforing (F-01, F-02), Lahall med genomforing mot och bort fran nock (F-02) + sammanfattning.json (topp, over nock, over takbelaggning, NVI-fall, krav). Inget fall far ha over nock = 1,00 om inte NVI-kravet rakt rakar bli det; redovisa.
- Commit 'Skorstenshojd: bara NVI 3000, gamla regeln borttagen (567)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/567/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
