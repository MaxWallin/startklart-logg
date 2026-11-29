# Session 330 — Rattning 326: mattet 'Skorsten over takbelaggning' krockar med skorstenen och texten 'Skorsten'. Dagtid pa main. Ingen deploy.

Claude granskade output/e2e_326/sadeltak_2m_fran_langsida.png och pulpettak_mitten.png 2026-10-30 13:00: mattlinjen ligger 0,3 m fran skorstenen och dess lodrata text 'Skorsten över takbeläggning X m' gar rakt igenom texten 'Skorsten' ovanfor skorstenen och, i gavelvyn, over takfallet. I langsidevyn (sadeltak) syns inte takfallet, sa mattets nedre punkt hanger i luften. 326:s rapport sa 'utan krockar' - det stammer inte.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BI, BJ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/326/rapport.md och startklart/generators/fasadritning.py forst. All korning via bash scripts/k.sh. Ren ASCII i Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas (inte heller tests/test_fasad_takbelaggning_326.py); kravs det: STOPP efter BI. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan nagot kor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## BI — rattning
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/329/KLAR (annars STOPP, bara BJ). Baslinje enligt CLAUDE.md.
1. Mattet 'Skorsten över takbeläggning X m' flyttas ut till hogerkolumnen bredvid de befintliga mattlinjerna 'Skorstenens topp' och 'Skorsten över nock' (t.ex. x_hr + 2,0 m, utanfor byggnaden), fran takbelaggningens hojd vid skorstenen till skorstenens topp. En tunn streckad hjalplinje (linewidth ca 0,5) gar vagrat fran skorstenens skarning med taket ut till mattlinjens nedre ande.
2. Mattet ritas bara i den vy dar takfallet vid skorstenen syns: gavelvyn for sadeltak och pulpettak, bada vyerna for valmat tak; inte i langsidevyn for sadeltak/pulpettak. Meta skorsten_over_takbelaggning_m oforandrad.
3. Ingen text far overlappa en annan text eller skorstenens rektangel: nytt test som ritar figuren (sadeltak skorsten 2 m fran langsidan, pulpettak mitt, valmat) och jamfor alla ax.texts get_window_extent(renderer) parvis (inga overlapp > 1 px) samt mot skorstenens rektangel. Rita ut PNG till output/e2e_330/ (samma tre fall) och oppna dem med Read; beskriv var mattet hamnar och att inget krockar.
Berorda tester: nya tests/test_fasad_takbel_placering_330.py, test_fasad_takbelaggning_326.py, test_fasadritning_*.py, test_fasad_siffror_178.py, test_ag3_pulpettak_gavel.py, test_ad_fasad_136.py, test_fasad_bild_pdf.py, test_docs_storlek.py -q -rs. Mal 0 failed. Skriv BASLINJE.
Nyckelord: BASLINJE.

## BJ — avslut
STATUS.md: '## Session 330 (2026-10-30) — Fasad: måttet över takbeläggning flyttat' overst (skriv med a/o som i ovriga STATUS), 'Senast uppdaterad: 2026-10-30 (session 330)', under 20000 byte. Commit 'fix(session330): matt over takbelaggning utan krockar' + push main. spegla_docs.py. granska.py --session 330 --bas <HEAD vid start> sist; rapporten aven till output/korningar/330/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
