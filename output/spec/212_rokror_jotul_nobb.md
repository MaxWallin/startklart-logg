# Session 212 — Rökrörsdiameter för Jøtul ur installationsanvisningar i NOBB: hämtning, provlista och täckning (ingen skrivning)

Max beslut 2026-10-19: rökrörsdiametern ska vara enkel för användaren och komma från tillverkarens uppgift. Session 204 visade 140 eldstäder utan källa (Jøtul/Schiedel). Den norska produktdatabasen NOBB (cdn.byggtjeneste.no) har Jøtuls monterings- och bruksanvisningar som öppna PDF:er; stickprov Jøtul F 305: 'Røykrørsdimensjon: Ø 150 mm' under 2.0 Tekniske data (https://cdn.byggtjeneste.no/nobb/19e865ca-1a65-4fc1-b2b6-d685c364017d). Detta är bara läsning: ingen skrivning till Neon (kräver Max Godkänns på listan), ingen ändring i frontend. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under JH, JI, JJ, JK, exakt de och inga andra.

## JH — baslinje
git switch main, git pull --ff-only, HEAD = origin/main. Arbetskatalogen ren (ospårade skript från 203: redovisa och fortsätt utan baslinje.py, gör inget annat med dem); annars python3 scripts/baslinje.py --head <HEAD>. Läs inbox/dop/rokror_204.csv och docs/ref/rokror_dop_tackning.md. SELECT: de eldstäder som saknar specs.rokror_diameter_mm, fördelat per varumärke; lista Jøtul-modellerna (id, modell). Schiedel-raderna: redovisa vad de är (eldstad eller skorsten/rökkanal enligt kategori/specs). Skriv BASLINJE.

## JI — hämtning från NOBB
- Hämtning bara från cdn.byggtjeneste.no och nobb.no (sök/produktsidor för att hitta dokument-id), respektera robots.txt, minst 2 s mellan anrop, egen User-Agent som i scripts/hamta_saknad_vikt.py. Inga andra domäner. Inga inloggningar.
- Återanvänd mönstret i scripts/hamta_saknad_vikt.py (session 202). Nytt skript scripts/hamta_rokror_nobb.py får skrivas; PDF:er sparas under inbox/dop/nobb/ (ej i git om de är stora; lägg mönster i .gitignore vid behov).
- För varje Jøtul-modell: hitta monteringsanvisningen, extrahera 'Røykrørsdimensjon'/'Rökrörsdimension'/'Flue outlet' i mm med källrad ordagrant. Matcha modell exakt (serie + variant); osäker matchning = status OSAKER, inget värde föreslås.
- Fem stickprov: visa källraden ordagrant och modellnamnet i dokumentet.
Nyckelord: byggtjeneste.

## JJ — provlista och täckning
- inbox/dop/rokror_212.csv: produkt-id, varumärke, modell, föreslaget_varde_mm, källa (URL + avsnitt), status (FORSLAG/OSAKER/SAKNAS).
- Rimlighet: värden utanför 80-250 mm flaggas; samma serie med olika värden flaggas.
- Uppdatera docs/ref/rokror_dop_tackning.md med avsnitt 'Jøtul via NOBB (session 212)': täckning före/efter (antal med värde om FORSLAG lästes in), Schiedel-utredningen, förslag till inläsning (samma mönster som session 210: torrkörning och bekräftat antal).
Nyckelord: rokror_212.csv.

## JK — avslut
- Inga befintliga tester ändras. Nytt test tests/test_hamta_rokror_nobb.py med mockad HTTP (ingen nätverkstrafik i testet). Kör hela sviten.
- Commit 'docs(session212): rokrorsdiameter Jotul ur NOBB, provlista (ej inlast)' med STATUS.md i SAMMA commit ('## ⏳ Session 212 (2026-10-19) — ...' överst, 'Senast uppdaterad: 2026-10-19 (session 212)'); test_docs_storlek passerar. Push main.
- spegla_docs.py. Servern stoppad. granska.py --session 212 --bas <HEAD från JH> --inga-arkiv sist, rapporten efter och även till output/korningar/212/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
