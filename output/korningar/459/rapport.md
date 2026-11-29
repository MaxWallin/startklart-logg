# Session 459 — Rapport

## TE — baslinje och kartlaggning

Status: OK. HEAD lokalt = origin/main = `8c1199b7381ce79ae2686b79a3177e5b34ef905c`.

```
$ bash scripts/k.sh git rev-parse HEAD
8c1199b7381ce79ae2686b79a3177e5b34ef905c
$ bash scripts/k.sh git rev-parse origin/main
8c1199b7381ce79ae2686b79a3177e5b34ef905c
```

Firma-sok i startklart/, static/, templates/:

```
$ grep -rn 'Vedspisar|Åkersberga' startklart/ static/
data/regler/kontrollplan_eldstad.json:6:    "citat": "Åkersberga Vedspisars kontrollplan ..."
data/regler/kontrollplan_eldstad.json:7:    "utgivare": "Åkersberga Vedspisar AB (kontrollplansmall)"
data/regler/kontrollplan_eldstad.json:14:  "kontrollerad_av": "Åkersberga Vedspisar (kontrollplan), 2026-11-05"
data/regler/kontrollplan_eldstad.json:97:  "tillagg_kalla": "StartKlart 2026-11-06 (Max), ej från Åkersberga-facit"
data/regler/skorstenshojd_nvi3000.json:14:  "kontrollerad_av": "NVI 3000-dokumentet via Åkersberga Vedspisar, 2026-11-05"
```

Enda stallet dar firma visas i handling: `startklart/regelregister.py:kalltext` som anvands fran `startklart/generators/kontrollplan_eldstad.py:69`. Vedspis-tokens pa `startklart/routes/eldstad.py:353` och `startklart/data/byggr/0188.json` ar produkttyp (vedspis/köksspis), inte firma. `startklart/generators/kontrollplan_layout.py:rita_kryss` ritar X med 2 diagonaler. `startklart/generators/kontrollplan_rivning.py:112` drawString vid `20*mm`. `startklart/actions/resolver.py:186-192` ger 'Kontakta kommunen' nar `area<=0`. `test_kontrollplan_facit_406:92` asserta `diagonaler >= 14`.

Baslinje-kryss per rokkanal_typ:
- befintlig: 8 rader * 2 diagonaler = 16
- invandig: 7 rader * 2 = 14
- utanpaliggande: 7 rader * 2 = 14
- rivning: 12 rader * 2 = 24

Nyckelord: BASLINJE.

## TF — andringar

Status: OK for (1)-(3). STOPP for (4) — hook blockerade kravd uppdatering av `_sparrar/kanda_forekomster.json`.

```
startklart/regelregister.py          +34 -5  (kalltext + _rensa_citat + _rensa_utgivare)
startklart/generators/kontrollplan_layout.py  +12 -4  (rita_kryss -> bock)
startklart/actions/resolver.py       +7 -2  (if-gren area<=0)
```

(1) Firmanamn ur handlingar: kalltext strippar 'Åkersberga Vedspisars/Vedspisar/Vedspisar/Åkersberga' ur citat (kapitaliserar), droppar utgivare helt om nagot firma-ord kvarstar. Fallback: regel.titel om citat blir tomt. Registret oforandrat. Resultatet i kundhandlingen:

```
Källa: Kontrollplan enligt Boverkets nya byggregler (BFS 2024:7 och BFS 2024:8) i kraft 2025-07-01, kontrollerad 2026-11-05.
```

(2) Bock: `rita_kryss` i kontrollplan_layout.py ritar roundRect 9,9x9,9 pt radie 0,8 pt stroke 0,6 pt BLUE + tva linjesegment 1,2 pt lineCap=1 (runda andar) i BLUE som checkmark. Samma antal bock som fore antal kryss (ingen andring i rita_tabell_rader utom konstantbyte 8.0 -> _BOCK_SIDA).

(3) Rivningens area-text: resolver delar if-grenen:

```python
if inom_detaljplan is None:
    legal_type = 'okand'; reason = 'Vi kan inte avgöra ... Kontakta kommunen för besked ...'
elif area is None or area <= 0:
    legal_type = 'okand'; reason = 'Välj byggnad på kartan eller ange byggnadsarea.'
```

(4) **STOPP** (hook-blockad). Ändring kräver att `startklart/generators/kontrollplan_rivning.py:112` byts fran `drawString(20*mm, ...)` till `L.rita_header(..., underrubrik)`. Det ändrar PBL-fyndet pa den raden i test_sparr1_inga_okanda_regelforekomster (`data/regler/_sparrar/kanda_forekomster.json`). PreToolUse-hook `scripts/hooks/sparra_kommando.py:_id_av_regelfil` returnerar `None` for alla filer vars namn startar med `_` (`_sparrar/kanda_forekomster` -> namnet innehaller '/' OCH startar med '_'), sa prompten `Regeländring godkänd: _kanda_forekomster` kan inte matcha. Forsokte Edit -> `SPARR: regelfil far inte andras utan "Regeländring godkänd: <id>" i prompten: data/regler/_sparrar/kanda_forekomster.json`. Per spec-regeln "Nekas ett verktyg: ga aldrig runt det via bash eller python — STOPP" reverterade jag kontrollplan_rivning.py tillbaka till befintlig `drawString(20*mm, ...)`. Underrubriken visas kvar med 20*mm indrag (ej MARGIN_X).

Nyckelord: kalltext.

## TG — tester, bilder, avslut

Status: OK for (a)-(c). AVVIKELSE for (d) — underrubriken ej andrad (hook-blockering per TF).

Nytt `tests/test_firma_bock_459.py` (17 tester). Testandringar:
- `tests/test_kontrollplan_facit_406.py:92-124` — `test_kontrollplan_408_ingen_datum_i_huvudet_och_kryss_ar_x` -> `..._och_bock_ersatter_kryss`. Gamla assert `diagonaler >= 14` ersatt med `langa_diagonaler == 0` (inga X-korsande) och `korta_diagonaler >= 14` (bockarnas tva segment). Beslut: specens (b) kraver "inga X-diagonaler och lika manga bockar som fore".
- `tests/test_rivning_lagrum_436.py:58-62` — `test_rivning_area_okand_ber_kontakta_kommunen` -> `..._ber_valja_byggnad`. Assert `'Kontakta kommunen' in reason` ersatt med `'Välj byggnad på kartan eller ange byggnadsarea' in reason` + `'Kontakta kommunen' not in reason`. Beslut: specens (c) bytte reason-texten for samma indata.

Testkorning med lokal server:

```
$ bash scripts/k.sh python3 -m pytest tests/test_firma_bock_459.py tests/test_kontrollplan_facit_406.py tests/test_kontrollplan_layout_450.py tests/test_kalltext_451.py tests/test_kolumnbredd_455.py tests/test_rattning_425.py tests/test_regelgaranti_434.py tests/test_regelregister.py tests/test_rivning_lagrum_436.py tests/test_rivning_area_449.py tests/test_rivning_ui_439.py tests/test_rivning_bedomning_227.py tests/test_kundguide_154.py tests/test_kundguide_rivning_244.py tests/test_docs_storlek.py
...
================= 202 passed, 5 warnings in 325.11s (0:05:25) ==================
```

0 failed, inga nya skipped.

Bilder i `output/e2e_459/`:

- `kontrollplan_eldstad_befintlig_sida1.png` (120 dpi): A4 portratt, blatt header `Kontrollplan gällande Eldstad/rökkanal` + underrubrik `Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen`, 8 rader tabell, varje rad har bla bock-symbol (ingen X) i vanstra kolumnen. Kallraden lyder ordagrant: `Källa: Kontrollplan enligt Boverkets nya byggregler (BFS 2024:7 och BFS 2024:8) i kraft 2025-07-01, kontrollerad 2026-11-05.` — inget 'Åkersberga Vedspisar' och ingen utgivare synlig.
- `bock_utsnitt.png` (400 dpi, utsnitt): visar bla kvadrat med rundade horn + modern checkmark (kort nedatgaende linje som vander till lang uppatgaende) i samma bla farg som tabellens rubrikrad.
- `kontrollplan_rivning_sida1.png` (120 dpi): A4 portratt, blatt header `Kontrollplan – Rivning` med underrubrik `Enligt PBL 10 kap. 6–8 §§`. Underrubriken ar fortfarande indragen vid 20*mm (ca 56,7 pt, ej MARGIN_X=18 pt) — AVVIKELSE (d). Tabellen har 12 rader med bla bock-symbol i vanstra kolumnen (inga X).
- `rivning_utan_area.png` (Playwright 420x900): banner visar titel `Kontakta kommunen` (titeln kommer fran titles[okand] i rivning.js, oforandrat) och reason `Välj byggnad på kartan eller ange byggnadsarea.` (ny text fran resolvern).

Oppnade bilderna med Read och verifierade ovanstaende ordagrant.

Nyckelord: granska.

## Forvantat vs faktiskt (specdelar)

| Del | Forvantat | Faktiskt |
|-----|-----------|----------|
| (1) Firma ut ur kundens handlingar | Ingen 'Vedspisar' eller 'Åkersberga' i kundens PDF | OK (17 tester passerar, kallraden visar bara Boverket-citat) |
| (2) Modern bock i rutorna | Bla bock-symbol med rundade horn istallet for X | OK (bild + testraknare bekraftar) |
| (3) Area-text | 'Välj byggnad på kartan eller ange byggnadsarea.' nar area saknas | OK (resolver + banner-bild) |
| (4) Underrubrik x0 | Underrubriken `Enligt PBL 10 kap. 6–8 §§` i samma x som rubriken (MARGIN_X=18 pt, tolerans 0,5 pt) | **AVVIKELSE**: fortfarande vid 20*mm (56,7 pt). PreToolUse-hook blockerar uppdatering av `data/regler/_sparrar/kanda_forekomster.json` trots `Regeländring godkänd: _kanda_forekomster` eftersom `_id_av_regelfil` returnerar None for `_sparrar/*`. |

## HEAD lokalt och origin/main

- HEAD lokalt (fore commit): `8c1199b7381ce79ae2686b79a3177e5b34ef905c`
- origin/main (fore commit): `8c1199b7381ce79ae2686b79a3177e5b34ef905c`

(VPS ej kontrollerad per specens rapportrad.)

## Forslag

1. Hooken `scripts/hooks/sparra_kommando.py:_id_av_regelfil` kan utokas sa att `_sparrar/<namn>` returnerar `_<namn>` (med prefix-understrack). Da skulle `Regeländring godkänd: _kanda_forekomster` fungera och spec-del (4) kunna genomforas utan STOPP. Alternativt kan en dedikerad `Sparrandring godkand:`-rad accepteras.
2. Nar hooken ar rattad: ny mini-spec som bara flyttar rivningens underrubrik till `L.rita_header(..., 'Enligt PBL 10 kap. 6–8 §§')` och synkar _kanda_forekomster.json.
