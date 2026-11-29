# Kort granskning session 291

## COMMITS
3bbc828 docs: ihopslagning natt/2026-10-27 (session 291)

## FALLNA KOMMANDON
- 2026-10-27T08:33:36Z exit=1 git check-ignore -v logs/server.pid
- 2026-10-27T08:33:55Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN
- 2026-10-27T08:33:36Z exit=1 git check-ignore -v logs/server.pid
- 2026-10-27T08:33:55Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-27T08:30:47Z  2724 passed, 5 skipped, 57 warnings in 2160.60s (0:36:00)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WD — forkontroll
Status: AVVIKELSE (baslinje foll pa oversparade data-mappar innan grenens `.gitignore` var merged).
## WE — ihopslagning
Status: OK.
## WF — avslut
Status: OK.

## FORSLAG
- `scripts/baslinje.py` saknar flagga `--gren` eller automatisk `merge-base --is-ancestor origin/main HEAD`-väg, därför faller alltid baslinjen vid ihopslagningar innan grenens `.gitignore` är merged. Nytta: tar bort det förväntade STOPP+`--ny`-steget vid rutinmässig fast-forward av natt-grenar. Risk: måste verifiera att deploy-fil-regeln och ren-katalog-regeln fortfarande gäller.
- Två commits (`19ec806` chore + `5183a38` feat) på natt-grenen hade kunnat squashas lokalt innan fast-forward för renare `main`-historik, men regeln är fast-forward only. Risk: ändrar inte rimligt arbetsflödet, kräver dessutom rebase.
- Session 291 avslutar grenen `natt/2026-10-27`. Overvag att tabort grenen pa origin (`git push origin --delete natt/2026-10-27`) efter max OK; det ingick inte i specen och gors darfor inte har.
