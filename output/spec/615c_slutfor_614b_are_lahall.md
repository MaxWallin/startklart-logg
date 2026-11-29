# 615c — Slutfor 614b (formulering A), Åre via blanketten + LIEN 3:18, paket Lahall for utskick. Gren main. Ingen deploy.

Dagsession 2026-11-23. Lage: 614b (formulering A, Max Godkanns inkl. regelandring kontrollplan_eldstad + kanda_forekomster) AVBRUTEN 13:31 (API-fel) mitt i AUN; dess ocommittade andringar kom med i 615:s commit 6111455 (Åre) utan 614b:s prov. 615 byggde Åre pa e-tjansten; kartlaggningen med Max BankID (output/spec/kartlaggning_2321_2026-11-23.md) visar att eldstadsanmalan i Åre gors pa BLANKETTEN och skickas till byggenheten@are.se. Max testfastighet: ÅRE LIEN 3:18. HEAD main 6111455.

## AUT — 614b klart
1. git status (ska vara ren; annars redovisa). Las output/spec/614b_formulering_a.md och output/korningar/614/rapport.md.
2. grep -rn -i -E 'nvi ?3000|branschstandard' i K-texter (startklart/routes, startklart/generators, static/js/eldstad.js, static/index.html, data/regler/kontrollplan_eldstad.json): 0 traffar i text som kund/kommun ser (regel-id, filnamn, endpoint, kortnamn() undantagna). Saknas nagot ur 614b AUM: gor klart enligt 614b-specen.
3. Kor 614b AUN 1-testerna (filer pa raden Testfiler i 614-rapporten + test_nvi3000_407, test_regelgaranti_434, test_frontend_kontrakt, test_entreprenor_bara_namn_591, test_kontrollplan*; test_skorsten_nock_475 seriellt mot KUNDFLODE=1-server). Rodt: ratta strangen i tillaten testfil eller koden enligt formulering A.

## AUU — Åre via blanketten
1. 2321.json + byggr/2321.json: inskicksvag = blankett. etjanst_lank/blankettlank = https://e-tjanster.are.se/oversikt/getflowform/897/344 ('Ansökan om bygglov, anmälan m.m.'); inskick e-post byggenheten@are.se; login_url tas bort/ersatts. kalla += kartlaggning_2321_2026-11-23.md.
2. Kundguide och mejltext for 2321 (mejl/innehall.py steg_lista eller motsvarande): 'Fyll i blanketten Ansökan om bygglov, anmälan m.m. Kryssa Eldstad/rökkanal under Ärendet avser. Kryssa under Bifogade handlingar de filer du bifogar. Skicka blanketten och filerna från paketet till byggenheten@are.se.' Ingen text om inloggning i e-tjansten for 2321.
3. Testfastighet: ÅRE LIEN 3:18 (godkand_av max, 2026-11-23) ersatter MÖRVIKEN 2:37 i config/testfastigheter.csv, tests/test_kommunnamn_241.py och tests/test_kommunprofil_2321_615.py. Generera paket for LIEN 3:18 lokalt (mock, riktig Lantmateriklient, ny skorsten), rendera situationsplan, planritning, fasad blad 1+2 till output/korningar/615c/bilder/, oppna med Read; guidetexten till guide_2321.txt.

## AUV — Paket Lahall for utskick
TÄBY LAHÄLL 12:9 (0160), lokalt, MEJL_TRANSPORT=mock: enkelt scenario - en eldstad med NY INVÄNDIG rökkanal rakt upp (genomforing = eldstadens lage, rakt ovanfor = ja), placerad inne i byggnaden inom 2,3 m horisontellt fran nock sa att fall 1 galler och ingen 'under nock'-not; verifierad eldstad och NVI 3000-skorsten som e2e (ab). Spara zip och alla PDF:er under output/utskick_2026-11-23/lahall/ (filnamn som i zip). Rendera plan och fasad blad 1+2 120 dpi, oppna med Read; citera fasadens anmarkning: ska innehalla 'BFS 2024:7 4 kap. 16 §' och 'tillverkarnas anvisningar', inte 'NVI 3000'. Redovisa placering (lokala koordinater) och avstand till nock.

## AUW — Svit och avslut
bash scripts/svit.sh 615c EXAKT EN GANG; SVIT RESULTAT och fallna. Commit 'Slutfor 614b, Åre blankett + LIEN 3:18 (615c)' + push main. granska.py --session 615c --bas 6111455. Rapport output/korningar/615c/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
