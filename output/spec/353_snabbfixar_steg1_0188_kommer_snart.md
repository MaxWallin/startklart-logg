# Session 353 — Max justeringar 2026-11-01, del A: punkt 2 (komma blir kolon), 3 (Fastighetstyp + Antal vaningar till steg 1), 4 (Norrtalje 0188 utan rokrorsdiameter), 5 (Utanpaliggande skorsten = Kommer snart), 9 ('Zooma ut'). Dagtid pa main. Ingen deploy.

Max 2026-11-01 (beslut i chatten, teständringar Godkanns). Kartlaggning: output/spec/352_kartlaggning_resultat.md — las avsnitten Punkt 2, 3, 4, 5, 9 och Session A forst, hela. Punkterna 1, 6, 7, 8, 10 gors INTE har (egna sessioner 354-356).

Las om den har filen efter varje kontextsammanfattning. Rapportera under DX, DY, DZ, EA, EB, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och 352_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes; nya kundtexter med å/ä/ö och testa stavningen. Hogst 60 rader per Write/Edit. kundguide_layout.py andras inte. data/byggr/*.json andras inte. Montorsflodet (KUNDFLODE=0) far inte brytas. Tillatna testandringar (bara dessa, bara for att folja det nya beteendet med samma avsikt; inga borttagna kontroller utan ersattning, inga nya skip): tests/test_nummerfalt_347.py, tests/test_frontend_sektioner.py, tests/test_frontend_eldstad_behavior.py, tests/test_planritning_rum_ui_316.py, tests/test_mobilzoom_331.py, tests/test_frontend_kontrakt.py, tests/test_ordning_steg3_284.py. Kraver annan testfil andring: STOPP och lista (grep efter id/text i tests/ forst). Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript laggs under output/e2e_353/ (aldrig ospårade i scripts/). Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## DX — punkt 2 och 9
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
Punkt 2: static/js/ui.js nummerFiltrera: nar ',' '.' '-' eller mellanslag skrivs ersatts tecknet med ':' i faltet direkt (3,68 -> 3:68); hogst ett ':' (ett andra skiljetecken tas bort); caret-positionen behalls. Galler alla fyra formular (eld/rv/kb/sol). nummerTolk oforandrad. inputmode='decimal' oforandrat.
Punkt 9: static/index.html knappen #eld-zoom-ut far texten 'Zooma ut'. test_mobilzoom_331.py foljer med (samma kontroll, ny text).
Skriv KOLON.
Nyckelord: KOLON.

## DY — punkt 3 och 5
Punkt 3: flytta sektionerna Fastighetstyp (#eld-bygg-grid, lanken till Tvåbostadshus/annat, hidden #eld-byggnadstyp) och Antal vaningar (#eld-antal-van) fran eldp2 till eldp1, under Kommun/Trakt/Nummer och fore Sok-knappen. Samma id, samma rubriker. Ar falten tvingande i dag: valideringen sker nu i steg 1 fore sokningens fetch (samma felstil och texter som i dag). scripts/e2e_prod.py: valj fastighetstyp och vaningar i steg 1 fore sok (kartlaggningen rad ca 223).
Punkt 5: radioalternativet utanpaliggande i rokkanal-kortet blir synligt men ej valbart: disabled, gratt, med samma 'Kommer snart'-markering som startsidans inaktiva kort (ateranvand klass/stil). Serverlogiken och JS-villkoren for utanpaliggande behalls oforandrade. De tre UI-testerna i test_frontend_eldstad_behavior.py och test_konstruktionshandling_visas_vid_utanpaliggande i test_frontend_sektioner.py satter valet via JS (checked + change-handelse) i stallet for klick, med samma kontroller; nytt test: alternativet ar disabled och visar 'Kommer snart'.
Skriv FLYTT.
Nyckelord: FLYTT.

## DZ — punkt 4
Norrtalje 0188 kraver inte rokrorsdiameter (kommunens svar 2026-10-30). Nar kommunen ar 0188: #eld-rokror-wrap doljs, kravet i stegvalideringen hoppas over, fd skickar tomt, servern (routes/eldstad.py ca 586-591, rules/produktdata.py) godtar None for 0188 och ger fortfarande 400 utan diameter i ovriga kommuner. Rokrorsdiameter skrivs inte i handlingar, guide eller resultatsida for 0188 (grep efter rokror/Rökrör i startklart/ och visa vilka texter som berors); ingen text far bli 'None' eller tom rad. Ovriga fyra kommuner oforandrade. scripts/e2e_prod.py hoppar over rokror-klicket vid 0188.
Nya tester tests/test_rokror_0188_353.py: API generate 0188 utan rokror_diameter_mm -> 200 och ingen 'None'/'Rökrörsdiameter' i handlingarnas text; 0160 utan -> 400 som i dag; UI 0188: #eld-rokror-wrap dold, steg 2 gar vidare utan diameter; UI 0160: faltet syns.
Skriv NORRTALJE.
Nyckelord: NORRTALJE.

## EA — tester och bilder
Nya tester (Playwright mot lokal server, 1280x900 och 390x844) i tests/test_steg1_353.py: '3,68' skrivet med keyboard.type -> faltet visar '3:68' och dolda block 3 / enhet 68; '12 9' -> '12:9'; '3,6,8' -> ett ':' ; Fastighetstyp och Antal vaningar ligger i eldp1 och inte i eldp2; utanpaliggande disabled med 'Kommer snart'; knappen 'Zooma ut'. Sok via UI 0160 LAHÄLL '12,9' och 0162 MENJA '6' -> steg 2.
Berorda tester med lokal server, -q -rs: test_steg1_353.py, test_rokror_0188_353.py, de sju tillatna, test_block_enhet_heltal_185.py, test_rivning_heltal_snurra_227.py, test_fastighet_utan_block_339.py, test_byggval_272.py, test_fasad_forhandsvisning.py, test_stosledtext_219.py, test_rokror_forifyllning_211.py, test_rokror_stos150_282.py, test_docs_storlek.py. Mal 0 failed; skipped bara redan kanda — visa -rs, nya skip = AVVIKELSE. e2e lokalt (output/e2e_353/, eget skript dar) hela kundflodet 0188 MARUM 8:32 och 0160 LAHÄLL 12:9 till Handlingar.
Bilder till output/e2e_353/: steg1_eld_iphone.png (med typ och vaningar), steg1_kolon_iphone.png ('3:68' i faltet), rokkanal_kommer_snart_iphone.png, steg2_0188_iphone.png (utan rokror), steg2_0160_iphone.png (med rokror), steg3_zooma_ut_iphone.png. Oppna med Read och beskriv.
Skriv BILDER.
Nyckelord: BILDER.

## EB — avslut
STATUS.md: '## Session 353 (2026-11-01) — Steg 1: kolon, fastighetstyp och våningar; Norrtälje utan rökrör; utanpåliggande Kommer snart; Zooma ut' overst, 'Senast uppdaterad: 2026-11-01 (session 353)', under 20000 byte (rotera aldsta till docs/status_arkiv.md vid behov). Commit 'feat(session353): justeringar del A' + push main. spegla_docs.py. Servern stoppad. granska.py --session 353 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/353/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
