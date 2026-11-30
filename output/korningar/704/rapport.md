# Session 704 - rapport

## BHS - push loggrepo

Status: OK

Nyckelord: PUSH

Satte http.postBuffer och pushade commit 34eafdb till origin/main i /Users/max/startklart-logg. Nytt branch skapades pa remote.

```
$ git -C /Users/max/startklart-logg config http.postBuffer 524288000
$ git -C /Users/max/startklart-logg config --get http.postBuffer
524288000
```

```
$ git -C /Users/max/startklart-logg push -u origin HEAD:main
To https://github.com/MaxWallin/startklart-logg.git
 * [new branch]      HEAD -> main
branch 'main' set up to track 'origin/main'.
```

```
$ git -C /Users/max/startklart-logg ls-remote origin
34eafdba539cdfdbe1cd032c0e6f3a32b3dbc42d	HEAD
34eafdba539cdfdbe1cd032c0e6f3a32b3dbc42d	refs/heads/main
```

```
$ git -C /Users/max/startklart-logg status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## BHT - skripten i StartKlart

Status: OK

Nyckelord: SAMLAT

Commit f7ea16f ('Ko 702-704: nattlig text-backup av output/ till startklart-logg') med scripts/backup_logg.sh och scripts/backup_logg_sakerhet.py, pushad till origin/main.

```
$ git -C /Users/max/StartKlart add scripts/backup_logg.sh scripts/backup_logg_sakerhet.py
$ git -C /Users/max/StartKlart status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   scripts/backup_logg.sh
	new file:   scripts/backup_logg_sakerhet.py
```

```
$ git -C /Users/max/StartKlart commit -m "Ko 702-704: nattlig text-backup av output/ till startklart-logg"
[main f7ea16f] Ko 702-704: nattlig text-backup av output/ till startklart-logg
 2 files changed, 92 insertions(+)
 create mode 100755 scripts/backup_logg.sh
 create mode 100755 scripts/backup_logg_sakerhet.py
```

```
$ git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   34a65e8..f7ea16f  main -> main
```

## Forslag

- Lagga backup_logg.sh i launchd-schema sa den kors natten varje dag (ar fortfarande ej schemalagd).
- Overvaga shallow-clone eller git-lfs i startklart-logg om framtida .git-storlek vaxer snabbt.

## Slutlige

HEAD main (StartKlart): f7ea16f31df7775ee4cdf1c2e9c9ab1b92d45b0c
origin/main (StartKlart): f7ea16f31df7775ee4cdf1c2e9c9ab1b92d45b0c

```
$ git -C /Users/max/StartKlart status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

HEAD (/Users/max/startklart-logg): 34eafdba539cdfdbe1cd032c0e6f3a32b3dbc42d
origin (/Users/max/startklart-logg): 34eafdba539cdfdbe1cd032c0e6f3a32b3dbc42d

VPS: ej kontrollerad.
