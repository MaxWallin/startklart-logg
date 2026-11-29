# Kort granskning session 402

## COMMITS
aa58f3e docs: ihopslagning natt/2026-11-04 (session 402)
acc2de6 merge: natt/2026-11-04 (session 400, svit.sh)
7c9ca53 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-05T07:18:05Z exit=128 git merge --ff-only origin/natt/2026-11-04
- 2026-11-05T07:18:08Z exit=1 git merge --no-ff --no-commit origin/natt/2026-11-04

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KP — forkontroll och tester pa grenen
Status: OK
## KQ — ihopslagning
Status: AVVIKELSE
## KR — avslut
Status: OK

## FORSLAG
1. Spec saknade `output/natt/2026-11-04.md` i listan over tillatna filer (spec lag 6 filer; granskningen visade 5 + outputfilen). Framtida nattspec: lista aven `output/natt/<datum>.md` som vantat i KQ-diffen for att undvika AVVIKELSE-rubriken.
2. `docs/status_arkiv.md` listades i KQ men auto-mergeades utan andring (bagge grenar hade flyttat samma session 396). Specifikationen kan noteras "ev. docs/status_arkiv.md" pa samma satt som CLAUDE.md redan har.
3. `tests/test_svit_sh_400.py` korde pa 0.3 s och utgor ensamt en bra ror-pa-sig-kontroll for svit.sh. Lagg till `tests/test_docs_storlek.py` + `tests/test_svit_sh_400.py` i en gemensam fil `tests/test_dokument_och_svit.py` sa framtida snabb-pytest alltid traffar bada; marginalvinst — be om Max OK forst.
