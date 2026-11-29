# 620 — Steg 1 i plan_290_kommuner.md: nationell grundprofil + niva per kommun, utan beteendeandring. Gren natt/2026-11-24. Ingen deploy.

Max Godkanns 2026-11-23 planen (output/spec/plan_290_kommuner.md). Denna session gor bara steg 1. Starta forst nar ko/619 (deploy) har KLAR; main = origin/main efter 619.

## AVQ — Grundprofil
1. git status ren, git checkout -b natt/2026-11-24 fran origin/main. Las startklart/kommuner/profil.py, alla startklart/data/kommuner/*.json, startklart/data/byggr/*.json (bara las), scripts/kommunprofil_baslinje_571.py.
2. Ny startklart/data/kommuner/_grund.json (pilot false, inte en kommun): eldstad.bilagor med generiska rubriker Situationsplan, Planritning, Fasadritning (bara ny skorsten), Prestandadeklaration (dop_eldstad, dop_skorsten), Kontrollplan, Konstruktionshandling (vid behov); kalla per rad (PBL 9 kap/10 kap, PBF 6 kap, BFS 2024:7 4 kap. 16 §, Boverket 'Att göra en anmälan' - URL och citat; inget pahittat, osakert markeras 'kalla_saknas'). Ingen kundtext andras.
3. profil.py: funktion som slar ihop _grund med en kommunprofil (kommunens falt vinner; nycklar 'borttag' och 'tillagg' stods men anvands inte an). Nytt valfritt falt 'niva' (0-3) i profilerna; profil.py exponerar niva(kod) med 0 som standard. Satt niva i de 11 profilerna: 0160, 0188, 0115, 0117, 0162 = 3; 0123, 0163, 0186, 2380, 2580, 2321 = 2. Inget annat i profilerna andras.
4. _grund.json far inte bli valbar: PILOTKOMMUNER, listor och kommuner.js oforandrade (filer som borjar med '_' hoppas over).

## AVR — Prova
Baslinjen 571: utdata for alla 11 kommuner byte for byte oforandrad (ingen fixturandring). Ny tests/test_grundprofil_620.py: _grund laddas och validerar; sammanslagning ger exakt dagens profil for alla 11 (inga nya nycklar utom niva); niva(kod) for de 11; _grund saknas i PILOTKOMMUNER. Kor test_kommunprofil_571, test_kommunprofil_*.py, test_pilotkommuner_180, test_frontend_kontrakt + den nya. HELA SVITEN KORS INTE.

## AVS — Avslut
Commit pa natt/2026-11-24 + push. granska.py --session 620. git checkout main (ren). Rapport output/korningar/620/rapport.md med _grund.json i sin helhet och forslag for steg 2. Sist: HEAD natt/2026-11-24, origin/natt/2026-11-24, origin/main, git branch --show-current (main), raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
