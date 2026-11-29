# 559 — Skorstenshojd: bort med gamla regeln 'nock + 1,0 m'. Ingen deploy.

Max 2026-11-18: 'Dubbelkolla skorstenshojden. Den ar for hog. Det ser ut att vara den gamla hojden/regeln med en meter over nock. Se till att det inte hander igen.'

Fynd (Claude, bilder output/korningar/556/bilder/lahall_sadeltak_F-01/F-02.png): Lahall 12:9, sadeltak 27 grader, nock 4,92, takfot 2,70, cc skorsten-nock 3,66 m = fall 2 (krav 1,2 m over taktackningen). Ritningen visar 'Skorstenens topp 5,92 m' = nock + 1,00 och 'Skorsten over takbelaggning 2,80 m'. Ratt: taktackningens hojd vid skorstenen (matpunkt enligt 548, verklig bredd) + max(1,0; 2,3 x tan(lutning)) = ca 4,3 m.

Regel (enda kallan): docs/regler + data/regler for NVI 3000 (beslutstradet fall 1/2/3, matpunkt verklig bredd fran 548). Regelfilerna rors inte.

## AIP — kartlaggning (ingen andring)
- grep -rn i startklart/, static/ och scripts/ efter: over_nock, ovan_nock, nock + 1, 1.0 och 1,0 i narheten av skorsten, SKORSTEN_*HOJD*, default/forval for skorstenshojd, reglaget 'Skorsten over nock'.
- Ta reda pa exakt varfor 556:s bilder fick 5,92: vilket skript/test ritade dem, vilka parametrar, och vilken kodvag som satter mynningshojden.
- Kontrollera samma kodvag i riktiga flodet (routes/eldstad.py -> fasad) och i frontend (forval i steg 3/Justera skorsten).
- git diff f464df3 main pa de berorda filerna: finns felet aven i produktion (f464df3)? Svara ja/nej med fil:rad. Inget anrop mot produktionen.
- Skriv resultatet till output/korningar/559/kartlaggning.md.

## AIQ — rattning
- Forvald mynningshojd = NVI-kravets minsta hojd enligt beslutstradet, matt fran taktackningen vid skorstenen (samma funktion som NVI-kontrollen anvander, ingen egen kopia av regeln), avrundad uppat till narmaste 0,05 m.
- Anvandarens egen hojd (Justera skorsten) far vara hogre; lagre an kravet ger befintlig varning.
- Fasadens mattexter visar de verkliga vardena. 'Skorsten over nock' visas bara nar skorstenen ar over nock (fall 1 eller hogre anvandarval); annars inte.
- Konstanten/forvalet 'over nock 1,0' tas bort overallt dar det styr hojden (kod och frontend). Dod kod som ror ett test far ligga kvar och listas i Forslag.

## AIR — sparr mot aterfall (Max beslut 2026-11-18)
- Nytt test tests/test_skorsten_hojd_559.py:
  - parametriserat fall 1, 2, 3 (sadeltak 27 grader Lahall-mattet, fall 1 med cc < 2,3 m, fall 3 lutning <= 25 grader): ritad mynningshojd = taktackning vid skorstenen + krav (+/- 0,05) och ALDRIG nock + 1,0 nar kravet ar lagre.
  - i riktiga floden (samma vag som kunden, MEJL_TRANSPORT=mock om server behovs) for Lahall-fallet: toppen < nock + 0,5.
  - kallkodssparr: grep i startklart/ och static/ efter forval 'over nock 1.0' ger 0 traffar.
- Tillatna testandringar: bara forvantningar som bygger pa gamla forvalet nock + 1,0 (lista varje andrad rad med fore/efter i rapporten). Inga andra.

## AIS — bilder och tester
- Rita om de fyra 556-bilderna (lahall_sadeltak F-01/F-02, pulpettak_12x8 F-01/F-02) till output/korningar/559/bilder/ med samma skript som 556.
- Kor nya testet + alla testfiler som ror fasad, nvi3000, skorsten och eldstadsflodet. HELA SVITEN KORS INTE.
- Commit och push pa main. Ingen deploy.

## AIT — avslut
- Rapport output/korningar/559/rapport.md: kartlaggningens svar (orsak, fil:rad, finns i prod ja/nej), andrade filer, andrade testrader fore/efter, testresultat, de nya hojderna for de fyra bilderna.
