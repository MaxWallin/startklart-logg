# Session 191 — Nattens prio 1 körs dagtid på grenen natt/2026-10-19 (verktyg och tester)

Max beslut 2026-10-19: nattens prio 1 körs dagtid i dag (natten har inte körts tre nätter). Allt arbete på grenen natt/2026-10-19, aldrig commit på main. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande ssh), mot Neon bara SELECT. Inga ändrade flöden, inga texter i produkten, data/byggr/*.json och kundguide_layout.py orörda. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under GN, GO, GP, GQ, GR, GS, exakt de och inga andra.

## GN — baslinje och gren
Baslinje enligt CLAUDE.md. HEAD ska vara 28137cb = origin/main, annars STOPP. Sedan: git switch -c natt/2026-10-19 och git push -u origin natt/2026-10-19. Visa git branch --show-current. Skriv BASLINJE.

## GO — produktionskommando-hooken delar upp sammansatta kommandon
Fel (session 185): scripts/produktionskommando.py:er_produktionskommando släppte igenom sh -c "git status; ssh root@... 'git rev-parse HEAD'" eftersom bara ett ensamt kommando i sh -c/bash -c granskas.
- Dela upp kommandot i segment på ; && || | och radbrytning, även inuti citerade strängar till sh -c, bash -c, zsh -c, eval, samt innehållet i $( ) och backticks. Varje segment granskas med befintliga regler; ett träffat segment = hela kommandot träffat.
- Ny testfil tests/test_produktionskommando_191.py med minst: exakt 185-fallet, ssh efter &&, efter ||, efter |, efter radbrytning, i $(...), i backticks, i bash -c med två nivåer, scp och rsync på samma sätt, samt minst fem ofarliga sammansatta kommandon (t.ex. 'cd x; ls', 'git status && git log -1', grep med ';' i citerad sträng utan sh -c) som INTE träffas.
- Alla befintliga tester för hooken passerar oförändrade.
Nyckelord: segment.

## GP — Neon-vakten skriver till egen loggfil
- Hitta med grep var strängen 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' skrivs (conftest) och var den räknas (granska.py eller annat skript, grep i k.log).
- conftest skriver dessutom varje träff som en rad till logs/neon_vakt.log (tid, testnamn). Kontrollen räknar rader i logs/neon_vakt.log som skrivits sedan sessionens bas i stället för grep i k.log (130 fick falsk träff när strängen kom in via cat). Saknas filen = 0 träffar.
- Ny testfil tests/test_neon_vakt_191.py: en träff ger en rad; cat av en fil som innehåller strängen ger 0 i kontrollen.
Nyckelord: neon_vakt.log.

## GQ — ospårade filer som fäller baslinjen
- .claude/scheduled_tasks.lock läggs i .gitignore (baslinjen föll på den i 142).
- Visa att baslinje.py inte längre faller när filen finns (skapa den tillfälligt, kör, ta bort).
Nyckelord: scheduled_tasks.lock.

## GR — granska_kort pålitlig
- Bevakaren (scripts/ko/bevakare.py) anropar granska_kort med --head-fore och --head-efter (HEAD före och efter körningen), så att avsnittet COMMITS inte blir '(inga)' (142_kort).
- STATUS PER BETECKNING läser bara rapportens egna ##-rubriker; rubriker inuti kodblock (```) räknas inte.
- Ny testfil tests/test_granska_kort_191.py för båda. python3 -m py_compile på bevakare.py och granska_kort-skriptet. Bevakaren startas inte om och ingen fil i output/ko/ ändras av sessionen.
Nyckelord: head-fore.

## GS — svit och avslut
- Hela sviten: 2250 passed + nya, 1 skipped, inga ändrade tester.
- Commit per beteckning på grenen, push av grenen (git push origin natt/2026-10-19). Ingen commit och ingen push på main.
- STATUS.md på grenen: rubriken '## ⏳ Session 191 (2026-10-19) — Verktyg: hooken, Neon-vakten, baslinjen, granska_kort (gren natt/2026-10-19, ej ihopslagen)' överst, 'Senast uppdaterad: 2026-10-19 (session 191)'; test_docs_storlek ska passera. Commit 'docs: uppdatera STATUS.md' och push av grenen.
- spegla_docs.py. Servern stoppad. granska.py --session 191 --bas 28137cb sist, rapporten efter. HEAD för VPS hämtas INTE med ssh; skriv 'VPS: ej kontrollerad (inga serverkommandon)'. Skriv ordet granska.
