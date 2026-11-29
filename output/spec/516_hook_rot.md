# Session 516 — Hookarna stabila efter cd (Max B-hook Godkanns 2026-11-13 06:50). Pa main. Ingen deploy (bara scripts/hooks, .claude, tests).

Bakgrund: .claude/settings.json kor hookarna med relativ sokvag (python3 scripts/hooks/...). Efter 'cd' i Bash hittas skriptet inte, python3 avslutar med kod 2 = blockera -> varje verktyg nekas (506 dodlast). Max godkande: absolut sokvag, kontrollerna oforandrade. Claudes granskning: sparra_kommando.py tolkar payload['cwd'] (logs/STOPP, scripts/k.sh, tests/-skydd, regelfiler). Bara absolut sokvag skulle efter 'cd /tmp' gora att logs/STOPP inte hittas och tests/-skyddet raknas fran fel rot = svagare skydd. Darfor bada delarna.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ACG, ACH, ACI, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. Ingen kod i startklart/, static/, data/ andras. Inga befintliga tester andras, tas bort eller skippas (hookens tester inraknade); faller ett befintligt hooktest: STOPP for ACH, redovisa.
- Tillatna andringar: scripts/hooks/sparra_kommando.py, scripts/hooks/kontrollera_rapport.py (bara rotberakningen), ny testfil tests/test_hook_rot_516.py, .claude/settings.json (bara genom cp av output/ko/516/settings.json i ACH, inget annat).

## ACG — kartlaggning (bara lasning)
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Lista varje anvandning av cwd i scripts/hooks/*.py och scripts/produktionskommando.py, scripts/sakerhetskommando.py (fil:rad). Lista befintliga tester som matar hooken med cwd (grep -rln 'sparra_kommando\|kontrollera_rapport' tests/) och vilket cwd de anvander (tmp-katalog eller repo).
Nyckelord: cwd.

## ACH — andring och test
1. Rot: hooken raknar projektroten ur __file__ (tre nivaer upp fran scripts/hooks/x.py). Om payload['cwd'] ligger under projektroten (realpath) eller utanfor den men inte ar en testkatalog som befintliga tester anvander: anvand projektroten for logs/STOPP, scripts/k.sh, tests/ och regelfilerna. Valj losning utifran ACG sa att befintliga hooktester ar oforandrade och grona; motivera valet. Inga regler/monster i hooken andras.
2. Ny tests/test_hook_rot_516.py (subprocess mot hooken med JSON pa stdin): med cwd = roten, roten/tests, roten/output och /tmp ska samma utslag ges for (a) Edit av tests/test_dold_produkt.py (blockeras), (b) git commit nar logs/STOPP finns (blockeras; anvand STARTKLART_STOPP_FIL mot tmp-fil om det behovs), (c) 'bash scripts/k.sh ls' (tillats), (d) 'ssh root@x' (blockeras). Ingen verklig logs/STOPP skapas.
3. cp output/ko/516/settings.json .claude/settings.json via bash scripts/k.sh; cmp mot output/ko/516/settings.json; visa diff mot HEAD (bara de tva command-raderna, absolut sokvag /Users/max/StartKlart/scripts/hooks/...).
4. Kor tests/test_hook_rot_516.py och varje befintlig testfil fran ACG:s lista + test_docs_storlek. 0 failed, inga nya skipped. Visa sedan att hooken svarar i denna session: ett vanligt Bash-anrop (bash scripts/k.sh git status) gar igenom.
Nyckelord: settings.json.

## ACI — avslut
STATUS.md '## Session 516 (2026-11-13) — Hookarna stabila efter cd' overst, 'Senast uppdaterad: 2026-11-13 (session 516)', under 20000 byte; test_docs_storlek. Commit (scripts/hooks, tests/test_hook_rot_516.py, .claude/settings.json, STATUS.md) + push main. spegla_docs.py. granska.py --session 516 --bas <HEAD fran ACG> sist; rapporten aven till output/korningar/516/rapport.md. Skriv ordet granska.
Nyckelord: granska.
