# 562c — A-matt: sista rattningar efter granskning av 562b. Bara main, ingen deploy.

Claude granskade 562b 2026-11-18 23:35 (output/korningar/562b/, SAMLAT: OK, AVBRUTEN 21:57Z efter rapporten 'processen finns inte'). Bilderna lasta av Claude: skorstenshojden ar nu NVI (mot nock fall 1: 1,00 over taktackning, topp 5,81; bort fran nock fall 2: 1,20 over taktackning, topp 4,51), A-mattet i vaggytan, rokkanal-etikett lasbar, zip-planritning A-01 med 'A-mått 1,50 m'. Kvar:

1. lahall_med_amatt_1_5_bort_fran_nock_F-02.png, Not 1: '... och taklutning 0° (över 25°) ...' — ska vara 27°. Gradtalet '27°' i takfaltet saknas ocksa i den bilden (finns utan genomforing).
2. planritning_med_amatt_*.png: teckenforklaringens ruta overlappar byggnadens ytterlinje (ovre hogra hornet). Rutan ska ligga helt utanfor byggnaden och inte overlappa nagot.
3. 562b-rapportens HEAD-avsnitt sager 'fore denna commit' — oklart om 562b ar committad och pushad.

## AJU — git-lage
- git status, git log --oneline -3, git rev-parse origin/main. Ar 562b:s andringar ocommittade: commit 'A-matt rattningar (562b)' och push. Redovisa.

## AJV — taklutning i Not 1 och vinkelmarkering
- Hitta varfor lutningen blir 0 i Not 1 (och vinkelbagen saknas) nar genomforing anges (fil:rad). Ratta sa att samma lutning som anvandaren angett anvands i alla texter och i vinkelmarkeringen.
- Test i tests/test_a_matt_562.py: med genomforing (mot och bort fran nock) innehaller fasadens PDF-text '27°' i Not 1 / anmarkningar och aldrig 'taklutning 0°'.

## AJW — teckenforklaring planritning
- Placera teckenforklaringen utanfor byggnadens kontur (t.ex. under ritningen till vanster om namnrutan eller ovanfor ritningsytan) sa att den inte overlappar byggnad, mattpilar, norrpil eller namnruta. Galler aven utan genomforing.
- Test: teckenforklaringens bbox overlappar inte byggnadens bbox (matplotlib-koordinater eller pymupdf-rektanglar).

## AJX — bilder, tester, avslut
- Samma tre fall som 562b AJT ur riktiga generate-flodets zip (fasad blad 1 och 2 + planritning, 150 dpi) till output/korningar/562c/bilder/ + sammanfattning.json (nvi_fall, topp, over taktackning, over/under nock, lutning i Not-texten).
- Kor test_a_matt_562, test_skorsten_hojd_559, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537 och fasadfilerna fran 562b AJT. HELA SVITEN KORS INTE.
- Commit och push pa main, kontrollera att origin/main = lokal HEAD EFTER push och skriv det. Rapport output/korningar/562c/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
