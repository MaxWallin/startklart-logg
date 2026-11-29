# Session 349 (ersatter 348, som stoppade korrekt pa test_rivning_heltal_snurra_227.py) — Rattning av 347: nummerfaltet gar inte att fylla med kolon pa iPhone (inputmode='numeric' visar bara siffror). Dagtid pa main. Ingen deploy.

347 satte inputmode='numeric' pa '<p>-nummer'. Pa iPhone visar det ett siffertangentbord utan ':' och utan mellanslag, sa '3:68' kan inte skrivas. Rattning: inputmode='decimal' (siffror + decimaltecken, ',' pa svensk iPhone) och tolkningen accepterar ':' ',' '.' '-' och mellanslag som skiljetecken. Placeholder och hjalptext oforandrade.

Las om den har filen efter varje kontextsammanfattning. Rapportera under DL, DM, exakt de och inga andra.

## Regler
Las CLAUDE.md och STATUS.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken. Hogst 60 rader per Write/Edit. Tillatna testandringar (bara forvantan inputmode 'numeric' -> 'decimal' pa nummerfaltet, inget annat): tests/test_block_enhet_heltal_185.py, tests/test_faltordning_341.py, tests/test_nummerfalt_347.py, tests/test_rivning_heltal_snurra_227.py. Nya testfall far laggas till i tests/test_nummerfalt_347.py; befintliga kontroller tas inte bort. Kraver annan testfil andring: STOPP och lista. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot servern startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## DL — rattning
git switch main, git pull --ff-only, HEAD = origin/main = 4940641 (visa). Baslinje enligt CLAUDE.md. static/index.html: inputmode='decimal' pa eld-, rv-, kb-, sol-nummer. static/js/ui.js: nummerFiltrera tillater siffror och ':' ',' '.' '-' ' '; nummerTolk: 'a<sep>b' dar sep ar ett av : , . - eller mellanslag (mellanslag runt tillats) -> block a, enhet b; 'a' -> enhet a; fler an tva tal -> ogiltigt. Nya testfall i tests/test_nummerfalt_347.py: '3,68' -> 3/68, '3.68' -> 3/68, '3-68' -> 3/68, '1:2:3' -> ogiltigt, inputmode 'decimal' i alla fyra. Berorda tester med lokal server -q -rs: test_nummerfalt_347.py, test_block_enhet_heltal_185.py, test_faltordning_341.py, test_frontend_klick.py, test_rivning_heltal_snurra_227.py, test_frontend_kontrakt.py, test_docs_storlek.py. Mal 0 failed, 0 skipped. Bild 390x844 av eld steg 1 med '3,68' ifyllt och sokresultatet (0160 LAHÄLL skrivet som '12,9' -> steg 2) till output/e2e_349/; oppna med Read. Skriv TANGENTBORD.
Nyckelord: TANGENTBORD.

## DM — avslut
STATUS.md: '## Session 349 (2026-10-31) — Nummerfältet: decimaltangentbord på iPhone' overst, 'Senast uppdaterad: 2026-10-31 (session 349)', under 20000 byte (rotera aldsta vid behov). Commit 'fix(session349): nummerfalt decimal tangentbord' + push main. spegla_docs.py. Servern stoppad. granska.py --session 349 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/349/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
