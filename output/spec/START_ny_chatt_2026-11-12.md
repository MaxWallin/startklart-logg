StartKlart — startfil för ny chatt (skriven 2026-11-12 04:30 av Claude, natten efter dagchatten 2026-11-11; ersätter START_ny_chatt_2026-11-11.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md (läs i sin helhet). Äldre beslut: START_ny_chatt_2026-11-11.md och tidigare.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/ARBETSSATT.md, output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-11 och 2026-11-12), output/ko/ (lista bara ko/ utan recursive), STATUS.md, output/natt/backlog.md (Öppna) och output/natt/2026-11-12.md.
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.

NATTEN (detaljer: output/natt/2026-11-12.md)
- Fasadritning två A3-blad: 501 -> 501b -> 501c -> 501d -> 501f (501e API-fel) — 501f GODKÄND, main 488af25. Bilder output/korningar/501f/.
- Deploy 503 AVVISAD av kön 03:09Z: bevakaren släpper deploy bara 07:00-22:59 Stockholm, oavsett Max undantag. 503b ligger klar utan KOR/DEPLOY_GODKAND -> klickfråga B-503b.

MINA BESLUT 2026-11-11/12 (alla i beslutsloggen med 'Ångras')
- 498 deploy (490d-497b) KLAR, prod 1005343.
- 499 kartläggning, 500 (ingen filtrering fanns; regressionstest), 501-501f fasadritning (layoutval inom Max 'Ja, avgör själv': Inter, 1:50 annars 1:100, planskiss 1:200/250/300/400, förhandsvisning = båda bladen staplade).
- 502 NVI-DoP ur visaren: dry-run, 4 föreslås som kandidat (ingen innerdiameter i DoP).
- Beteckningar: tvåbokstavsserien slut (ZZ); nästa serie AAA, AAB, ...

LÄGE 2026-11-12 04:30
- Produktion: deploy 498 — kod 1005343, VPS 83b9bde. main 488af25 (499-501f ej i produktion).
- Neon oförändrat sedan 11-11 (490b-490f).
- Kön: bevakaren skriver AVBRUTEN 'processen finns inte' efter färdiga körningar (godta om commit finns). Deployfönster i kön 07:00-22:59 Stockholm.
- Nästa nummer: 504. Nästa beteckning: AAA.

PIPELINE (öppet, prio)
1. [Max] B-503b deploy av fasadritningen i ny layout. Vid Godkänns: ko/503b/DEPLOY_GODKAND (sha256 av prompt.md + tid) + KOR, kontroll efter ~70 min.
2. [Max] 502 NVI: skriva 4 som kandidat? RISE (RISEFR 120-0232/0261) som källa för innerdiameter?
3. [Max] Skicka NVI-mejlet och firmamejlet (A-punkt) — utkast i output/spec/.
4. [Max] B-480-1/2 (obesvarade sedan 11-10).
5. [Claude] Fasadritning: nivåtrianglar på utanpåliggande skorsten (blad 1) — rättas efter deploy.
6. [Claude] Bevakaren AVBRUTEN efter färdig körning; deployfönstret vs Max nattundantag (Max beslutar om fönstret).
7. Övrigt: se backlog (Leaflet självhostad, DoP-parser, omvardera_status, test 362, bygglovsarkiv-idé).

LÄRDOMAR 2026-11-11/12
- Kön spärrar deploy utanför 07:00-22:59 — Max nattundantag i chatten räcker inte; planera deploy före 22:59.
- Läs VARJE bladbild, inte bara de som rapporten pekar på — 501c/501d hade fel som testerna missade.
- Testantal: kräv per-fil-tabell; en sammanfattningsrad kan avse en annan filuppsättning.
- API-fel mitt i körning lämnar ändringar ocommittade — omkörning med 'börja med git status/diff'.
