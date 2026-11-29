# Session 143 — Deploy-väg i kön med GODKAND-fil låst till prompten. Godkänd av Max i chatten 2026-10-14 18:20.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AJ1–AJ6, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md, scripts/ko/bevakare.py, scripts/ko/vakt.py (om den finns) och scripts/hooks/sparra_kommando.py först. Hitta filer med grep.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ren ASCII-Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit.
- Ingen deploy, inga ssh-kommandon, inga mejl, mot Neon bara SELECT. Produkten (startklart/, static/, templates/) ändras inte.
- Inget befintligt test får ändras, tas bort eller skippas. Nya tester läggs i nya filer.
- Du skriver aldrig en fil som heter DEPLOY_GODKAND, varken i kod, test-fixtur på riktig sökväg under output/ko/ eller med Bash. Tester använder tmp_path.
- Status OK bara när det prövats, skrivs exakt 'Status: OK'. Delvis gjort är AVVIKELSE. Commit och push utan fråga, avsluta utan frågor.

## Bakgrund
Max kör aldrig terminalen. Kön (bevakare.py, launchd) avvisar i dag varje prompt med 'ssh ', 'docker compose', 'https://startklart.ai' m.fl. (_FORBJUDET), så deploy kräver att Max klistrar in. Max beslut 2026-10-14: deploy får gå via kön, men bara när Claude i chatten har skrivit en GODKAND-fil efter Max 'Godkänns', låst till exakt den prompten.

## AJ1 — baslinje
bash scripts/k.sh python3 scripts/baslinje.py (eller det kommando CLAUDE.md anger för baslinje). Visa git status och git log --oneline -3.

## AJ2 — godkännande i bevakaren
I scripts/ko/bevakare.py: en ny funktion _deploy_godkand(mapp, text) som returnerar None när godkänt, annars en orsak. Godkänt bara om ALLA gäller:
a) filen <mapp>/DEPLOY_GODKAND finns och har exakt raderna 'sha256: <hex>' och 'tid: <YYYY-MM-DDTHH:MM:SSZ>';
b) hex är lika med sha256 av prompt.md:s bytes (hashlib, hela filen);
c) tid är högst 3 timmar gammal och inte i framtiden (mer än 5 minuter);
d) prompt.md:s första rad innehåller ordet 'Deploy';
e) lokal tid (Europe/Stockholm, zoneinfo) när jobbet tas är mellan 07:00 och 22:59.
_granska_prompt får en ny valfri parameter mapp=None. Innehåller texten ett ord ur _FORBJUDET och mapp är satt: anropa _deploy_godkand; None betyder godkänt (fortsätt), annars avvisa med 'deploy ej godkand: <orsak>'. Utan mapp: som i dag. _ta_jobb skickar mapp. Logga 'NNN DEPLOY GODKAND sha256=<8 första tecken>' i bevakare.log när det släpps igenom.
Ett godkänt jobb får bara köras en gång: vid KLAR eller AVBRUTEN döps DEPLOY_GODKAND om till DEPLOY_GODKAND.anvand. Aterupptagning (fortsatt.md) inom samma jobb är tillåten.

## AJ3 — spärr i hooken
scripts/hooks/sparra_kommando.py: blockera Write, Edit och Bash vars sökväg eller kommando innehåller 'DEPLOY_GODKAND' (även .anvand), med meddelandet 'DEPLOY_GODKAND skrivs bara av chatten efter Max godkännande'. Visa att hooken fortfarande släpper igenom ssh-kommandon som står ordagrant i prompten (som i dag) och stoppar dem som inte gör det.

## AJ4 — tester
Ny fil tests/test_ko_deploy_godkand.py (tmp_path, monkeypatch för tid): (1) prompt med ssh utan fil -> avvisad, (2) fel sha -> avvisad, (3) tid 4 h gammal -> avvisad, (4) kl 23:30 Stockholm -> avvisad, (5) första raden saknar Deploy -> avvisad, (6) allt rätt -> godkänd, (7) prompt utan förbjudet ord -> godkänd utan fil, (8) hooken blockerar Write till output/ko/144/DEPLOY_GODKAND. Kör den nya filen och sedan hela sviten (server i standardmiljö). Visa antal passed.

## AJ5 — dokument
CLAUDE.md under Deploy och STATUS.md: deploy går via kön med DEPLOY_GODKAND (format, villkor a–e, en gång, skrivs bara av chatten efter Max 'Godkänns', aldrig av nattchatten). Kort; CLAUDE.md är nära 30 000 byte, flytta hellre detaljer till docs/ref/ko.md (skapa om den saknas). Commit 1: 'feat(session143): deploy-vag i kon med DEPLOY_GODKAND'. Commit 2: 'docs: uppdatera CLAUDE.md och STATUS.md'. Push båda.

## AJ6 — avslut
python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Visa sha256 av scripts/ko/bevakare.py. Sist: python3 scripts/granska.py --session 143 --bas 93ca352. Skriv därefter rapporten.
