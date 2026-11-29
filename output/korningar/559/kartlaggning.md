# Session 559 — kartlaggning (AIP)

## Grep-traffar

- `over_nock`/`nock + 1`/`1,0`/`1.0` nara skorsten (startklart + static):
  - `startklart/generators/fasadritning.py:1686-1687` — `elif d.get('skorsten_over_nock_m') is None: d['skorsten_over_nock_m'] = nvi_over` (NVI-berakning, rattvag).
  - `startklart/generators/fasadritning.py:1694-1695` — `elif d.get('skorsten_over_nock_m') is None: d['skorsten_over_nock_m'] = 1.0` (utanpaliggande; dod kod for riktiga anvandarflodet, se Forslag i rapport.md).
  - `startklart/routes/eldstad.py:295-298` — validering `0,3-3,0 m` (behalls).
  - `static/index.html:878` — `<input id='eld-skorsten-over-nock-r' type='range' ... value='1.0' ...>` (det gamla forvalet).
  - `static/index.html:879` — `<input id='eld-skorsten-over-nock-m' type='text' ... value='1,0' ...>` (det gamla forvalet).
  - `static/js/eldstad.js:2420` — `if (so) so.value = '1,0';` (nollstalls till 1,0 nar byggnad byts).
  - `static/js/eldstad.js:2422` — `if (sor) sor.value = '1.0';` (range samma).
  - Ovriga forekomster i `startklart/`/`static/` ar lasning av varden, kontroller eller matt-utritning — ingen satter en startvardet-konstant ovanfor.

## Varfor fick 556:s bilder 5,92 m?

Bilderna i `output/korningar/556/bilder/` renderades av testerna i
`tests/test_tak_fyllning_556.py` via hjalpare `_lahall_d()` och `_simple_d()`
(rader 36-50). Dessa fixtures satter **explicit** `skorsten_over_nock_m=1.0`
som indata till `_bygg_fasad_dict(...)` (positionsargument 11). Eftersom
varden inte ar `None` gar `rita_fasadritning` **inte** in i NVI-grenen pa
rad 1686-1687 utan behaller 1,0 direkt. Ritningen far da `sk_topp = nock +
1.0 = 4.92 + 1.0 = 5.92` m.

Kodvag fran indata till ritad mynningshojd:
`rita_fasadritning` (ln 1648) -> `d['skorsten_over_nock_m']` (fortsatter
oforandrat nar inte None) -> `sk_topp = round(nock + over, 2)` (ln 1814) ->
`meta['skorsten_topp_m']` (ln 1835) -> `_rita_matt_vy` (sk_topp_m
-argument) -> "Skorstenens topp 5,92 m" i ritningen.

## Finns felet aven i produktion (f464df3)?

**Nej, inte i det riktiga kundflodet.** `git diff f464df3 main --
static/index.html static/js/eldstad.js startklart/routes/eldstad.py`
ger tom output. `startklart/generators/fasadritning.py` har bara AIF/AIG-
diffar (takfyllningen fran 556). Den gamla logiken star i produktion.

Frontend skickar `skorsten_over_nock_m` **endast** nar
`_eldFasadJust.skorsten === true` (`static/js/eldstad.js:2161` och
`static/js/eldstad.js:2698`). `_eldFasadJust.skorsten` satts till `true`
forst nar anvandaren ror reglaget (`eldFasadJusterat('skorsten')`
anropas fran `oninput`). Nar inget skickas lyfter servern via NVI
(`fasadritning.py:1686-1687`). Alltsa: en vanlig kund som aldrig rort
reglaget far NVI-hojd i ritningen i prod — ingen `5,92`. Men
startvardet i input-faltet ar fortfarande `1,0` (`index.html:878-879`)
och om nagon flyttar reglaget utan att forst se ett NVI-svar skickas
`1,0`.

Testerna som bygger bilderna i 556 kallar generatorn direkt och
kringgar frontend, och drabbas darfor av 1,0. Produktionen gor det
inte. Felet finns i: frontendens startvarde (kosmetiskt + fallback
om anvandaren drar innan NVI svarat) och i `utanpaliggande`-grenen
(fasadritning.py:1694-1695).

## Berorda filer

- `static/index.html` (rad 878, 879)
- `static/js/eldstad.js` (rad 2420, 2422)
- `tests/test_hojdreglage_449.py` (rad 21, 40, 95) — testforvantningar
  pa gamla forvalet som ska bytas enligt spec.
- Nytt: `tests/test_skorsten_hojd_559.py`.
