# Kort granskning session 545

## COMMITS
2c43388 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-15T18:05:31Z exit=1 cat /Users/max/StartKlart/scripts/hooks/produktionskommando.py
- 2026-11-15T18:08:36Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_545/kor.py

## SVITEN
- 2026-11-15T17:40:23Z  9 skipped (hel svit)
- 2026-11-15T17:40:32Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AGP — forkontroll (OK)
AVVIKELSE: `test_mejl_kund_542::test_k_riktigt_generate_lokal_server` foll i Fas B1 fast MEJL_TRANSPORT satts — testet kraver explicit `MEJL_TRANSPORT=mock` (kand fran 543 AGH).
## AGQ — deploy (OK)
AVVIKELSE kvar: bara `volumes:`-radrubrik, ingen bestandig output-mapp (kand rest fran 536c AFX).
## AGR — kontroll efter deploy (OK)
AVVIKELSE (kand fran 536c/543): `Justera skorsten`/`Justera tak` sitter i `static/index.html` som section-labels, inte i `eldstad.js` — spec-raden avviker fran koden. Forvantat eldstad.js-forekomst, fick index.html-forekomst.
## AGS — dokumenten (OK)
## AGT — avslut (OK)

## FORSLAG
- Utoka `scripts/svit.sh` fas B med `MEJL_TRANSPORT=mock` sa `test_mejl_kund_542.py::test_k_riktigt_generate_lokal_server` blir gront i sviten utan separat omkorning (kand fran 543 AGH).
- Ratta spec-raden i AGR (e) i framtida deploy-specar: `Justera skorsten/tak` sitter i `static/index.html` som section-labels, inte i `eldstad.js`.
- Lagg till bestandig volym for `output/kund_lankar/` + korningsmapparna i `docker-compose.yml` (kand rest fran 536c AFX).
- Regeltolkning oppen (fran 544 AGO): harmonisera matpunkt for `_takbelaggning_hojd` (ritningen anvander skorsten-bredd 0,25 m, NVI-kravet anvander fotavtryck 0,50 m). Alt A eller Alt B i 544 Forslag — Max avgor.
