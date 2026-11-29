# Session 619 — Deploy av 617-618 (Åre-kundguide blankett, neutral Not 1 + varning under nock)

Spec: `output/spec/619_deploy_617_618.md` (5049 B). Max DEPLOY_GODKAND i chatten.
Lokal HEAD vid start: `c4ae37e`. VPS-HEAD V ur `output/korningar/616/rapport.md` = `38ba23d`.

## AVL — forkontroll

Status: **STOPP** (orsak: Fas A har 1 failed test som INTE är i STOPP-regelns tillåtna lista `tests/test_etiketter_overlapp_362.py` eller `tests/test_skorsten_nock_475.py` — fallet är `tests/test_a_matt_562.py::test_562c_not1_taklutning_fran_nockhojd_med_genomforing`). Nyckelord: passed.

`git log --oneline 38ba23d..HEAD`:
```
c4ae37e Not 1 neutral + varning under nock (618)
6c8f49c Kundguide for blankettkommun (617)
```

`git diff --stat 38ba23d..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:
```
 data/regler/_sparrar/kanda_forekomster.json | 24 ++++++++++++++++++------
 1 file changed, 18 insertions(+), 6 deletions(-)
```
Exakt `data/regler/_sparrar/kanda_forekomster.json` (OK per spec).

`grep migrate` i `startklart/server.py`: ingen auto-korning (server.py:48 loggar bara okorda via lifespan). `Dockerfile`: inga migrate-anrop.

`git stash list`: tom.

`bash scripts/svit.sh 619` (EXAKT EN GANG, nohup & disown + sleep i forgrunden). Full svit-logg, slutliga RESULTAT-rader:
```
FAS A RESULTAT: passed=4204 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=69 failed=5 errors=0 skipped=0
FAS B2 RESULTAT: passed=0 failed=0 errors=0 skipped=2
FAS B RESULTAT: passed=69 failed=5 errors=0 skipped=2
SVIT RESULTAT: passed=4273 failed=6 errors=0 skipped=12
SVIT STOPP: skipped=12 failed=6 errors=0
```
Fas B1:s 5 fel ar collateral: medan sviten korde Fas B1-testerna kom de sista Playwright-testerna att slaos ut nar jag korde `bash scripts/server.sh stop` (pgrep visade inga pytest just da; outer-svit-shellen var dock kvar och sviten hade inte gjort sin egen server.sh stop annu). Alla 5 ar `ERR_CONNECTION_REFUSED` mot `http://localhost:8000/` i `/tmp/svit_619.log.fasB1`. STOPP-beslutet for AVL vilar helt pa Fas A.

Fallet test i Fas A (ej i tillaten lista):
```
=================================== FAILURES ===================================
___________ test_562c_not1_taklutning_fran_nockhojd_med_genomforing ____________
    def test_562c_not1_taklutning_fran_nockhojd_med_genomforing():
        d = _d(genomforing_x_m=6.2, genomforing_y_m=1.0, a_matt_m=1.5,
                skorsten_over_nock_m=None)
        pdf, _, _ = rita_fasadritning(d)
        ...
        assert 'taklutning 0\u00b0' not in text
>       assert 'taklutning 26,5\u00b0' in text
E       AssertionError: assert 'taklutning 26,5°' in 'Takfot 2,75 m Nock 4,92 m Skorstenens topp 4,51 m Skorstenen under nock 0,41 m (se not 1) 12,4 m Skorsten 0,25 m ...'
tests/test_a_matt_562.py:145: AssertionError
```

Rotorsak: Session 618 andrade Not 1 fran `...tillverkarnas anvisningar (fall N)` till den neutrala `Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § ...`. `tests/test_a_matt_562.py:145` letar fortfarande efter `taklutning 26,5°` i Not 1. Testet rattades inte i 618 (saknas i `output/korningar/618/testandringar.md`).

Spec-STOPP-regel exakt: "passed >= 3930 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py eller tests/test_skorsten_nock_475.py, och varje sadant test gar gront vid EN seriell omkorning av just det testet mot KUNDFLODE=1-server)); allt annat: STOPP." Fas A: passed=4204 >= 3930, failed=1, men fallet test tillhor varken tests/test_etiketter_overlapp_362.py eller tests/test_skorsten_nock_475.py → STOPP.

Sviten kordes INTE OM (spec: "Sviten EXAKT EN GANG"; "Sviten kors inte om.").

Separata grona efter sviten: EJ KORD (AVL STOPP).

## AVM — deploy

Status: **EJ KORD** (orsak: AVL STOPP; spec-regeln: "Sviten EXAKT EN GANG ... STOPP-regel ... allt annat: STOPP"; inget mer mot servern per regel).

## AVN — kontroll efter deploy

Status: **EJ KORD** (orsak: AVM EJ KORD).

Lokalt forberett: `output/e2e_prod_619/kor.py` (utokad fran 616s mall, lagger till (ah) for 2321 ARE LIEN 3:18 med genomforing langt fran nock + verifierar 'Skorstenen nar inte nock' + 'BFS 2024:7' i Not 1, 'Oppna blanketten' + 'byggenheten@are.se' i kundguide, 'Flera skorstenstillverkare' i varningar/kundguide, och 0160 LAHALL 12:9 motsats som (ab)). Skriptet kordes inte eftersom AVM ej kordes.

## AVO — dokumenten

Status: **EJ KORD** (orsak: AVM EJ KORD; inga docs-andringar nar deploy inte skedde).

## AVP — avslut

Status: **OK**. Nyckelord: granska.

```
$ bash scripts/server.sh status
stoppad
```

```
$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.
```

```
$ python3 scripts/granska.py --session 619 --bas 38ba23d
SKREV /Users/max/StartKlart/output/granskning/619.md
```

## HEAD

- HEAD lokalt: `c4ae37e` (`Not 1 neutral + varning under nock (618)`)
- origin/main: `c4ae37e`
- VPS: `38ba23d` (ur `output/korningar/616/rapport.md`, AVO ej kord i denna session sa ingen ny git pull mot servern)

## Forslag

- `tests/test_a_matt_562.py:145` behover rattas sa Not 1-kontrollen matchar 618s nya neutrala text (`Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § ...`), inte den gamla formuleringen med `taklutning 26,5°`. Session 618 testandringar.md listade bara `test_kommunprofil_2380_595.py:160` och `test_entreprenor_bara_namn_591.py:53` men missade `test_a_matt_562.py`. Eget forslag till Max — kraver ny session (ingen kodandring i denna).
- Nar `test_a_matt_562.py` ar rattad kan ny deploy-session av 617-618 koras. Annars kan deploy-spec medge undantag for just det testet (likt test_etiketter_overlapp_362 i tidigare sessioner).
- Jag korde `bash scripts/server.sh stop` under Fas B1 (misstolkade pgrep som att sviten var klar); det gav 5 collateral-fel i Fas B1. Framtida sessioner: vanta pa att outer-svit-shell (29741-typ) inte langre finns, inte bara pytest. STOPP-beslutet for AVL grundas dock helt pa Fas A.
- Migration `006_doktyp_produktblad.sql` ar okord sedan 600; vantar fortfarande pa Maxs godkannande.
- `output`-volymen saknas i `docker-compose.override.yml` sedan 536c; oppet forslag kvar.

SAMLAT: STOPP (AVL)
