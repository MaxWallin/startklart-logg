## BJZ - forkontroll: STOPP

Orsak: output/korningar/721/rapport.md saknar nyckelordet "SAMLAT". Spec 726 raden:
"output/korningar/720/rapport.md och 721/rapport.md innehaller SAMLAT, annars STOPP."

Delkontroller som gjordes innan STOPP:

**git log --oneline 584a414..HEAD** (V = 584a414, dokumenterad produktion):

```
422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10
7156473 docs: uppdatera CLAUDE.md och STATUS.md
```

Forvantat (per spec): 7156473 (docs 718), 422daa2 (720) + ev. 'docs:'. OK.

**git diff --stat 584a414..HEAD**:

```
 CLAUDE.md                                      |   2 +-
 STATUS.md                                      |  32 ++---
 docs/status_arkiv.md                           |  14 ++
 startklart/data/byggr/0186.json                |   7 +-
 startklart/data/kommuner/0162.json             |   5 +-
 startklart/data/kommuner/0186.json             |  16 ++-
 startklart/generators/kundguide.py             |   9 +-
 startklart/mejl/innehall.py                    |  54 ++++---
 startklart/routes/eldstad.py                   |  59 +++++++-
 tests/fixtures/kommunprofil_baslinje_571.json  |  40 +++---
 tests/fixtures/skillnadsprofiler_fore_635.json |  13 +-
 tests/test_kundguide_etjanst_717.py            |   3 +-
 tests/test_kundguide_z3.py                     |  14 +-
 tests/test_produktblad_720.py                  | 192 +++++++++++++++++++++++++
 14 files changed, 375 insertions(+), 85 deletions(-)
```

Alla filer under tillatna omraden (startklart/generators/, startklart/mejl/, startklart/routes/, startklart/data/kommuner/, startklart/data/byggr/, tests/, docs/, CLAUDE.md, STATUS.md). OK.

**git diff --stat 584a414..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/**:

```
(tom utdata)
```

OK.

**SAMLAT-kontroll**:

```
$ grep -c SAMLAT output/korningar/720/rapport.md output/korningar/721/rapport.md
output/korningar/720/rapport.md:1
output/korningar/721/rapport.md:0
```

Forvantat: SAMLAT i bada. Fick: SAMLAT finns bara i 720/rapport.md. STOPP per spec.

Sviten kordes INTE (BJZ STOPP innan dess).

Nyckelord: passed (EJ KÖRD - BJZ STOPPade innan sviten kordes).

## BKA - deploy: EJ KÖRD

Orsak: STOPP i BJZ. Inga server-kommandon kordes.

Nyckelord: migrations (EJ KÖRD).

## BKB - kontroll efter deploy: EJ KÖRD

Orsak: STOPP i BJZ. Ingen deploy skedde.

Nyckelord: e2e_prod_726 (EJ KÖRD).

## BKC - dokumenten: EJ KÖRD

Orsak: STOPP i BJZ. Ingen produktion att dokumentera.

Nyckelord: COMMITS (EJ KÖRD).

## BKD - avslut

Kor scripts/granska.py --session 726 --bas 584a414 for arkivering av session.

Nyckelord: granska.

## Forslag

- Spec 726 kraver SAMLAT i 721/rapport.md. Session 721 var en gren/omkorning-session (BJR, BJS) utan code-commit och dess rapport anvander nyckelord "natt/2026-12-01" och "SVIT RESULTAT" i stallet for SAMLAT. Antingen bor spec 726 justeras (ta bort 721-kravet), eller komplettera 721/rapport.md med en SAMLAT-rad som beskriver att 721 inte andrade kod. Max avgor.
- Overvag att granska specmallen sa att bara code-commit-sessioner kravs ha SAMLAT i deploy-forkontrollen.

## HEAD

- lokalt: 422daa29651562b684d945c0e5d2217a1782a69c
- origin/main: 422daa29651562b684d945c0e5d2217a1782a69c
- VPS: ej kontrollerad (BJZ STOPP forhindrade server-kommandon)
