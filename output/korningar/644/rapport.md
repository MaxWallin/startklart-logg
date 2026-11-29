# Session 644 — Deploy av 642b + 640

Rapportrad: BAR, BAS, BAT, BAU, BAV

## BAR — forkontroll: STOPP

Orsak: sviten stoppade pa test_steg3_355.py::test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner (failed=1). Testet ar INTE i STOPP-regelns vitlista (tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py). Inga server-kommandon korda utover forsta BAS-raden som laste V.

Nyckelord: passed.

Fore-kontroller OK:
- git log --oneline fb740a0..HEAD: exakt da2caef och ee7b7d9 (inga docs:)
- git show --stat da2caef: startklart/generators/fasadritning.py + tests/test_fasad_befintlig_eldstad_642.py (2 filer)
- git show --stat ee7b7d9: scripts/skordare_290/{kor.py,sok.py,sok_ostersund.py} + tests/test_skordare_621.py (4 filer)
- output/korningar/642b/rapport.md sista icke-tomma rad: SAMLAT
- output/korningar/643/rapport.md sista icke-tomma rad: SAMLAT
- git diff --stat fb740a0..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom
- V (ssh server HEAD) = fb740a0 — i listan (402a4cd eller fb740a0)

Sviten (EN gang, bash scripts/svit.sh 644):

```
FAS A RESULTAT: passed=4372 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4448 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Failures:

```
________ test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner ________
[gw0] darwin -- Python 3.14.4
tests/test_steg3_355.py:133: AssertionError
res = p.evaluate('() => ({ x: eldPlacement.x, y: eldPlacement.y })')
assert abs(res['x'] - 11.4) < 0.02, res
AssertionError: {'x': 6, 'y': 4.5}
assert 5.4 < 0.02
```

Separata grona (tests/test_fasad_befintlig_eldstad_642.py m.fl.): EJ KORD pa grund av BAR STOPP.

## BAS — deploy: EJ KORD

Orsak: BAR stoppade (test_steg3_355 utanfor vitlistan). Ingen taggning, ingen pull, ingen rebuild, ingen migrate, inga mejl.

Nyckelord: migrations (ej kord).

## BAT — kontroll efter deploy: EJ KORD

Orsak: BAS kordes ej.

Nyckelord: e2e_prod_644 (ej kord).

## BAU — dokumenten: EJ KORD

Orsak: BAS kordes ej, inga docs-andringar att committa.

Nyckelord: COMMITS (ej kord).

## BAV — avslut

```
Rapport skriven till output/korningar/644/rapport.md
Sviten: 4448 passed, 1 failed, 10 skipped (tests/test_steg3_355.py utanfor vitlistan)
```

Nyckelord: granska.

## Forslag

- test_steg3_355.py::test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner faller: eldPlacement snappar till (6, 4.5) i stallet for (11.4, 4.5). Berors inte av 642b/640. Bor utredas separat; kan vara regression i Steg 3-klickhanteringen eller flaky Playwright. Verktyget `@_SKIP` triggade inte (servern var uppe under Fas A).
- Om testet visar sig vara flaky foreslas antingen stabilisering eller tillagg till STOPP-regelns vitlista i kommande deploy-spec.
- Deployet av 642b (fasadritning med eldstad+streckad rokkanal vid befintlig skorsten) och 640 (skordaren) far vanta till BAR passerar rent.

---

HEAD lokalt : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
origin/main : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
VPS         : fb740a0 (laste i forsta BAS-kommandot innan STOPP)
