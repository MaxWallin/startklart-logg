# Kort granskning session 314

## COMMITS
4b5e060 docs: ihopslagning natt/2026-10-28 (session 314)

## FALLNA KOMMANDON
- 2026-10-29T05:38:14Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN -n -P

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZC — forkontroll
Status: OK.
## ZD — ihopslagning
Status: OK.
## ZE — avslut
Status: OK.

## FORSLAG
- `scripts/baslinje.py` kraver att HEAD matchar `--head`-SHA exakt; vid gren-lage (HEAD = merge-base + egna commits) kan `--head` tolkas som "forvantat main-SHA" med `git merge-base --is-ancestor` istallet. Nytta: ihopslagningssessioner slipper byta gren fore BASLINJE. Risk: subtil regelandring kraver fler tester.
- Lagg en kort instruktion i `docs/ref/ko.md` for ihopslagningssessioner: forst `git switch main`, sedan `python3 scripts/baslinje.py --head <main-HEAD>`, sedan `--ny` bara om `logs/STOPP` finns. Nytta: inga tappade minuter pa fel kommando. Risk: dokument att halla uppdaterat.
- `scripts/k.sh --ny` arkiverar `logs/k.log` tyst; en logg-rad `# ny k.log; forra arkiverad till <fil>` i borjan skulle gora Loggkrav lattare att forsta nar en session startat om pa halva vagen. Nytta: tydligare felmeddelande vid Loggkrav-fel. Risk: ingen (enbart kommentar).
