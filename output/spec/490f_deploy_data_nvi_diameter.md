# Session 490f — (ersatter 490e, som aldrig startade) Deploy av data: NVI 3000 T450 och NVI 3000 T450 Combi far rokror_diameter_mm = 125 ur RISE-dokumentet och tillbaka till status 'verifierad'. Godkand av Max i chatten 2026-11-11 12:30 ('godta RISE-dokumentet').

Kalla: output/dop/nvi/nvi_produktdok_file_161_RISEFR_120-0264.pdf (RISE Fire Research Norway, Produktdokumentasjon RISEFR 120-0264 Stalskorstein NVI 3000, utstedt 2025-01-21, gyldig til 2030-04-01), side 2 avsnitt 3: 'Diameter pa innvendig roykror oppgis til 125 mm med godstykkelse 0,80 mm. Tilsvarende verdier for ytterror oppgis til henholdsvis 224 mm og 0,60 mm.' Samma innehavare/producent (Naldens Varmeindustri AB) och provning (ChimneyLab-394, 2022-07-12) som DoP DOPSE-T450-CPR-265403. Claude har last texten (pdftotext) — kontrollera sjalv citatet ordagrant.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YB, YC, YD, exakt de och inga andra.

## Regler
Som output/spec/490d_deploy_data_nvi_kandidat.md ## Regler (las den). Skrivning mot Neon bara med kommandot under YC i prompten, en gang. Ingen schemaandring, ingen R2.
Tillatna testandringar: inga befintliga; ny fil tests/test_nvi_diameter_490e.py.

## YB — baslinje, skript, torrkorning
Krav: output/ko/490d har AVBRUTEN efter push (godtas; commit 55b0830 maste finnas i git log, granskad av Claude). git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). SELECT de 28 raderna, spara output/korningar/490f/fore.json; de 2 NVI ska vara 'kandidat' utan rokror_diameter_mm, annars STOPP. pdftotext (eller pdfplumber) pa RISE-PDF:en: visa citatet ovan ordagrant med sida; avviker det: STOPP. Visa hur andra verifierade skorstenar lagrar rokror_diameter_mm och specs.kalla_falt.rokror_diameter_mm (format), och folj samma format. Nytt skript scripts/nvi_diameter_490e.py: for exakt de 2 NVI-raderna satt specs.rokror_diameter_mm = 125, specs.kalla_falt.rokror_diameter_mm = 'RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11', status = 'verifierad'; ovriga specs-nycklar orords. --dry-run standard; --apply kraver --bekrafta 2 och exakt 2 traffar, en transaktion, rowcount 1 per rad. Test med fejkade rader. Kor test + test_docs_storlek. --dry-run: exakt 2, annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## YC — skrivning och kontroll
Kor kommandot under YC i prompten (ordagrant, en gang). SELECT efterat: 28 rader; de 2 NVI verifierad med 125 mm och kalla_falt; ovriga 26 diff 0 mot fore.json. python3 scripts/kontrollera_integritet.py: 'obligatoriska falt saknas i verifierade' och 'kalla_falt for obligatoriska falt' ska vara OK (redovisa ovriga kanda). Visa att kundflodets skorstenslista (produkter.py-routen, lokalt) nu ger NVI 3000 T450 och Combi med innerdiameter 125. KOR INTE omvardera_status.py.
Nyckelord: verifierad.

## YD — avslut
docs/ref/rokror_dop_tackning.md: rad 'Andrat 2026-11-11 (session 490f): NVI 3000 T450 + Combi innerdiameter 125 mm ur RISEFR 120-0264, verifierad igen, Max 2026-11-11'. STATUS.md '## Session 490f (2026-11-11) — NVI 3000 innerdiameter 125 mm' overst, 'Senast uppdaterad: 2026-11-11 (session 490f)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 490f --bas <HEAD fran YB, 40 tecken> sist; rapporten aven till output/korningar/490f/rapport.md. Skriv ordet granska.
Nyckelord: granska.
