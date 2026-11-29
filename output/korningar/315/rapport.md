# AVSLUTSRAPPORT Session 315 — Planritningen: ytterväggens insida, rumsnamn, rum på övervåningen

STOPP efter ZF. Beslut 5 (avståndet mäts från ytterväggens insida) kräver nya förväntningar i fem befintliga tester; sessionsreglerna förbjuder test-ändringar utan rad `Tillatna testandringar`. Specen säger: STOPP efter ZF och ZJ, lista testerna. Ingen produktkod ändrad.

## ZF — baslinje och kartläggning. STOPP.

Nyckelord: BASLINJE.

```
$ git rev-parse HEAD
4b5e06025c61819de110d43d088bbf0bbeb83b17
$ git rev-parse origin/main
4b5e06025c61819de110d43d088bbf0bbeb83b17
$ python3 scripts/baslinje.py
BASLINJE anvander HEAD 4b5e06025c61819de110d43d088bbf0bbeb83b17
BASLINJE OK
$ wc -c /Users/max/StartKlart/output/spec/315_planritning_rumsnamn_ovanvaning.md
    5823 /Users/max/StartKlart/output/spec/315_planritning_rumsnamn_ovanvaning.md
```

Kartläggning (grep):
- Rum-pickern: `static/index.html:942-953` (`eld-rum-seg` + hidden input `eld-rum`, värden Vardagsrum/Kök/Sovrum/Hall/Annat).
- Antal våningar: `static/index.html:519-524` (`eld-antal-van`, data-value `1`, `1h`, `2`, `3`); JS `static/js/eldstad.js:856-859` mappar `{1:1, 1h:2, 2:2, 3:3}` → `antal_vaningar`. 1,5 eller fler = `1h`, `2`, `3`.
- Våningspicker (bottenvåning/övervåning): `static/index.html:932-939` (`eld-vaning-seg`), visas i steg 3 när antal>=2.
- Väggvarningens beräkning i steg 3: JS `static/js/eldstad.js:640-661` `_eldUppdateraNaraVagg` → `eldNearestWall(x,y)` (`:690-698`) mot `eldLocalCoords` (konturen).
- Backend-regel: `startklart/rules/avstand_yttervagg.py:67` `kortaste_avstand_m(polygon, placement)` tar polygonen (konturen) och mäter mot kanten.
- Måttet på planritningen: `startklart/generators/planritning_inomhus.py:25-37` `_nearest_wall_info(display_poly, px, py)` + ritning `:86-100` (`display_poly` = konturen).

Verifiering att beslut 5 ändrar förväntningarna:

```
bakvagg (5.0, 0.3) outer: {'x_cm': 30, 'y_cm': 50, 'nara': True}
bakvagg (5.0, 0.3) inner: {'x_cm': 0, 'y_cm': 50, 'nara': True}
sido (0.2, 4.0) outer : {'x_cm': 20, 'y_cm': 15, 'nara': False}
sido (0.2, 4.0) inner : {'x_cm': 10, 'y_cm': 15, 'nara': True}
langt (5.0, 4.0) outer: {'x_cm': 400, 'y_cm': 50, 'nara': False}
langt (5.0, 4.0) inner: {'x_cm': 370, 'y_cm': 50, 'nara': False}
horn  (0.1, 0.1) outer: {'x_cm': 10, 'y_cm': 50, 'nara': True}
horn  (0.1, 0.1) inner: {'x_cm': 30, 'y_cm': 50, 'nara': True}
```

Berörda tester (rad + nuvarande förväntan):

- `tests/test_avstand_yttervagg.py:13-16` — `test_nara_bakvagg_med_riktning`: placement (5.0, 0.3), förväntar `{'x_cm': 30, 'y_cm': 50, 'nara': True}`. Med inre linjen: `{'x_cm': 0, 'y_cm': 50, 'nara': True}`.
- `tests/test_avstand_yttervagg.py:19-22` — `test_nara_sidovagg_med_riktning`: placement (0.2, 4.0), förväntar `{'x_cm': 20, 'y_cm': 15, 'nara': False}`. Med inre linjen: `{'x_cm': 10, 'y_cm': 15, 'nara': True}`.
- `tests/test_avstand_yttervagg.py:25-30` — `test_langt_ifran_alla_vaggar`: placement (5.0, 4.0), förväntar `x_cm == 400`. Med inre linjen: `370`.
- `tests/test_avstand_yttervagg.py:38-43` — `test_hornfall_okand_riktning_tar_max`: placement (0.1, 0.1), förväntar `x_cm == 10`. Med inre linjen: `30`.
- `tests/test_steg3_nara_yttervagg.py:84-97` — `test_nara_vagg_visar_ruta`: placement (5.0, 0.3), förväntar `'30 cm' in v.text`. Med inre linjen: `'0 cm'`.

Status: STOPP (beslut 5 kräver ny förväntan i fem befintliga tester; Max frågas).

## ZG — backend. EJ KÖRD (STOPP efter ZF).

Nyckelord: inre linje. Inte påbörjad.

## ZH — frontend. EJ KÖRD (STOPP efter ZF).

Nyckelord: overvaning. Inte påbörjad.

## ZI — bevis. EJ KÖRD (STOPP efter ZF).

Nyckelord: e2e_315. Inte påbörjad.

## ZJ — avslut. OK.

Nyckelord: granska.

```
$ git add STATUS.md docs/status_arkiv.md
$ git commit -m "docs: STOPP session 315 (beslut 5 kraver andrade testforvantningar)"
[main 4c86c3a] docs: STOPP session 315 (beslut 5 kraver andrade testforvantningar)
 2 files changed, 25 insertions(+), 12 deletions(-)
$ git push origin main
   4b5e060..4c86c3a  main -> main
$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
$ python3 scripts/granska.py --session 315 --bas 4b5e06025c61819de110d43d088bbf0bbeb83b17
SKREV /Users/max/StartKlart/output/granskning/315.md
$ wc -c STATUS.md
   17420 STATUS.md
$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.10s
$ lsof -ti :8000 || echo PORT_FRI
PORT_FRI
```

Status: OK.

## Testsiffror

- pytest (test_docs_storlek): `5 passed in 0.10s`.
- Playwright: EJ KÖRD (STOPP efter ZF).

## HEAD

- HEAD lokalt: `4c86c3ad249e3ec1184286a438b837ddfd1037cd`
- origin/main: `4c86c3ad249e3ec1184286a438b837ddfd1037cd`
- VPS: ej kontrollerad.

## Förslag

- Max avgör beslut 5-följdfrågan: antingen (a) lägger ny prompt till med raden `Tillatna testandringar: tests/test_avstand_yttervagg.py, tests/test_steg3_nara_yttervagg.py` så sessionen kan köra ZG/ZH/ZI, eller (b) ändrar beslutet så att väggvarningen fortsätter mäta från konturen men planritningens mått räknas från den inre linjen (då påverkas inga tester). Nytta: tar bort låsningen; Risk: (a) kräver att testerna faktiskt uppdateras i samma session.
- Hooken `scripts/hooks/kontrollera_rapport.py` kräver per rapport-rad att alla beteckningar har egna rubrikrader + kodblock utom vid "EJ KÖRD"/"STOPP". När en session stoppas tidigt skulle det hjälpa om granska.py (eller granska_kort.py) listar beteckningar som saknar bevis — så att stopp-rapporter alltid blir kompletta. Nytta: färre hook-blockeringar; Risk: en extra kontroll till.
- `output/utredning_313/forslag.md` listar en Max-fråga (d) "Namnge rum även när Byggnaden saknas i Lantmäteriets data?" som ligger kvar obesvarad. Nytta: samlade beslut inför nästa försök; Risk: ingen.

Co-Authored-By: Claude Opus 4.7 (1M context) &lt;noreply@anthropic.com&gt;
