# Kort granskning session 553

## COMMITS
f464df3 docs: uppdatera CLAUDE.md och STATUS.md
d2999c4 553: svit.sh fas B och server.sh satter MEJL_TRANSPORT=mock default nar KUNDFLODE=1

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHV — orsak och rattning
## AHW — avslut
OK.

## FORSLAG
- **OUTPUT_DIR-buggen i `startklart/config/__init__.py:26` kvar** (fran 545/548/552 Forslag). `_SRC` ligger i `startklart/config/`, sa `OUTPUT_DIR = _SRC/../output` pekar pa `startklart/output/`, inte repo-rotens `output/`. Mock-mejl skrivs daremot till repo-rotens `output/mock_mejl/` (via `startklart/mejl/utskick.py:83-85`). Rattning: `OUTPUT_DIR = os.path.join(_SRC, '..', '..', 'output')`. Omfattar inte 553:ans fix (symptomet var rest vs mock, inte sokvagen), men ratta i egen session innan `test_mejl_kund_542`/`test_amne_548` ska laggas till som undantag i svit-stoppregeln.
- **Undanta `tests/test_mejl_kund_542.py` + `tests/test_amne_548.py` fran svit-stoppregeln** om dagens rattning inte raddar dem under samtlig last (tex xdist-parallellitet) — annars riskerar nasta deploy att stoppa direkt. Prov forst i nasta full-svit utan undantag.
- **Lagg handler-vakt**: `startklart/routes/mejl.py:387 kund_skicka` bor avvisa med 503 om `MEJL_TRANSPORT not in ('mock','smtp','rest')` eller ratta sagt — kraft en explicit `MEJL_AKTIV`-check innan reell trafik slapps ut, liknande `startklart/routes/mejl.py:171`. Hindrar att kundflodet oavsiktligt skickar fran test-/dev-miljoer igen.
- **552:ans AHQ-omkorning behover omkoras** mot rattningen (svit.sh fas B kor nu mock); 552-deployen ar fortfarande blockerad av stopp-regel (4) men rotorsaken ar atgardad.
