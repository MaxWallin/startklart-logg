# Session 754c - Deploy av Fas B (6 nya pilotkommuner; 17 totalt; 0114 ej valbar)

Spec: `output/spec/754c_deploy_fasB.md` (4914 B). Max 'DEPLOY_GODKAND' 2026-12-03.

## BNE - forkontroll (passed)

### git log (sedan c56428e)

```
78e2d5f Ko 753: 0114 Upplands Vasby ej valbar tills ritmotor sektion/gavel (17 pilotkommuner)
fac9d6c Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139) + cacheversion 20261202a
a521acf Ko 747/748: Fas B som pilotkommuner + rattningar efter pilotkontroll och regelgranskning
6b87438 Ko 746: pilotkontrollen omfattar Fas B
35d528c Ko 745: Fas B profil + kundguide 0114 Upplands Vasby; 0191 filnamn och ogrundad mening
ce7caf8 Ko 744: Fas B profil + kundguide 0191 Sigtuna; 743 bort ogrundad mening
3d31e8a Ko 743: Fas B profiler + kundguide 0183/0139/0187 (Sokigo Medborgarservice)
b1861ff Ko 742: Fas B profiler + kundguide 0184 Solna och 0380 Uppsala
9487b52 Ko 741: stabilisera test 284 och ag2
74a04cd Ko 735: pilotkontrollen laser etjanst_svar
2df5d6c Ko 734: test 463 oberoende av servermiljo
3d271af docs: uppdatera CLAUDE.md och STATUS.md
```

Status: **OK** (alla spec-commits + 1 `docs:`).

### Diff mot vitlistan utanfor (AVVIKELSE)

```
config/kommun_register.csv  (1 rad for 0114; commit 35d528c)
```

Spec listar `startklart/data/kommun_register*`. Filen finns bara i `config/kommun_register.csv`. Spectypo; ingen regression.

Status: **AVVIKELSE**.

### Diff mot forbidden-set

```
(tom - migrations/, requirements.txt, docker-compose.yml, Dockerfile, .dockerignore, data/regler/, scripts/hooks/)
```

Status: **OK**.

### Rapporter med SAMLAT

```
741b:1 742:1 743:1 744:1 745:1 746:1 748:1 749b:1 753:1
```

Status: **OK**.

### bash scripts/svit.sh 754c

```
FAS A RESULTAT: passed=4781 failed=0 errors=5 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4857 failed=0 errors=5 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=5
```

5 errors i `tests/test_robots_cors_488.py` (TestClient + Neon PoolTimeout). SVIT_FILER-omkorning:

```
FAS A RESULTAT: passed=5 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=5 failed=0 errors=0 skipped=0
```

Status: **AVVIKELSE** (kand instabil - Neon PoolTimeout; omkorning OK).

### pilotklart.py --alla

```
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
0114 Upplands Vasby: ej i pilot - vantar ritmotor sektion/gavel
```

Status: **OK**.

Nyckelord: **passed**.

## BNF - deploy (migrations)

### 1. Server HEAD fore

```
3d271af
```

V = `3d271af` ar `docs:`-commit vars parent ar `c56428e`. OK per spec.

### 2. ERROR/Traceback -10m fore

```
0
```

Status: **OK**.

### 3. Disk

```
/dev/sda1   38G   30G  6.0G  84% /
```

Status: **OK**.

### 4. Tagg fore754

Satt utan output. Status: **OK**.

### 5. git pull + docker compose build

```
Updating 3d271af..78e2d5f
Fast-forward
41 filer, 5778+/284-
#17 exporting to image ... 3.5s done
78e2d5f
real 0m14.044s
```

HEAD efter deploy: `78e2d5f`. Status: **OK**.

### 6. Env-check

```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
LARM_MEJL_TILL=finns
```

MEJL_TRANSPORT=rest. Status: **OK**.

### 7. migrate --dry-run

```
Okorda migrationer (1):
  006_doktyp_produktblad.sql
```

Forvantat: exakt 006 okord. Fick: exakt 006 okord. Status: **OK**.

### 8. ERROR/Traceback -10m efter

```
1
```

Status: **AVVIKELSE** (kand sedan session 600).

### 9. /health

```
200
```

Status: **OK** (inom fem minuter).

Nyckelord: **migrations**.

## BNG - kontroll efter deploy (e2e_prod_754)

### kor.py (a)-(ag) + (ai)-(ak)

```
(a)-(g) OK
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
(i)-(j) OK
(k) AVVIKELSE: arende.json saknas i zip:en
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567
(m)-(ab) OK
(ac) AVVIKELSE: "branschstandard" ligger kvar som filnamn i SVG-lanken
(ad)-(ak) OK
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

Kanda AVVIKELSE h/k/l/ac som 730. Status: **OK** (AVVIKELSE forvantade).

### kor_al_ap, kor_ar_as, kor_au, kor_av, kor_aw_ax, kor_ay_az, kor_ba_bb, kor_bc_bd, kor_be_bf

```
(al)-(ap) klara
(ar)-(as) klara
(au) klart
(av) klart
(aw)+(ax) klara
(ay)+(az) klara
(ba)+(bb) klara
(bc)+(bd) klara
(be)+(bf) klara, cacheversion = 20261202b
```

Status: **OK**.

### (bg) BNG-ssh

```
docker compose logs --since 60m web | grep -c "[larm]"
0
```

Status: **OK**.

### (bj) 17 pilotkommuner + 0114 ej pilot

```
0160 status=200 sidor=1 OK
0115 status=200 sidor=1 OK
0188 status=200 sidor=1 OK
0117 status=200 sidor=1 OK
0162 status=200 sidor=1 DoP-AVVIKELSE (samma som 730)
0123 status=200 sidor=1 Se prestandadeklarationen-AVVIKELSE (samma som 730)
0163 status=200 sidor=1 Se prestandadeklarationen-AVVIKELSE
0186 status=200 sidor=1 Se prestandadeklarationen-AVVIKELSE
2380 status=200 sidor=1 Se prestandadeklarationen-AVVIKELSE
2580 status=200 sidor=1 OK
2321 status=200 sidor=1 OK (manuell blankett)
0184 status=200 sidor=1 OK
0380 status=200 sidor=1 DoP-AVVIKELSE (EU-forsakran-fail, nytt)
0183 status=200 sidor=1 OBS-direkt OK
0139 status=200 sidor=1 OBS-direkt OK
0187 status=200 sidor=1 OBS-direkt OK
0191 status=200 sidor=1 OK
0114 status=422 "StartKlart finns i piloten bara for..." (ej pilot) OK
```

Status: **AVVIKELSE** (bj1/bj2 som 730; bj3 nytt for 0380 p.g.a. EU-forsakran-fail).

### (bk) /api/actions/kommunkrav/<kod> for de 6 nya

```
(bk) 0184: status=200 bytes=2
(bk) 0380: status=200 bytes=2
(bk) 0183: status=200 bytes=2
(bk) 0139: status=200 bytes=2
(bk) 0187: status=200 bytes=2
(bk) 0191: status=200 bytes=2
(bk) OK
```

Status: **OK** (forvantat 200, inte 422). Body = `{}` (Skydd C2f).

Nyckelord: **e2e_prod_754**.

## BNH - dokumenten (COMMITS)

```
[main 6294507] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 31 insertions(+), 18 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   78e2d5f..6294507  main -> main
```

Server git pull:

```
From https://github.com/MaxWallin/StartKlart
   78e2d5f..6294507  main       -> origin/main
Updating 78e2d5f..6294507
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 33 ++++++++++++++++-----------------
 docs/status_arkiv.md | 14 ++++++++++++++
 3 files changed, 31 insertions(+), 18 deletions(-)
```

Status: **OK**. Nyckelord: **COMMITS**.

## BNI - avslut (granska)

```
SKREV /Users/max/StartKlart/output/granskning/754.md (676 rader)
```

Status: **OK**. Nyckelord: **granska**.

## Forslag

1. **Kundguidens "DoP" / "Se prestandadeklarationen"**: textbaserade AVVIKELSE ar pre-existing (samma i 730 och 754 for 0162/0123/0163/0186/2380) och nytt for 0380. Enligt specens regelrubriker ska orden inte finnas; men e-tjansternas faltnamn innehaller dem. Overvag spec-andring eller textomformulering per kommun.
2. **config/kommun_register.csv vs spec**: spectypo `startklart/data/kommun_register*` — filen finns i `config/`. Uppdatera specmallen.
3. **test_robots_cors_488 Neon PoolTimeout**: har borjat trigga (5 errors denna session). Lagg i "kanda instabila" i specmallen.
4. **Migrationen 006_doktyp_produktblad.sql** vantar fortfarande okord sedan session 730.

## HEAD

- HEAD lokalt: `6294507`
- origin/main: `6294507`
- VPS (ur BNH git pull): `6294507` (Fast-forward 78e2d5f..6294507)
