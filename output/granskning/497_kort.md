# Kort granskning session 497

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-11T17:42:22Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py -q -rs -p no:xdist

## SVITEN
- 2026-11-11T17:41:29Z  9 skipped (hel svit)
- 2026-11-11T17:41:41Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YU — forkontroll — STOPP (nyckelord: passed)
Status: STOPP (test_regelgaranti_434 faller vid omkorning).
## YV — deploy — EJ KORD (nyckelord: migrations)
EJ KORD. YU slutade i STOPP; inga ssh-kommandon mot servern.
## YW — kontroll efter deploy — EJ KORD (nyckelord: e2e_prod_497)
EJ KORD. Ingen deploy skedde; ingen e2e kord mot produktionen.
## YX — dokumenten — EJ KORD (nyckelord: COMMITS)
EJ KORD. STATUS.md och CLAUDE.md oandrade; ingen docs-commit i denna
## YY — avslut — OK (nyckelord: granska)
Status: OK.

## FORSLAG
1. En ny session (497b) som lagger 'nvi 3000'-forekomsterna i
`data/regler/_sparrar/_kanda_forekomster.json` (startklart/generators/fasadritning.py:360
och :707) enligt regelgaranti-reglerna (434). Dar efter: ny svit och ny deploy.
Specen for 497b kan omarbetas fran 497 (bas fortfarande 888befc; nya commit
kan slas ihop med 496b i same spec om Max vill). Forvantad extra tid: ca 30 min.
2. Fallet skulle ha fangats redan av regelexpert-granskningen i session 496 —
forslag att inkludera 'test_regelgaranti_434 ar gron lokalt innan commit' som
explicit krav i spec-mallen for alla sessioner som rorer regel-namn i strangar.
3. Deploy-fonster: Max 'godkanner deploy i forvag' (16:00 2026-11-11) kvarstar
till 497b om Max inte vill omprova. Regeln 'YV far bara borja 07:00-22:30
svensk tid' galler.
