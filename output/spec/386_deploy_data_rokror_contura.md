# Session 386 — Deploy av data: Contura-rokror 150 mm som riktig uppgift i registret (Neon), 124 rader. Godkand av Max i chatten 2026-11-04 10:40 (fraga 5 'Godkanns').

Max beslut 2026-11-04: Contura bekraftar (inbox/dop/contura_svar_2026-11-04.md) innerdiameter 150 mm for alla modeller med 150 mm stos. Urval enligt session 385 (scripts/skriv_rokror_384.py, dry-run output/korningar/385/dryrun_output.txt): A = 48 (flaggan endast_ytterdiameter bort, kalla 'Contura 2026-11-04', varde 150 orort), B = 76 (rokror_diameter_mm = 150, samma kalla), C = 68 orort. Skrivning i produktionsdatabasen: exakt 124 rader, bara specs.rokror_diameter_mm, specs.flaggor (bara endast_ytterdiameter bort) och specs.kalla_falt.rokror_diameter_mm. Ingen deploy av kod, inga mejl, inga kommandon mot servern (inte heller lasande ssh).

Las om den har filen efter varje kontextsammanfattning. Rapportera under IJ, IK, IL, exakt de och inga andra.

## IJ — baslinje och kontroll fore
git switch main, git pull --ff-only, HEAD = origin/main = b284aaea0cb921cfc967cc20bbb8d3089adcfccb (visa alla 40 tecken). output/ko/385/KLAR ska finnas. Baslinje enligt CLAUDE.md. Spara SELECT av specs for ALLA 192 verifierade Contura (id, specs hela) till output/korningar/386/fore.json (for aterstallning). Kor python3 scripts/skriv_rokror_384.py --dry-run: exakt A=48, B=76, C=68, och samma id-lista som output/korningar/385/dryrun_output.txt (diff av id-raderna ska vara tom); annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## IK — skrivning och kontroll
- Kor kommandot under IK i prompten (ordagrant, en gang).
- SELECT efterat: 124 Contura har rokror_diameter_mm = 150 och kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04'; ingen Contura har kvar flaggan endast_ytterdiameter; ovriga flaggor (t.ex. flera_varden) kvar; de 68 i C oforandrade mot fore.json; stos_ytterdiameter_mm orord; Jotul och ovriga tillverkare oforandrade (antal med rokror_diameter_mm per tillverkare fore/efter). python3 scripts/kontrollera_integritet.py (redovisa).
- Ater­stallningsskript (inte kort): output/korningar/386/aterstall.py som skriver tillbaka specs ur fore.json for de 124 id:na, med --dry-run som standard. Kor bara dess --dry-run (ska visa 124).
Nyckelord: rokror_diameter_mm.

## IL — avslut
Kor bara tests/test_skriv_rokror_384.py, tests/test_rokror_stos150_282.py, tests/test_rokror_forifyllning_211.py, tests/test_produktdata.py och test_docs_storlek (lokal server vid behov via bash scripts/k.sh bash scripts/server.sh start|stop). Faller ett test pa grund av den nya datan: andra inte testet, redovisa. docs/ref/rokror_dop_tackning.md: rad 'Inlast i registret 2026-11-04 (session 386): 124 Contura 150 mm (48 lyfta fran endast ytterdiameter + 76 med stos 150), kalla Contura 2026-11-04 (Max)'. STATUS.md '## Session 386 (2026-11-04) — Contura-rökrör 150 mm i registret' overst, 'Senast uppdaterad: 2026-11-04 (session 386)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. Server stoppad. granska.py --session 386 --bas <HEAD fran IJ, alla 40 tecken> sist; rapporten aven till output/korningar/386/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
