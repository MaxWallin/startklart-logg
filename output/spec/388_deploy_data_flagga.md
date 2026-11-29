# Session 388 — Deploy av data: flaggan endast_ytterdiameter bort for de 76 Contura som fick 150 mm i session 386 (urval B). Rattning av spec 386 (UPDATE_B tog inte bort flaggan). Godkant av Max 2026-11-04 10:40 (fraga 5: Contura-150 som riktig uppgift).

Las om den har filen efter varje kontextsammanfattning. Rapportera under IR, IS, IT, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md, output/korningar/386/rapport.md och scripts/skriv_rokror_384.py forst. All korning via bash scripts/k.sh. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Skrivning mot Neon bara med kommandot under IS i prompten, en gang. Inga befintliga tester andras (inte heller tests/test_skriv_rokror_384.py). Ingen testsvit, ingen UI-andring, ingen deploy av kod, inga mejl, inga kommandon mot servern. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## IR — baslinje och urval
Krav output/ko/387/KLAR (eller AVBRUTEN: redovisa och fortsatt). git switch main, git pull --ff-only, HEAD = origin/main (visa alla 40 tecken). Baslinje enligt CLAUDE.md. Spara specs for alla 192 verifierade Contura till output/korningar/388/fore.json. Nytt skript scripts/skriv_rokror_388.py: urval = Contura, verifierad eldstad, rokror_diameter_mm = 150, kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04' OCH flaggan endast_ytterdiameter finns; andring = bara den flaggan bort ur flaggor (ovriga flaggor kvar). --dry-run standard, --apply kraver --bekrafta N. Nya tester i tests/test_skriv_rokror_388.py (fejkade rader). Kor dry-run: exakt 76 och samma id som urval B i output/korningar/386/dryrun_output.txt; annars STOPP. Skriv BASLINJE.
Nyckelord: BASLINJE.

## IS — skrivning och kontroll
Kor kommandot under IS i prompten (ordagrant, en gang). SELECT efterat: 0 Contura med kalla 'Contura 2026-11-04' har flaggan kvar; antal Contura med flaggan totalt (redovisa vilka och varfor, de ska vara utan rokror-varde); inget annat falt andrat mot fore.json (diff per id). python3 scripts/kontrollera_integritet.py (redovisa; raden 'KAND: 76 Contura med endast_ytterdiameter' ska vara borta eller lagre). Nyckelord: flaggor.

## IT — avslut
Kor tests/test_skriv_rokror_388.py och test_docs_storlek. STATUS.md '## Session 388 (2026-11-04) — Contura: flaggan endast ytterdiameter bort' overst, 'Senast uppdaterad: 2026-11-04 (session 388)', under 20000 byte. Commit + push main. spegla_docs.py. granska.py --session 388 --bas <HEAD fran IR, alla 40 tecken> sist; rapporten aven till output/korningar/388/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
