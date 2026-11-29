# 569 — Natt 2026-11-20: kartlaggning kodsidan for nya kommuner (2380, 2580, 0163, 0123, 0186). Bara lasning.

Nattsession (nattchatten 2026-11-20). Ersatter 568 (samma innehall, utokat till fem kommuner, pa natt-gren). 568 ska inte koras. Gren natt/2026-11-20, ALDRIG main. Inga kodandringar, inga testandringar, inga nya testfiler. Ingen deploy, inga mejl, ingen server startas, inga kommandon mot servern eller produktionen, mot Neon bara SELECT. data/byggr, data/regler, docs/regler, hooken, .claude/ och scripts/svit.sh rors inte. Hela sviten kors inte. Deploy 565j kor fran main efter 07:00: lamna arbetskopian pa main, ren (ANO).

Underlag (las forst): output/spec/plan_ostersund_lulea.md, output/spec/forslag_kommunprofil.md, output/spec/kartlaggning_2380_2026-11-19.md, kartlaggning_2580_2026-11-19.md, kartlaggning_0163_2026-11-19.md, kartlaggning_0123_2026-11-19.md, kartlaggning_0186_2026-11-19.md.

## ANK — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa).
2. git checkout main && git pull --ff-only. Redovisa HEAD (vantat 573dfe9 eller senare).
3. git checkout -b natt/2026-11-20 && git push -u origin natt/2026-11-20. Finns grenen redan: git checkout natt/2026-11-20. Hanger push: STOPP.
4. git branch --show-current fore varje commit.

## ANL — Kommunlistor och kommunkrav
- Hitta (fil:rad) alla stallen som listar eller beror pa pilotkommunerna: PILOTKOMMUNER (Python och JS), KOMMUNER/KOMMUN_KOD i static/js/kommuner.js, 422-texten 'StartKlart finns i piloten bara for ...', kommunkrav, guidetexter per kommun (e-tjanstens steg, URL, falt, bilagerubriker), namnruta 'Kommun', mejltexter, kontrollplan, avgift/taxa, filnamn/zip med kommunnamn, fasadskala.
- Tabell: fil:rad | vad | per-kommun-data som behovs for 2380/2580/0163/0123/0186 | finns i kartlaggning_<kod> (ja/nej/delvis).
- Kontrollera att 2380, 2580, 0163, 0123, 0186 finns i KOMMUNER/KOMMUN_KOD.

## ANM — Kartdata och byggnadsdata
- Hur hamtas byggnadsdata och fastighetsindelning (data/byggnad_<kod>, data/fi_<kod>, data/topo50_<kod> eller motsvarande)? Skript, Lantmateritjanst/fil, kravs Max inloggning/bestallning (Geotorget) eller API-nyckel (las aldrig nyckelns varde)? Storlek for en befintlig kommun. Fungerar flodet utan lokala filer (live-API)? Vilka steg Max maste gora (klick) och vilka koen kan gora.
- Fungerar Lantmateriets karta/ortofoto for Jamtland/Norrbotten (SWEREF99 TM) i samma tjanst? Bara kodlasning, inga anrop.

## ANN — Tester och fixtures
- Vilka tester forutsatter exakt nuvarande antal pilotkommuner (t.ex. 'exakt fem alternativ')? fil:rad. Andras forst i dagsession med Max beslut.
- Finns riktig testfastighet per pilotkommun i fixtures/e2e? Vad kravs for MASEN 6 (2380), EREMITEN 20 (0163), VIKSJO 5:43 (0123), JARVEN 3 (0186)? Luleå saknar testfastighet: redovisa.
- Mappa forslag_kommunprofil.md mot koden: vilka filer en profil per kommun skulle ersatta/styra. Bara forslag.

## ANO — Avslut
Rapport output/korningar/569/rapport.md: tabellerna ovan + 'Implementationssteg' (ordning, uppskattad storlek, vilka tester som maste andras med Max beslut) + 'Max maste' (klick/BankID/bestallning). Inga kodandringar; inget att committa ar ratt. granska.py sist. Darefter git checkout main (ren, HEAD = origin/main). Sist i rapporten: HEAD natt/2026-11-20, origin/natt/2026-11-20, origin/main, git branch --show-current (main), sedan raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
