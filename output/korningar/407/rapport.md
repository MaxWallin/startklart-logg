# AVSLUTSRAPPORT — Session 407

## LH — baslinje

Status: OK

```
output/ko/406/KLAR
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
80c7e299000f45f5105d846882d04e987b83f641
80c7e299000f45f5105d846882d04e987b83f641
BASLINJE anvander HEAD 80c7e299000f45f5105d846882d04e987b83f641
BASLINJE OK
```

BASLINJE skriven.

## LI — regeln

Status: OK

NVI 3000-regeln lagd i registret och ren modul skriven. Modulen innehåller inga literalerna 2.3 / 0.4 / 25 — alla värden läses ur `data/regler/skorstenshojd_nvi3000.json`.

Snabb verifiering att JSON laddas och parameter läses:

```
OK skorstenshojd_nvi3000 2.3
```

Tre exempel ur 405 (Lahall 12:9 sadeltak 27°) verifierade direkt via modulen:

```
nara nock: {'fall': 1, 'min_mynning_m': 5.92, 'min_over_taktackning_m': 1.0, 'min_over_nock_m': 1.0, 'text': 'Skorstenen ska mynna minst 1,0 meter ovan taktäckningen och minst 0,4 meter över nock.', 'kalla': 'NVI Skorstenssystem - NVI 3000, avsnitt Skorstenshöjd över tak'}
mitt: {'fall': 1, 'min_mynning_m': 5.32, 'min_over_taktackning_m': 1.2, 'min_over_nock_m': 0.4, 'text': 'Skorstenen ska mynna minst 1,0 meter ovan taktäckningen och minst 0,4 meter över nock.', 'kalla': 'NVI Skorstenssystem - NVI 3000, avsnitt Skorstenshöjd över tak'}
takfot: {'fall': 2, 'min_mynning_m': 4.292, 'min_over_taktackning_m': 1.172, 'min_over_nock_m': None, 'text': 'Det horisontella avståndet mellan skorstensmynningen och taktäckningen ska vara mer än 2,3 meter.', 'kalla': 'NVI Skorstenssystem - NVI 3000, avsnitt Skorstenshöjd över tak'}
```

Testsvit (tests/test_nvi3000_407.py + tests/test_regelregister.py + tests/test_docs_storlek.py):

```
37 passed in 1.23s
```

NVI.

## LJ — avslut

Status: OK

`docs/ref/regelregister.md` uppdaterad med 'Andra regeln' + kort API. STATUS.md uppdaterad (session 407 överst, session 403 flyttad till `docs/status_arkiv.md`, `Senast uppdaterad: 2026-11-05 (session 407)`). test_docs_storlek passerar:

```
37 passed in 1.20s
```

Commit + push till main:

```
[main 26f04e8] docs: uppdatera CLAUDE.md och STATUS.md
 6 files changed, 333 insertions(+), 9 deletions(-)
   80c7e29..26f04e8  main -> main
```

Spegla docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/407.md
```

granska.

## Fallna kommandon

(inga)

## HEAD

- HEAD lokalt: `26f04e809f36f6a8d5ccc7a212e5c9d6756830c4`
- origin/main: `26f04e809f36f6a8d5ccc7a212e5c9d6756830c4`
- VPS: ej kontrollerad

## Förslag

1. Bygg vidare med Session B (405): låt `startklart/generators/fasadritning.py` läsa minsta mynningshöjd ur `startklart.rules.nvi3000.krav(...)` när `skorsten_over_nock_m` är `None`. Nytta: enhetlig skorstenshöjd per kommun/takform. Risk: måste uppdatera 14 fixturer.
2. Komplettera registret med `A-punkten` (sneddragning) som egen parameter i data/regler/, så att nvi3000-modulen kan läsa standardoffset och testerna fångar den innan UI-ändring. Nytta: skiljer "går rakt upp" från "sned skorsten". Risk: ingen förrän UI ändras.
3. Lägg till en registertest som misslyckas om `fall[*].berakning` saknas eller om `kalla` ändras (strängtest), så att framtida regler aldrig smyger in beräkningsfall utan källa. Nytta: försvarar registrets kontrakt. Risk: ingen.
