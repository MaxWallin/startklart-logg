# Rapport 618 — Skorsten under nock: neutral Not 1 + varning till montoren

## AVI — Ritningen

Status: OK

Not 1 skrivs om: hanvisning till 'tillverkarnas anvisningar (fall N)' tas bort. Nytt neutralt tal med BFS 2024:7 + uppnadd hojd over taktackning.

`startklart/generators/fasadritning.py:1323-1334` — `_bygg_not1_text()` returnerar nu:

```
Not 1: Skorstenen når inte nock (X m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: Y m över taktäckningen.
```

Verifiering: Tre fasadritningar renderade med den nya koden (fasad blad 1 @ 120 dpi):

- `output/korningar/618/bilder/lien_fasad_blad1.png` (Åre LIEN 3:18, fall 2, 0,37 m under nock):

```
Not 1 Skorstenen når inte nock (0,37 m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: 1,2 m över taktäckningen.
```

- `output/korningar/618/bilder/lahall_fasad_blad1_nv.png` (Täby LAHÄLL 12:9 NV-placering fran 612, fall 2, 0,67 m under nock):

```
Not 1 Skorstenen når inte nock (0,67 m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: 1,2 m över taktäckningen.
```

- `output/korningar/618/bilder/lahall_fasad_blad1_so.png` (Täby LAHÄLL 12:9 SO-placering fran 612, fall 2, 0,14 m under nock):

```
Not 1 Skorstenen når inte nock (0,14 m under). Kravet i BFS 2024:7 4 kap. 16 § (minst 1,0 m över taktäckningen) uppfylls: 1,2 m över taktäckningen.
```

Alla saknar 'tillverkarnas anvisningar (fall' i Not 1. Fasadens anmarkning 'Skorsten' (formulering A) och kravraden (minst 1,2 m over taktackningen (fall 2)) ar oforandrade. Berakningen i `startklart/rules/nvi3000.py` orord.

## AVJ — Varningen i formularet

Status: OK

`startklart/routes/eldstad.py` (upload_warnings + _kundguide_noter), `static/js/eldstad.js` (`_eldFasadVisaSkorstenVarning`), `static/index.html` (nytt `eld-skorsten-monterings-rad`).

Varningsraden:

```
Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) anger att mynningen ska nå över nock. Kontrollera monteringsanvisningen för den skorsten du monterar.
```

Visas bara nar NY skorsten (befintlig_skorsten_hojd_over_tak_m is None) OCH skorsten_topp_m < nockhojd_m. Ingen kryssruta, inget som blockerar. Befintlig skorsten: ingen rad.

Kommun med `skorsten_kommuntext` (2380 Östersund): behaller kommunens text och appendar 'Kommunen kan begära komplettering.' om det inte redan star.

`?v=` i `static/index.html` höjd från 20261123b till 20261123c (12 forekomster).

## AVK — Prova och avslut

Status: OK

Pytest:

```
88 passed, 14 skipped, 6 warnings in 32.28s
```

Tester kordes seriellt mot KUNDFLODE=1-server (MEJL_TRANSPORT=mock):

```
tests/test_not_under_nock_496.py
tests/test_not_layout_496b.py
tests/test_fasadvarning_varfor_589.py
tests/test_visa_skorsten_472.py
tests/test_kommunprofil_2380_595.py
tests/test_kommunprofil_2321_615.py
tests/test_regelgaranti_434.py
tests/test_frontend_kontrakt.py
tests/test_skorsten_nock_475.py
tests/test_not_under_nock_618.py (ny)
tests/test_entreprenor_bara_namn_591.py
```

Playwright-tester (3 i test_not_under_nock_618.py) skippades automatiskt nar servern inte var uppe vid testkorningen (kordes utan server pa plats).

`data/regler/_sparrar/kanda_forekomster.json` uppdaterad: lade till BFS-rad i fasadritning.py:1332, NVI-rader i eldstad.py:1181, eldstad.py:1483 och eldstad.js:2810. Tog bort stale rader for eldstad.py:1183 och 1477.

granska.py --session 618 --bas 6c8f49c:

```
SKREV /Users/max/StartKlart/output/granskning/618.md
```

HELA SVITEN KORS INTE (deployen kor den).

## HEAD

- HEAD main lokalt: `c4ae37e Not 1 neutral + varning under nock (618)`
- origin/main: `c4ae37ee4599152ee1b7dabb3918542edcda41f3`
- git branch --show-current: `main`
- VPS ej kontrollerad (ingen deploy).

SAMLAT: OK

## Forslag

- Pilot-kundguiden placerar for nuvarande `_kundguide_noter` i en samlad not-sektion, inte strikt under skorstensavsnittet. Om Max vill att monteringsanvisning-raden syns direkt under skorstensradden i guiden behovs en egen anchor i kundguide_layout.py (rors inte av mig per CLAUDE.md).
- Ren upp overflodiga poster i `kanda_forekomster.json` for eldstad.py-rader som inte langre finns i koden, nar nasta sesion andrar text dar.
