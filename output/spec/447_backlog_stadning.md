# Session 447 — Stada backloggen: klassa alla oppna punkter (KLAR / INAKTUELL / KVAR) med bevis. Dagtid pa main. Ingen kod, ingen deploy.

Beslut av Max 2026-11-07 15:2x: 'Stada backloggen' (StartKlart OS). Underlag: output/os_447/import_backlog.json (de 144 punkter som StartKlart OS importerade ur output/natt/backlog.md, avsnittet Oppna, med id SK-B001..). Max godkanner resultatet i appen; den har sessionen andrar INTE output/natt/backlog.md.

Las om den har filen efter varje kontextsammanfattning. Rapportera under RK, RL, RM, exakt de och inga andra.

## Regler
Andra bara under output/os_447/ och STATUS.md. Ingen kod, inga tester andras. Varje klassning KLAR eller INAKTUELL kraver bevis: session NNN + commit (git log), rad i output/beslutslogg.md eller output/arkiv/beslutslogg_2026-10.md (fil:rad), eller STATUS.md/docs/status_arkiv*.md (fil:rad). Utan bevis: KVAR. Gissa aldrig. INAKTUELL betyder ersatt av ett senare beslut eller en senare punkt (ange vilken). HELA SVITEN KORS INTE. Nekas ett verktyg: STOPP. Las aldrig inloggningsuppgifter, dod inga processer.

## RK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main. Baslinje. Las output/os_447/import_backlog.json (antal ska vara 144). Skriv BASLINJE.

## RL — klassning
For varje punkt: grep i git log --oneline (hela historiken), beslutsloggarna, STATUS.md, docs/status_arkiv*.md, output/korningar/*/rapport.md och output/spar/drift/LAGE.md efter punktens nyckelord. Skriv output/os_447/stadning.json: lista av {id, klass (KLAR|INAKTUELL|KVAR), bevis (fil:rad eller 'NNN commit'), kort (max 120 tecken: varfor), dubblett_av (id eller null)}. Markera dubbletter (samma sak tva ganger) med dubblett_av. Skriv aven output/os_447/stadning.md: tabell per klass med id, rubrik (forkortad), bevis. Nyckelord: stadning.json.

## RM — prov och avslut
python3-prov i output/os_447/prov.txt: 144 poster, varje id finns i importen, varje KLAR/INAKTUELL har bevis som pekar pa en existerande fil (och rad) eller en commit som finns i git log. Redovisa antal per klass och de 10 viktigaste KVAR-punkterna efter prio. Commit bara STATUS.md med meddelandet 'docs: backlogstadning (session 447)' ('## Session 447 (2026-11-07) — Backlogstadning' overst, 'Senast uppdaterad: 2026-11-07 (session 447)', under 20000 byte; kor test_docs_storlek). Push main. spegla_docs.py. granska.py --session 447 --bas <HEAD fran RK> sist; rapporten aven till output/korningar/447/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
