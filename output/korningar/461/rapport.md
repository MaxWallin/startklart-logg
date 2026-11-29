# Session 461 — Rapport

Spec `output/spec/461_rattning_459.md` (3030 B). Kort dagsession pa main, ingen deploy.

## TK — baslinje

Status: OK.

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
2839bfb146ab38defc6892c848af06e49283e286
$ bash scripts/k.sh git rev-parse origin/main
2839bfb146ab38defc6892c848af06e49283e286
```

Titles-objektet och token-logik for 'okand' i `static/js/rivning.js`:

```
218:  var titles = {
219:    lov: 'Rivningslov kravs',
220:    anm: 'Rivningsanmalan',
221:    fri: 'Ingen ansokan kravs',
222:    okand: 'Kontakta kommunen',
223:  };
224:  _rvRitaBanner(legal_type, titles[legal_type], '', docs);
...
136: function _rvRakna(inom, area, lovfri, kulturhist) {
137:   var legal_type = 'okand';
139:   if (inom === null || area === null || !(area > 0)) {
140:     legal_type = 'okand';
```

Rivningens fastighetsbeteckning byggs i `startklart/generators/kontrollplan_rivning.py:96-104`:

```
96:  def generate_kontrollplan_rivning(fastighet_info, byggnad_info,
99:    trakt = fastighet_info.get('trakt', '')
100:   block = fastighet_info.get('block', '')
101:   enhet = fastighet_info.get('enhet', '')
103:   kn = (kommun_namn or fastighet_info.get('kommunnamn') or '').strip()
104:   fastighet_str = full_beteckning(trakt, block, enhet, kn)
```

`full_beteckning` i `startklart/utils/beteckning.py:4-23` gor `trakt.strip().title()`:

- `'LAHALL'.title()` -> `'Lahall'` (ASCII, inga svenska tecken bevaras)
- `'LAHALL'.title()` med A-ring/A-prick -> `'Lahall'` med a-ring/a-prick (unicode-aware)

459:s `output/e2e_459/bilder.py:53` skickade `trakt='LAHALL'` (ASCII) — darfor visade 459:s bild 'Taby Lahall 12:9'. Eldstadens 459-bild anvande `beteckning='Taby Lahall 12:9'` (med svenska tecken) som skickas direkt in och bypassar `full_beteckning`. Alltsa: 'Lahall' kom fran bilder.py-indata i 459, INTE fran koden.

Nyckelord: BASLINJE.

## TL — rattning

Status: OK for A och C.

**A. Banner-rubrik nar area saknas** — `static/js/rivning.js`:

Fore (rad 224):
```
_rvRitaBanner(legal_type, titles[legal_type], '', docs);
```

Efter (rad 224-228):
```
var lokalTitle = titles[legal_type];
if (legal_type === 'okand' && inom !== null && !(area > 0)) {
  lokalTitle = '\u00c3\u20ac V\u00c3\u20ac lj byggnad p\u00c3\u20ac  kartan eller ange byggnadsarea';
}
_rvRitaBanner(legal_type, lokalTitle, '', docs);
```

(I koden anvands unicode-escapes `\u00e4` `\u00e5`.) Samma logik efter server-fetch (rad 249-259): om `tok==='okand'` och `data.reason` innehaller 'Valj byggnad pa kartan eller ange byggnadsarea' (med svenska tecken), byt `sTitle` till den meningen och tom `sReason`. Vet ej (inom=null): oforandrat, behaller `titles.okand = 'Kontakta kommunen'` + reason fran resolver. Ikonen (icons.okand, graa cirkel + utropstecken) oforandrad for alla fall.

**C. Fastighetsbeteckning** — ingen kodandring. `full_beteckning` ar korrekt. 459:s bilder.py-indata var ASCII `'LAHALL'`. Session 461:s bild tas via `/api/generate/kontrollplan_rivning` med JSON som har `"trakt": "LAHALL"` med A-prick (unicode), sa att `full_beteckning` producerar 'Taby Lahall 12:9' med svenska tecken.

Nyckelord: rubrik.

## TM — tester, bilder, avslut

Status: OK.

Tillatna teständringar (fil:rad gammal -> ny):

- `tests/test_rivning_ui_439.py:174-187` — i `test_vet_ej_ber_kontakta_kommunen` lagg till `assert data['title'] == 'Kontakta kommunen'` (fore stod bara reason-assert). Beslut: spec-del A kraver att vet-ej-rubriken fortsatter sta `Kontakta kommunen`, sa testet gor nu bade title- och reason-assert.
- `tests/test_rivning_ui_439.py:190-209` (nytt test) — `test_area_saknas_rubrik_blir_valj_byggnad_och_tom_brodtext[ja|nej]` (parametrized). Satter `rv-area=0` for bada plan-val, asserta `data['token']=='okand'`, `data['title']=='Valj byggnad pa kartan eller ange byggnadsarea'`, `data['reason']==''`. Beslut: spec-del A kraver bytt rubrik + tom brodtext.

Testkorning med lokal server:

```
$ bash scripts/k.sh python3 -m pytest tests/test_firma_bock_459.py tests/test_rivning_ui_439.py tests/test_rivning_lagrum_436.py tests/test_rivning_area_449.py tests/test_kontrollplan_layout_450.py tests/test_kontrollplan_facit_406.py tests/test_regelgaranti_434.py tests/test_kundguide_rivning_244.py tests/test_docs_storlek.py -v
...
================= 116 passed, 5 warnings in 134.91s (0:02:14) ==================
```

Pytest-slutrad: `116 passed, 5 warnings in 134.91s`. 0 failed, inga nya skipped. Separata Playwright-slutrader fanns inte — Playwright-testerna i test_rivning_ui_439 kors som del av pytest-sviten.

Bilder i `output/e2e_461/` (lokal server, Leaflet mockad for banner):

- `rivning_utan_area.png` (Playwright 420x900 viewport, clip ~418x400): visar graa cirkel-ikon med utropstecken + fetstil-rubrik `Valj byggnad pa kartan eller ange byggnadsarea` (svenska tecken korrekta). INGEN brodtext. Banner-innerText fran Playwright: `'Valj byggnad pa kartan eller ange byggnadsarea'`.
- `rivning_vet_ej.png` (Playwright 420x900 viewport, clip ~418x400): samma graa ikon + fetstil-rubrik `Kontakta kommunen` + brodtext `Vi kan inte avgora automatiskt om rivningslov eller rivningsanmalan kravs. Kontakta kommunen for besked innan rivning paborjas.`. Banner-innerText: `'Kontakta kommunen\\nVi kan inte avgora automatiskt om rivningslov eller rivningsanmalan kravs. Kontakta kommunen for besked innan rivning paborjas.'`.
- `kontrollplan_rivning_sida1.png` (120 dpi, via riktiga `/api/generate/kontrollplan_rivning` med JSON-body `{"trakt": "LAHALL"...}` dar LAHALL har A-prick och kommun_kod 0160 = Taby): A4 portratt med blaa header `Kontrollplan -- Rivning` + underrubrik `Enligt PBL 10 kap. 6-8 paragraf`. Fastighetsraden lyder ordagrant: `Fastighet: Taby Lahall 12:9` (med a-prick i Taby och a-prick+a-ring i Lahall — korrekta svenska tecken, jamfor eldstadens kontrollplan). Byggnadstyp: Garage. 12 kontrollpunkter med blaa bock-symbol i vanstra kolumnen. Underskrifter nederst (Byggherre + Datum: 2026-11-09, Kontrollansvarig (om aktuellt) + Certif.nr: ___). Sida 1 av 1.

Commit och push:

```
$ bash scripts/k.sh git add STATUS.md docs/status_arkiv.md static/js/rivning.js tests/test_rivning_ui_439.py
$ bash scripts/k.sh git commit -m "461: ratta rivningens banner-rubrik ..."
[main 5984e18] 461: ratta rivningens banner-rubrik nar area saknas + STATUS-dokumentation
 4 files changed, 51 insertions(+), 11 deletions(-)
$ bash scripts/k.sh git push origin main
   2839bfb..5984e18  main -> main
```

STATUS.md: 19155 B (< 20000). Session 461 overst, 455 arkiverad till docs/status_arkiv.md.

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh stop
(stoppad)

$ bash scripts/k.sh python3 scripts/granska.py --session 461 --bas 2839bfb146ab38defc6892c848af06e49283e286
SKREV /Users/max/StartKlart/output/granskning/461.md
```

Granskningsfil `output/granskning/461.md` finns. Rapporterar inga PRODUKTIONSKOMMANDON, inga SAKERHET-fel, inga oloesta FALLNA KOMMANDON. Tre felsokningssteg syns i loggen (bilder.py 1:a koerningen letade PDF under fel OUTPUT_DIR, grep efter felaktig config.py-sokvaeg som ligger i config/ istallet, ls efter borttagen session-dir) + git add med output/ som ignoreras — alla fangade och korrigerade.

Nyckelord: granska.

## Forvantat vs faktiskt (spec-delar)

| Del | Forvantat | Faktiskt |
|-----|-----------|----------|
| A | Area saknas (plan ja/nej): rubrik `Valj byggnad pa kartan eller ange byggnadsarea`, tom brodtext | OK — bild `rivning_utan_area.png` + nytt UI-test parametrized pa `ja|nej` |
| A | Vet ej: behaller rubrik `Kontakta kommunen` | OK — bild `rivning_vet_ej.png` + utokat test |
| A | Samma ikon som idag | OK — `icons[okand]` oforandrad |
| C | Lahall fran kod eller indata? | Fran indata (459 bilder.py `trakt='LAHALL'` ASCII). Ingen kodandring. |
| C | Bild tas med 'LAHALL 12:9' (med A-prick) via riktiga flodet | OK — `kontrollplan_rivning_sida1.png` visar `Fastighet: Taby Lahall 12:9` (med svenska tecken) via `/api/generate/kontrollplan_rivning` |

## HEAD lokalt och origin/main

- HEAD lokalt: `5984e18f52e6258826cce63b4c17a61d059eed7e`
- origin/main: `5984e18f52e6258826cce63b4c17a61d059eed7e`

(VPS ej kontrollerad per specens rapportrad.)

## Forslag

1. `output/e2e_461/bilder.py` har inget fallback for att hitta OUTPUT_DIR — om `STARTKLART_OUTPUT_DIR` satts eller `_SRC` andras bryts skriptet. En hjalpare som hamtar OUTPUT_DIR fran serverns `/api/config` (eller liknande) skulle gora framtida bilder-skript robustare.
2. `rb-reason`-elementet finns kvar i DOM aven nar `sReason=''`, vilket ger en tom div som sprider marginal. Kan forbattras om det visar sig stora visuellt genom att dolja elementet med CSS nar det ar tomt.
