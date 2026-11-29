# Session 484 — Rattning: Taby 0160 LAHÄLL 12:9 — skorstenen ritas pa VASTRA langsidan fast eldstaden placeras pa ÖSTRA sidan. Dagtid pa main. Ingen deploy. Max 2026-11-10 19:50: 'visar fortfarande skorstenen pa vastra langsidan fast jag placerar den pa ostra sidan. Du sa att detta fel var fixat forut.' (449/454 skulle ha rattat det; produktion = main 20dafb5.)

Las om den har filen efter varje kontextsammanfattning. Rapportera under WT, WU, WV, exakt de och inga andra.

## Regler
- Som output/spec/480_innervagg_genom_yttervagg.md ## Regler (las den). Lokal server i KUNDFLODE=1 (som produktionen) for allt i denna session; scripts/svit_kundflode.txt kompletteras med nya kundflodestestfiler. Ingen fetch-mock av /api/eldstad/*. Bilder bara via riktiga flodet (steg 1 -> Nasta), aktivt steg kontrolleras. Inga befintliga tester andras, tas bort eller skippas. data/regler rors inte.

## WT — baslinje och reproduktion
git switch main, git pull --ff-only, HEAD = origin/main (20dafb5 eller senare, alla 40 tecken). Las 449:s spec/rapport (output/spec/449_*.md, output/korningar/449/rapport.md) och testerna den lade till: vad rattades, vilken vy (planskiss steg 3, fasadsteget steg 4: forhandsvisning + 3_Fasadritning.pdf, takplan, situationsplan) och vilken placering testades.
Reproducera som Max via riktiga flodet (Playwright, dator 1440): 0160 LAHÄLL 12:9 huvudbyggnaden, invandig, eldstaden placerad med klick i steg 3 nara ÖSTRA ytterväggen (byggnadens ostligaste del, kontrollera med polygonens koordinater), sedan steg 4 och generering. Spara bilder: output/e2e_484/fore_steg3.png, fore_steg4.png och 3_Fasadritning.pdf renderad (fore_fasad.png, 120 dpi). Las dem med Read: pa vilken sida ritas skorstenen i varje vy och i varje fasad? Logga eldstadens koordinater i payloaden, serverns berakning av skorstenens lage (rader i fasadritning.py/planritning) och vilken fasad som ritas (vaster/oster). Forklara varfor 449:s tester ar grona. Gor samma med placering nara VASTRA ytterväggen som kontroll. Skriv BASLINJE.
Nyckelord: BASLINJE.

## WU — rattning
Rätta sa att skorstenen alltid ritas dar eldstaden star: i forhandsvisningen, i 3_Fasadritning.pdf (ratt fasad/sida, skorsten pa ratt x i langsidan och gaveln), och i ovriga vyer som ar fel enligt WT. Kalla felet exakt (fil:rad). Ingen andring av NVI-berakning eller regler; ingen ny kundtext. Montorsflodet far samma rattning om samma kod (redovisa).
Nyckelord: oster.

## WV — tester, bilder, avslut
Nytt tests/test_skorsten_sida_484.py: (a) enhet/generator: LAHÄLL-polygonen med eldstad vid ostra resp. vastra ytterväggen -> skorstenens x i fasadritningen ligger pa ratt halva av langsidan (mät i PDF:en med get_drawings eller i generatorns meta), och ratt fasad ritas; (b) Playwright via riktiga flodet (KUNDFLODE=1) dator: placering oster -> forhandsvisningens meta/ritning visar oster. Lagg filen i scripts/svit_kundflode.txt om den kraver kundflodet. Kor nya + 449:s testfiler + fasadritningens testfiler (grep skorsten_langsida, skorsten_bas, fasadritning) + test_frontend_kontrakt + test_docs_storlek: 0 failed, inga nya skipped.
Bilder efter via riktiga flodet: output/e2e_484/efter_steg3.png, efter_steg4.png, efter_fasad.png (oster) och efter_fasad_vaster.png (kontroll). Oppna alla med Read och beskriv var skorstenen star.
Commit med STATUS.md i SAMMA commit ('## Session 484 (2026-11-10) — Skorstenen pa ratt sida (LAHÄLL oster)' overst, 'Senast uppdaterad: 2026-11-10 (session 484)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 484 --bas <HEAD fran WT, alla 40 tecken> sist; rapporten aven till output/korningar/484/rapport.md. Skriv ordet granska.
Nyckelord: granska.
