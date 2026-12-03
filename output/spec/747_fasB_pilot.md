# 747 - Fas B blir valbara: pilot=True for 0184, 0380, 0183, 0139, 0187, 0191, 0114 + pilotkontroll med riktig generering. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Max 2026-12-02 fraga 4 = A: deploy och de 7 valbara som pilotkommuner. Denna session forbereder; deploy ar separat med Max Godkanns. Rapportera under BMI, BMJ, BMK, exakt de.

## Tillatna filandringar
- startklart/data/kommuner/<kod>.json for de 7: pilot true (inga andra falt).
- Var listan over valbara/pilotkommuner an finns i koden (sok PILOTKOMMUNER, pilot=, kommunlista i static/ och routes/): lagg till de 7 dar. Ar listan en miljovariabel pa servern: andra INTE den, skriv exakt variabel och nytt varde under BMI (deployprompten tar det).
- scripts/pilotklart.py: ta bort kand_lucka 'ej i pilot' for de 7 (0114 behaller ritningsgap-luckan).
- Testforvantningar som foljer av andringen (testmandat 2026-11-27), med diff. Inga andringar i regler, kundguide-text, ritmotor eller produktionsconfig.

## BMI - pilot pa
Satt pilot true och lagg in de 7 dar valbarheten styrs. Redovisa var valbarheten styrs (filer/rader, env). Kontrollera i formularets kommunval lokalt (svit.sh-server, Playwright eller statisk HTML) att de 7 syns och att ovriga 11 ar oforandrade.
Nyckelord: pilot

## BMJ - pilotkontroll pa riktigt
python3 scripts/pilotklart.py --alla --ut output/korningar/747/pilotklart (lokalt, mock-LM/mejl, inget mot produktion). Krav: 0184/0380/0183/0139/0187/0191 PASS med riktig /api/generate/eldstad (paketets bilagor matchar profilens bilagefalt och rubriker, kundguiden en sida), 0114 PASS for allt utom kand lucka sektion/gavel. FAIL: redovisa orsak (profil/kod/MATRIS) med fil:rad; ratta bara inom tillatna filer, annars STOPP fore commit och Forslag.
Nyckelord: PASS

## BMK - tester, commit
1. Riktat tests/*pilotklart*, *kommunprofil*, *grundprofil*, *skillnadsprofiler*, *kundguide*. Sedan sviten EN gang: bash scripts/svit.sh 747; vanta med grep '^SVIT RESULTAT' /tmp/svit_747.log. Kanda instabila (ag2, iphone_oinzoomat, planritning_rum_ui_316, pyproj 0162) far koras om en gang med SVIT_FILER.
2. Bara gront och BMJ utan FAIL: commit 'Ko 747: Fas B valbara som pilotkommuner (0184 0380 0183 0139 0187 0191 0114)' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
