# Session 677 — Jamfor output/parkerat_647_648/, parkerat_651/, parkerat_666/ mot main och arkivera. Inga commits, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEW, BEX, exakt de och inga andra.

## Bakgrund
674 (output/korningar/674/rapport.md - las den) kunde inte bevisa med git apply -R att patcharna finns i main, eftersom filerna andrats sedan (commits 647-672). Arbetet ar enligt beslutsloggen inne i main (664 = 647/648, 663 = C2a/651, 668 = C2c/666). Malet: visa det rad for rad och arkivera.

## BEW — jamforelse
1. git status ren pa main (4f4bf8c eller senare), git pull --ff-only. Finns output/ko/676/PAGAR utan KLAR eller AVBRUTEN: STOPP.
2. For varje .patch/.diff i de tre mapparna: for varje fil i patchen, ta de tillagda raderna (borja med '+', inte '+++', strippa, hoppa over tomma och rader kortare an 8 tecken). Raakna hur manga som finns ordagrant (grep -F) i filens nuvarande version pa main. Kopierade nya filer i mapparna (ej patch): jamfor med cmp mot samma sokvag pa main, eller grep -F pa 3 karakteristiska rader om filen andrats.
3. Tabell per patch: patch | fil | tillagda rader | finns pa main | saknas. For varje saknad rad: git log -S '<rad>' --oneline -- <fil> (visar om den lagts till och senare andrats/tagits bort) - redovisa kort.
4. Slutsats per mapp: INNE (alla rader finns eller saknade forklaras av en senare commit) eller OKLAR.
Nyckelord: jamforelse.

## BEX — arkivering
1. Mappar med slutsats INNE: mv till output/arkiv/parkerat_2026-11-28/ (finns sedan 674). Mappar OKLAR: lamnas, redovisa vad som saknas.
2. Rakna filer i output/arkiv/parkerat_2026-11-28/ och kvarvarande output/parkerat_* fore och efter; summan ska vara lika.
3. Inga commits (output/ ar inte versionerat for detta), git status ska vara ren.
Skriv rapporten till output/korningar/677/rapport.md.
Nyckelord: SAMLAT.
