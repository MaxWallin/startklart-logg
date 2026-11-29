# Session 326 — Fasadritningen visar skorstenens hojd over takbelaggningen (utover 'over nock'). Dagtid pa main. Ingen deploy.

Max 2026-10-30 09:05 i chatten: 'Godkanns' (alla kommuner). Underlag: Norrtalje kommun 2026-10-30 (inbox/kommun/norrtalje/svar_ritningskrav_2026-10-30.md): 'Pa fasadritningarna ska skorstenens placering framga (1 meter ovanfor takbelaggning och over nock)'. I dag visar fasadritning.py 'Skorstenens topp X m' och 'Skorsten over nock X m' (rad ca 185-190).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AX, AY, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och startklart/generators/fasadritning.py forst. All korning via bash scripts/k.sh. Ren ASCII i Python med unicode-escapes for a/a/o (nya texter ska skrivas med ö osv., aldrig 'over'), enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas (ingen rad Tillatna testandringar). HELA SVITEN KORS INTE: bara berorda testfiler + test_docs_storlek. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. kundguide_layout.py, data/byggr/*.json, rivningsflodet och montorsflodet orörda; inga nya falt i UI. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## AX — andring
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/325/KLAR (annars STOPP, bara AY). Baslinje enligt CLAUDE.md. Visa var 'Skorsten över nock' ritas och var takyta_hojd anvands.
1. Ny mattlinje i de vyer dar skorstenen gar genom taket (inte utanpaliggande): fran takbelaggningen vid skorstenen till skorstenens topp, text 'Skorsten över takbeläggning X m' (X med komma, tva decimaler som ovriga matt via _fmt). Takbelaggningens hojd = den hogre av takyta_hojd pa skorstenens tva sidor (den sida som ligger hogst upp pa taket). Mattlinjen placeras intill skorstenen utan att krocka med befintliga mattlinjer och texter; uppdatera meta (t.ex. matt_overst_*) sa att skorstenstexten fortfarande hamnar ovanfor overst matt.
2. Utanpaliggande skorsten: ingen ny mattlinje (oforandrat).
3. Skorsten exakt i nock: mattlinjen ritas anda (vardet = over nock).
4. Meta: nytt nyckelvarde skorsten_over_takbelaggning_m (float, None vid utanpaliggande).
Kontroll FORE andring: lista befintliga tester som raknar ax.plot/ax.text-anrop eller jamfor meta for fasadritningen (t.ex. test_fasadritning_skorsten_bas_langsida.py, test_fasadritning_ab134.py). Skulle andringen krava andrad forvantan i ett befintligt test: STOPP efter AX (ingen kodandring), lista testet och raden, bara AY.
Nya tester i tests/test_fasad_takbelaggning_326.py: sadeltak med skorsten 2 m fran langsidan (varde > over nock), skorsten i nock (lika), pulpettak, utanpaliggande (None, ingen text), PDF-texten (PyMuPDF) innehaller 'Skorsten över takbeläggning' och inte 'over takbel'. Rendera tva PNG (sadeltak 2 m fran langsidan, pulpettak) till output/e2e_326/ och oppna dem med Read: beskriv att mattet syns och inte krockar.
Berorda tester: test_fasad_takbelaggning_326.py, test_fasadritning_*.py, test_fasad_siffror_178.py, test_ag3_pulpettak_gavel.py, test_ad_fasad_136.py, test_fasad_bild_pdf.py, test_docs_storlek.py -q -rs. Mal 0 failed. Skriv BASLINJE.
Nyckelord: BASLINJE.

## AY — avslut
STATUS.md: '## Session 326 (2026-10-30) — Fasad: skorsten över takbeläggning' overst (skriv rubriken med a/o som i ovriga STATUS), 'Senast uppdaterad: 2026-10-30 (session 326)', under 20000 byte (flytta aldsta sessionen till docs/status_arkiv.md vid behov). Commit 'feat(session326): fasadritning visar skorsten over takbelaggning' + push main. spegla_docs.py. Servern stoppad. granska.py --session 326 --bas <HEAD vid start> sist; rapporten aven till output/korningar/326/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
