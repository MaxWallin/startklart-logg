# Rapport 691 - Neon-tid i testmiljon + 689-patchen och svit

## BGO - diagnos (neontid)

Status: OK

Tre matningar av startklart.db.kolla_migrationer() med 20 s mellanrum:
```
korning_1: 1.709s err=''
korning_2: 0.286s err=''
korning_3: 0.268s err=''
```

tests/test_rivning_ui_439.py:
```
9 passed in 122.21s (0:02:02)
real	2m3.869s
```

Bedomning: frisk. Alla tre korningar under 10 s OCH 439 gron.

Forvantat: alla tre under 10 s OCH 439 gron. Fick: 1.709/0.286/0.268 s och 9 passed. OK.

Nyckelord: neontid

## BGP - applicera och riktat (tester)

Status: OK

git apply --check och git apply:
```
M startklart/routes/eldstad.py
 M tests/test_amatt_grans_687.py
```

Riktat (test_amatt_grans_687.py + de sex filerna fran 690 + test_rivning_ui_439.py):
```
95 passed, 13 skipped, 6 warnings in 167.24s (0:02:47)
```

Forvantat: gron. Fick: 95 passed, 13 skipped. OK.

Nyckelord: tester

## BGQ - svit och commit (SAMLAT)

Status: AVVIKELSE (commit OK lokalt, push misslyckades med autentiseringsfel)

Sviten EXAKT EN GANG via bash scripts/svit.sh 691:
```
SVIT RESULTAT: passed=4588 failed=0 errors=0 skipped=10
```

Commit skapad:
```
[main 28aafad] Ko 689: A-matt mats fran oklampad placering
 2 files changed, 84 insertions(+), 3 deletions(-)
```

git push origin main:
```
remote: Invalid username or token. Password authentication is not supported for Git operations.
fatal: Authentication failed for 'https://github.com/MaxWallin/StartKlart.git/'
```

Forvantat: gron svit + commit + push. Fick: gron svit (4588 passed) + commit (28aafad) + push STOPP (auth-fel, inga credentials lastes/hanterades per regel).

Nyckelord: SAMLAT

## Forslag

- Push misslyckades med "Invalid username or token" (HTTPS-remote). Max behover ladda om PAT eller byta till SSH-remote. Commit 28aafad ligger lokalt och vantar.

## Lagets

HEAD main (lokalt): 28aafad5cd5e49dd1806d8f5d51a52fa9c6e319d
origin/main: f75f165fbed2208eb0e0b7ff8bf022be0d9258eb
git status: nothing to commit, working tree clean (main 1 ahead of origin/main)
VPS ej kontrollerad.

SAMLAT
