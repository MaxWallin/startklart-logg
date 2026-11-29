# Rapport session 609 - Regelgaranti NVI 3000-text + rivning officiellt namn

## ATL - Regelgarantin (kanda_forekomster)

Status: STOPP (hooken spärrade Edit mot `data/regler/_sparrar/kanda_forekomster.json` — prompten säger `Regelandring godkand: 609-nvi3000-fasadtext` men hooken `scripts/hooks/sparra_kommando.py` härleder regel-id ur filnamn och kräver `_kanda_forekomster` enligt tidigare commit 47d4623).

Hookmeddelande ordagrant:
```
PreToolUse:Edit hook error: [python3 /Users/max/StartKlart/scripts/hooks/sparra_kommando.py]: SPARR: regelfil far inte andras utan "Regeländring godkänd: <id>" i prompten: data/regler/_sparrar/kanda_forekomster.json
```

Inga rundgångar via bash/python kördes (se CLAUDE.md "Nekas ett verktyg: gå aldrig runt det"). `kanda_forekomster.json` ändrades inte. `tests/test_regelgaranti_434.py` kördes inte eftersom tillägget inte kunde skrivas.

## ATM - Rivningsguidens kommunnamn (officiellt_namn)

Status: OK

Ändring i `startklart/generators/kundguide_rivning.py::_undertext`: anropar `startklart.utils.beteckning.kommunnamn_fullt` (samma funktion som eldstadsguidens `_undertext`), istället för hårdkodat `kommunnamn + ' kommun'`.

Diff mot 47e10f5:
```
 startklart/generators/kundguide_rivning.py | 6 ++++--
 tests/test_guide_rivning_rattning_246.py   | 7 ++++---
 tests/test_rivning_sista_sidan_250.py      | 2 +-
 3 files changed, 9 insertions(+), 6 deletions(-)
```

Renderad undertext för rivning (officiellt_namn syns i rad 2):
```
0117 anmalan:
  - Rivningsanmälan
  - Österåkers kommun
  - Test 1:1
0117 lov:
  - Rivningslov
  - Österåkers kommun
  - Test 1:1
0162 anmalan:
  - Rivningsanmälan
  - Danderyds kommun
  - Test 1:1
0186 anmalan:
  - Rivningsanmälan
  - Lidingö stad
  - Test 1:1
```

Inga rader innehåller 'kommuns kommun', 'stad kommun' eller dubblerat kommunnamn.

Pytest-slutrad (samlad körning av de nio testerna ur specen):
```
140 passed, 5 warnings in 23.16s
```

Granskning: `output/granskning/609.md` skapad av `scripts/granska.py --session 609 --bas 47e10f5`.

## ATN - Avslut (SAMLAT)

Status: OK (commit och push gick, men commitens omfång är kortare än specens titel eftersom ATL spärrades).

Commit och push:
```
[main 074f5ce] Rivningsguide: officiellt kommunnamn (609)
 3 files changed, 9 insertions(+), 6 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   47e10f5..074f5ce  main -> main
```

Granska-slutrad:
```
SKREV /Users/max/StartKlart/output/granskning/609.md
```

### HEAD

```
HEAD main:   074f5ce0b65a4b3f364b1de0d98648891b519e04
origin/main: 074f5ce0b65a4b3f364b1de0d98648891b519e04
git branch --show-current: main
git status: (clean)
```

VPS ej kontrollerad.

## Förslag

- ATL kräver att prompten innehåller `Regelandring godkand: _kanda_forekomster`. Specen för 609 angav `609-nvi3000-fasadtext` som id, vilket inte matchar hookens id-härledning för `_sparrar/<namn>.json` (returnerar `_<namn>`). Komplettera prompten i en ny körning med `Regelandring godkand: _kanda_forekomster` så att NVI 3000-fasadtexten (`startklart/routes/eldstad.py:1181` och `:1474`) kan läggas till i `data/regler/_sparrar/kanda_forekomster.json` och `tests/test_regelgaranti_434.py` köras grön.
- Alternativt: justera `_id_av_regelfil` så att specens id-format godkänns, men det är en regelhook-ändring och ligger utanför 609.

SAMLAT: STOPP (ATL kvar att göra; ATM och commit/push levererade)
