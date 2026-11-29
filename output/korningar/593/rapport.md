# Session 593 — Deploy av 589, 590, 591 + 7034fee (svit.sh KUNDFLODE=1-vagran)

Spec `output/spec/593_deploy_589_591.md` (4012 B, verifierad). Max DEPLOY_GODKAND 2026-11-22. V = `ebff6aa` (585 ARC git pull, bara docs efter f90089d). HEAD lokalt vid start = origin/main = `e5321be`.

## AQZ — forkontroll

- **Koen:** OK. `output/ko/588,589,590,591,592` alla KLAR. Rapportens sista rad:
```
==> /Users/max/StartKlart/output/korningar/588/rapport.md <==
SAMLAT: OK

==> /Users/max/StartKlart/output/korningar/589/rapport.md <==
SAMLAT: OK

==> /Users/max/StartKlart/output/korningar/590/rapport.md <==
SAMLAT: OK

==> /Users/max/StartKlart/output/korningar/591/rapport.md <==
SAMLAT: OK

==> /Users/max/StartKlart/output/korningar/592/rapport.md <==
SAMLAT: OK
```

- **git log --oneline V..HEAD (V=ebff6aa):**
```
e5321be Produktinfo: doktyp produktblad + skordare (592)
65c7ff1 Entreprenor: bara foretagsnamn (591)
488b1fc Fasad: A-matt projicerat per fasad (590)
ec7fbd0 Fasadvarningen visar varfor (589)
7034fee Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)
```
5 commits, alla tillhor 589/590/591/592 eller nattserien 587 (7034fee). Inga docs-commits. OK.

- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
 migrations/006_doktyp_produktblad.sql | 10 ++++++++++
 1 file changed, 10 insertions(+)
```
Exakt `migrations/006_doktyp_produktblad.sql` enligt spec. OK.

- **Migrationer vid start:** `grep migrate` i startklart/server.py:
```
startklart/server.py:48:        _log.error('OKORDA MIGRATIONER \u2014 kor scripts/migrate.py: %s', ', '.join(okorda))
```
Bara logging, ingen auto-korning. (Dockerfile finns ej lokalt pa host; docker-compose.yml finns inte lokalt heller — projektets compose-filer ligger pa VPS.) OK (utifran server.py).

- **git stash list:**
```
(tomt)
```

- **Lokal port 8000 fore svit:** ingen server lyssnar (`lsof -iTCP:8000 -sTCP:LISTEN` tomt). OK.

- **Sviten** (bash scripts/svit.sh 593, EXAKT EN GANG; `grep -c "FAS A START" /tmp/svit_593.log` = 1):
```
FAS A RESULTAT: passed=4039 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4115 failed=1 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=1 errors=0
```
Fas A slutrad: `1 failed, 4039 passed, 9 skipped, 51 warnings in 1526.56s (0:25:26)`.
Fas B1 slutrad: `74 passed, 22 warnings in 116.86s (0:01:56)`.
Fas B2 slutrad: `2 passed in 9.51s`.
passed=4115 > 3930 (OK). failed=1.

- **Failat test** (INTE test_etiketter_overlapp_362):
```
tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js
AssertionError: Saknade fd.append i JS for eldstadrouten:
    ['montor_orgnr', 'montor_namn', 'montor_telefon', 'montor_epost']
```
Routen `startklart/routes/eldstad.py:586-589` deklarerar fortfarande `montor_orgnr/montor_namn/montor_telefon/montor_epost` som `Form(None)`, men 591 tog bort motsvarande `fd.append(...)` i `static/js/eldstad.js`. Kontraktstestet upptacker mismatchen.

- **Separat grona efter sviten:** EJ KORD (STOPP i sviten).

Status: **STOPP** (fail i test_frontend_kontrakt.py::test_alle_eldstad_params_i_js, inte test_etiketter_overlapp_362; passed=4039 raknas). Nyckelord: passed.

## ARA — deploy

**EJ KORD.** AQZ STOPP — inget mer mot servern. Nyckelord: migrations (ej tillampligt).

## ARB — kontroll efter deploy

**EJ KORD.** Ingen deploy. Nyckelord: e2e_prod_593 (ej tillampligt).

## ARC — dokumenten

**EJ KORD.** Rapporten skrivs till `output/korningar/593/rapport.md` enligt promptens krav, men STATUS.md/CLAUDE.md uppdateras inte efter en avbruten deploy. Nyckelord: COMMITS (ej tillampligt).

## ARD — avslut

- **`scripts/granska.py --session 593 --bas ebff6aa`:**
```
SKREV /Users/max/StartKlart/output/granskning/593.md
```

Nyckelord: granska.

## Forslag

- 591 tog bort `fd.append('montor_orgnr'/'montor_namn'/'montor_telefon'/'montor_epost')` i `static/js/eldstad.js` utan att ta bort motsvarande `Form(None)`-parametrar i `startklart/routes/eldstad.py:586-589` (och deras internbruk i raderna 862-865, 1432-1435). Kontraktstestet `test_frontend_kontrakt.py::test_alle_eldstad_params_i_js` upptacker detta. Darav 591:s fail i Fas A. Lampligt att oppna en 594-ko dar antingen (a) parametrarna tas bort ur routen om ingen bakatkompatibilitet behovs, eller (b) de behalls men undantas fran kontraktstestet med en motivering i testet.
- Kontraktstestet borde idealt ha slagit redan vid KO 591. Verifiera att 591 kordes mot aktuell huvudlinje innan merge och att ingen `-k` eller `-m` filtrerade bort `test_alle_eldstad_params_i_js`.
- STOPP-regeln fran spec `passed >= 3930; test_etiketter_overlapp_362 far omkoras` saknar explicit regel for andra enstaka fails. Efter 554 har sviten hamnat i STOPP tre ganger pa andra testnamn (jag loggar inte tidigare gangerna hos mig, men regeln bor skrivas som "failed == 0 ELLER (failed==1 och namn == test_etiketter_overlapp_362)" sa att tolkningen blir sjalvklar for framtida sessioner).

## HEAD

- HEAD lokalt (main): `e5321be` (ingen ny docs-commit; ARA/ARC ej kord).
- origin/main: `e5321be`.
- VPS: EJ KONTROLLERAD (ARA ej kord; promptens VPS-rad skulle hamtas ur ARC git pull, som inte kordes).
