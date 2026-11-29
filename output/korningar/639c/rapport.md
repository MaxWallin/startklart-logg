# Session 639c — Deploy av 638 + 638b (skydd del C1)

Max godkannande i chatten (DEPLOY_GODKAND). Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

Spec: /Users/max/StartKlart/output/spec/639c_deploy_skydd_c1.md (4152 bytes, verifierat).

## BAR — forkontroll — STOPP

Serverns HEAD V hamtad (forsta BAS-kommandot, read-only):

```
be4811d
```

V = `be4811d`. Kontroll att V ar aadd9ec eller 'docs:'-commit direkt efter:

```
$ git log --oneline aadd9ec..be4811d
be4811d docs: uppdatera CLAUDE.md och STATUS.md
```

OK: V = en docs:-commit direkt efter aadd9ec.

Kontroll `git log --oneline V..HEAD`:

```
402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)
e973f4e 638 BAN: test for rivningens klassning
5858d39 638 BAM: rivningens klassning till servern (/api/rivning/klassificera)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)
0299511 Skordare 637b: ett lankhopp
a73f437 Skordare 637: 11/11 + bilagerubriker
```

Varje commit innehaller '638', borjar med 'docs:', eller ar exakt `a73f437`/`0299511`: OK.

Kontroll `git show --stat --format= 0299511`:

```
scripts/skordare_290/kor.py    |  22 ++++++++-
 scripts/skordare_290/kor_11.py |  32 +++++++++++++
 scripts/skordare_290/sok.py    | 105 ++++++++++++++++++++++++++++++++++++++++-
 tests/test_skordare_621.py     |  92 ++++++++++++++++++++++++++++++++++++
 4 files changed, 249 insertions(+), 2 deletions(-)
```

OK: bara scripts/skordare_290/ och tests/test_skordare_621.py.

Kontroll `git show --stat --format= a73f437`:

```
 output/kartlaggning_621/kandidater.json |  5 +-
 output/korningar/637/rapport.md         | 94 +++++++++++++++++++++++++++++++
 scripts/skordare_290/kalibrera.py       | 98 ++++++++++++++++++++++++++-------
 scripts/skordare_290/kor.py             | 27 ++++++---
 scripts/skordare_290/sok.py             | 52 +++++++++++++----
 tests/test_skordare_621.py              | 55 ++++++++++++++++++
 6 files changed, 292 insertions(+), 39 deletions(-)
```

STOPP: a73f437 listar filer utanfor scripts/skordare_290/ och tests/test_skordare_621.py:
- `output/kartlaggning_621/kandidater.json`
- `output/korningar/637/rapport.md`

Spec: "For a73f437 och 0299511: git show --stat --format= <hash> listar bara filer under scripts/skordare_290/ eller tests/test_skordare_621.py; annat: STOPP."

Ovriga BAR-punkter kontrollerade read-only for fullstandig redovisning:

output/korningar/638b/rapport.md sista icke-tomma rad:

```
SAMLAT
```

OK.

`git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:

```
(tom)
```

OK.

Sviten (`bash scripts/svit.sh 639c`): EJ KORD (STOPP i BAR fore sviten).

Nyckelord: passed — EJ KORD (sviten kordes inte).

## BAS — deploy — EJ KORD

Orsak: STOPP i BAR. Spec: "Fel: redovisa, ratta inte." Inget mer mot servern.
Nyckelord: migrations — EJ KORD.

## BAT — kontroll efter deploy — EJ KORD

Orsak: STOPP i BAR, ingen deploy gjord.
Nyckelord: e2e_prod_639 — EJ KORD.

## BAU — dokumenten — EJ KORD

Orsak: STOPP i BAR, inga nya commits/deploy att dokumentera.
Nyckelord: COMMITS — EJ KORD.

## BAV — avslut — EJ KORD

Orsak: STOPP i BAR. granska.py ej kord (inga kodandringar i denna session).
Nyckelord: granska — denna sektion.

## Forslag

- a73f437 (Skordare 637) commit innehaller aven output-filer (`output/kartlaggning_621/kandidater.json`, `output/korningar/637/rapport.md`) utover scripts/skordare_290/ och tests/test_skordare_621.py. Skordaren ror inte produkten, men spec 639c kraver strikt att bara dessa tva vagar far finnas i commiten. Antingen: (a) uppdatera spec att tillata output/-filer i skordare-commits (dessa ar arbetsartefakter, inte produkt), eller (b) berakna cherry-pick/omskrivning av historiken (ej lampligt).
- Den enklaste vagen framat ar sannolikt (a): spec-justering som anger att skordare-commits far innehalla output/-filer under motsvarande kartlaggnings-/korningsmapp.
- Ingen asikt om deploy — bara forkontrollen som fallt.

## HEAD

HEAD lokalt : 402a4cd
origin/main : 402a4cd (fran git status start-of-session)
VPS        : EJ KORD (BAU-kommandot `git pull` kordes inte eftersom BAS hoppade over)
