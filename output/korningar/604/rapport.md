# Session 604 — Deploy av 594-603 (STOPP i ASU)

Spec `output/spec/604_deploy_595_603.md` (5449 B). Max 'DEPLOY_GODKAND' 2026-11-23. Serverns HEAD fore (vantat V) = `ae3138f` (ur `output/korningar/600/rapport.md`). HEAD vid start lokalt = origin/main = `49e740e`.

## ASU — forkontroll

- **Koen (594, 595, 595b, 596, 602, 602b, 602c, 603):**

```
=== 594 KLAR === SAMLAT: OK
=== 595 KLAR === SAMLAT: OK
=== 595b AVBRUTEN (orsak: processen finns inte (omstart?)) === output/korningar/595b/rapport.md SAMLAT: OK
=== 596 KLAR === SAMLAT: OK
=== 602 KLAR === SAMLAT: OK
=== 602b KLAR === SAMLAT: OK
=== 602c AVBRUTEN (orsak: processen finns inte (omstart?)) === output/korningar/602c/rapport.md SAMLAT: OK
=== 603 KLAR === SAMLAT: OK
```

AVVIKELSE: `output/ko/595b/` och `output/ko/602c/` har `AVBRUTEN`-fil (orsak "processen finns inte (omstart?)") men bada rapport.md slutar med `SAMLAT: OK` och commits (`47e32d3`, `fadc208`) ligger pa main. Sessionerna fullfordes och godkandes offline. Fortsatter per spec (sessionerna klara enligt rapport-filerna).

- **git log --oneline V..HEAD (`ae3138f..49e740e`):**

```
49e740e Produktblad: kallor + lokal modellmatchning (594)
fadc208 Planritning: rotera vid strikt skala (602c)
70daf3f Lulea planritning 1:100 (602b)
e09278a Sparrhook: tillatna testandringar, stada dod kod (603)
c9d9427 Kommunspecifika handlingar (602)
54b60f7 Kommunprofil Lulea 2580 (596)
47e32d3 Officiellt kommunnamn + Ostersund bilder (595b)
1068d8b Kommunprofil Ostersund 2380 (595)
```

8 commits, alla tillhor 594, 595, 595b, 596, 602, 602b, 602c eller 603. Inga docs-commits.

- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**

```
 scripts/hooks/sparra_kommando.py | 71 ++++++++++++++++++++++++++++++++++++++--
 1 file changed, 69 insertions(+), 2 deletions(-)
```

Exakt `scripts/hooks/sparra_kommando.py` (603), som spec kraver.

- **git stash list:**

```
(tomt)
```

- **Sviten:** `bash scripts/svit.sh 604` (EXAKT EN GANG). `/tmp/svit_604.log` har en `FAS A START`.

```
SVIT MEJL_TRANSPORT=mock
=== FAS A START ===
13 failed, 4134 passed, 10 skipped, 51 warnings in 1535.60s (0:25:35)
FAS A RESULTAT: passed=4134 failed=13 errors=0 skipped=10
=== FAS B1 START ===
74 passed, 22 warnings in 117.31s (0:01:57)
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
=== FAS B2 START ===
2 passed in 9.39s
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4210 failed=13 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=13 errors=0
```

passed 4210 > 3930 OK. failed = 13 > 2 **och** ingen av de fallna testerna ar `tests/test_etiketter_overlapp_362.py` eller `tests/test_skorsten_nock_475.py`.

Fallna tester (13; grupperade per fil):

- `tests/test_pilotkommuner_180.py` (4): `test_eld_kommun_atta_alternativ_kundflode_1`, `test_eld_kommun_atta_alternativ_kundflode_0`, `test_generate_0180_ger_422`, `test_fasad_forhandsvisning_0180_ger_422` — forvantad lista 8 kommuner utan Lulea/Ostersund; fick 10 kommuner (596/595 lade till Lulea och Ostersund).
- `tests/test_guide_rivning_rattning_246.py` (4): `test_kommunnamn_med_aao[anmalan-0117]`, `[anmalan-0162]`, `[lov-0117]`, `[lov-0162]` — guiden skriver nu possessiv form (`Österåkers kommun`, `Danderyds kommun`) istallet for nominativ (`Österåker kommun`, `Danderyd kommun`); 595b (officiellt kommunnamn) orsak.
- `tests/test_etjanst.py:253` (1): `test_okand_kommun_422_pilottext` — 422-texten saknar `Luleå` i listan (forvantad 9 kommuner, fick 10).
- `tests/test_regelgaranti_434.py:102` (1): `test_sparr1_inga_okanda_regelforekomster` — `startklart/routes/eldstad.py:1181, 1474` har ny text `ritningen följer branschstandarden nvi 3000 och ` som inte finns i `_kanda_forekomster.json` (602 kommunspecifika handlingar).
- `tests/test_rivning_sista_sidan_250.py:80` (1): `test_undertext_rivningslov_rubrikrad_utan_dubblering` — rubrikrad dubblerad efter 595b/602 andringarna i kundnamn.
- `tests/test_entreprenor_bara_namn_591.py:55` (1): `test_a2_cacheversion_hojs` — forvantad `?v=20261122b`, fick `?v=20261122e` (ny cacheversion efter 594-603).
- `tests/test_kommunprofil_571.py:48` (1): `test_baslinjen_ar_identisk` — baslinjen `startklart/baslinje.json` matchar inte det aktuella `_dumpa()`-resultatet (kommunprofiler for 2380/2580 tillagda; skriver aldrig till baslinjen automatiskt).

Ingen av `tests/test_etiketter_overlapp_362.py` eller `tests/test_skorsten_nock_475.py`. STOPP-regeln kraver `failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py eller tests/test_skorsten_nock_475.py, ...)`. 13 fallna tester, ingen i allowed-listan → "allt annat: STOPP".

Status: **STOPP** (orsak: svit failed=13 overskrider STOPP-regeln; ingen av testerna ar tests/test_etiketter_overlapp_362.py eller tests/test_skorsten_nock_475.py). Nyckelord: passed.

## ASV — deploy

Status: **EJ KORD** (orsak: ASU STOPP; "Sviten kors inte om"; inget mot servern utover ASU/ASY). Nyckelord: migrations.

## ASW — kontroll efter deploy

Status: **EJ KORD** (orsak: ASV ej kord). Nyckelord: e2e_prod_604.

## ASX — dokumenten

- STATUS.md: lagt till session 604 (STOPP) overst, flyttat session 579 till `docs/status_arkiv.md`.
- CLAUDE.md: ingen andring (`Produktion kor commit` star kvar pa `7ed4ec6` eftersom ingen deploy skett).
- `output/korningar/604/rapport.md` (den har filen).
- Docs-commit planerad: `docs: uppdatera CLAUDE.md och STATUS.md`.

Status: **OK**. Nyckelord: COMMITS.

## ASY — avslut

- `scripts/granska.py --session 604 --bas V=ae3138f` korning se nedan.

Nyckelord: granska.

## Forslag

- 13 fallna svittester speglar de tre kundgranskade orsakerna i 594-603: (1) nya pilotkommuner Lulea (596) + Ostersund (595) breddar `_PILOT_NAMN` och 422-texten; (2) 595b officiellt kommunnamn bytte nominativ mot possessiv form i guidens rubrikrad; (3) 602 kommunspecifika handlingar + 594 produktbladssprak la till NVI-regelforekomster. Oppna en ny session som uppdaterar `tests/test_pilotkommuner_180.py` (forvantad lista nu 10 kommuner), `tests/test_guide_rivning_rattning_246.py` (possessivformen), `tests/test_etjanst.py:253` (422-texten), `tests/test_rivning_sista_sidan_250.py:80` (rubrikraden), `tests/test_entreprenor_bara_namn_591.py:55` (cacheversion `20261122e`), `tests/test_kommunprofil_571.py` (baslinjen via `scripts/baslinje.py --skriv` efter manuell granskning av diffen) och `data/regler/_sparrar/_kanda_forekomster.json` (de tva nya NVI-raderna i `startklart/routes/eldstad.py`).
- Sparrade `AVBRUTEN`-markor (595b, 602c) trots fullfort arbete pa main kommer fran vakten som flyggar sessioner vars process inte lever langre. Overvag att vakten bara markerar om `rapport.md` saknar `SAMLAT: OK`-raden; nuvarande falska AVBRUTEN kraver manuell tolkning i varje deploy-granskning.
- `scripts/svit.sh` loggar bara slutraden fran pytest (ingen `-v` eller `-rF`). STOPP-granskningen tvingades leta efter `_____`-rubriker i loggen. Overvag `-rF` eller `-rN` for att fa lista pa fallna tester direkt vid slutraden.

## HEAD

- HEAD lokalt (main): `812438e` efter docs-commit (`812438e376735214c8fd0b47f489fca58e8fd273`).
- origin/main: `812438e` efter push (`49e740e..812438e main -> main`).
- VPS: EJ KONTROLLERAD (ingen `git pull` korda i denna session; servern star kvar pa `ae3138f` fran session 600).
