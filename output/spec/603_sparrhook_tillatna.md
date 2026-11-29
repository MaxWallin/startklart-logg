# 603 — Sparrhooken slapper igenom testandringar som specen uttryckligen tillater; doda assert-texter stadas bort. Ingen deploy.

Max 2026-11-22 Godkanns (Claudes forslag): hooken ska fortsatta stoppa allt som inte ar tillatet, men inte langre tvinga sessioner att behalla gamla assert-texter i filer som specens rad 'Tillatna testandringar:' namner. 591 behol dem som docstring/kommentar, 595 i 'if False:'-block - dod kod. 572: lang Tillatna-rad slapper inte assert-andringar. Varje andrad assert ska listas sa att Claude ser den i granskningen. Gren main. Startar efter 602. Ingen deploy, inga mejl, inget mot produktion/VPS/Neon. .claude/ rors inte. data/regler, docs/regler, data/byggr rors inte. Denna session far andra scripts/hooks/sparra_kommando.py, scripts/granska.py och de testfiler som namns i ASK.

## ASI — Kartlagg
1. git status ren, git pull --ff-only. Las scripts/hooks/sparra_kommando.py i sin helhet och hur den laser prompten (Tillatna testandringar), vilka regler som stoppar assert-andringar (krav pa att gamla texter finns kvar), och varfor langa rader (572) inte fungerar. Las granska.py:s sektioner.
2. grep -rn 'if False:' tests/ och leta efter bevarade gamla assert-texter fran 591 och 595 (docstrings/kommentarer med 'Gamla assert', 'bevarad', '591', '595', 'hook'). Redovisa varje fil och rad.

## ASJ — Hooken och granskningen
1. For en fil som star pa raden 'Tillatna testandringar:' (alla filer pa raden, oavsett langd; parsning av sokvagar tests/<namn>.py, ocksa nar raden har forklarande text inom parentes) far assert-rader andras och tas bort utan att gammal text maste finnas kvar. For ovriga testfiler: oforandrat beteende (stopp). Ny testfil som namns pa raden: som i dag tillaten.
2. Varje tillaten assert-andring loggas av hooken till output/korningar/<NNN>/testandringar.md (fil, rad, fore, efter). granska.py far en sektion TESTANDRINGAR som listar den filen (eller 'inga').
3. Tester for hooken i ny tests/test_sparrhook_603.py: (a) fil pa raden - assert-andring slapps igenom och loggas; (b) fil inte pa raden - stoppas; (c) lang rad med 12 filer och parentestext - alla 12 tillatna; (d) granska.py visar TESTANDRINGAR. Befintliga hooktester (grep -rl sparra_kommando tests/) ska vara grona; andra dem bara om de testar det gamla kravet att behalla gammal text (redovisa).

## ASK — Stada dod kod
1. Ta bort 'if False:'-blocken och bevarade gamla assert-texter som hittades i ASI 2 (bara dod kod; inga aktiva assert andras). Denna rad galler som Tillatna testandringar for de filerna (tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_kundflode_installator.py, tests/test_montor_tilluft.py, tests/test_max_justeringar_273.py samt ovriga som ASI 2 hittar - redovisa).
2. Kor de stadade filerna + test_sparrhook_603 + hooktesterna. Egen server bara om ingen lyssnar, stang den. HELA SVITEN KORS INTE.

## ASL — Avslut
Commit 'Sparrhook: tillatna testandringar, stada dod kod (603)' + push main. granska.py --session 603 --bas <HEAD fore>. Rapport output/korningar/603/rapport.md: ASI-ASK, hookens andring i klartext, stadade rader, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
