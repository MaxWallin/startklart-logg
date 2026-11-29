# Avslutsrapport session 537 — Planritning: namnruta, norrpil, skalstock

HEAD vid start: `23577eaff2baf749123a004cc015ab6dc6f2de22`

## AET — andring

Status: OK.

`startklart/generators/fasadritning.py:_rita_namnruta` tar nya valfria kwargs `rubrik='FASADRITNING'`, `underrubrik`, `ritnings_prefix='F'`, `totala_blad=2`, `status_text='For anmalan'`. Defaultvardena bevarar tidigare fasad-utseende (F-01/F-02, 1 / 2–2 / 2, 'FASADRITNING'). `startklart/generators/planritning_inomhus.py` importerar `_rita_namnruta`, `_rita_norrpil`, `_rita_skalstock`, `_RAM_MARG_MM`, `_NAMN_H_MM` fran fasadritningen. `generate_planritning_inomhus_pdf` tar ny kwarg `kommunnamn=''`, ritar namnruta nere till hoger (rubrik='PLANRITNING', ritnings_prefix='A', totala_blad=1 → A-01 + 1 / 1), norrpil uppe till hoger (pekar +y = norr), skalstock 0-5 m nere till vanster, och tar bort den lilla `fig.text(0.01, 0.01, 'Skala ...')`. Om byggnadens nedre kant pa A4 skulle krocka med namnrutan (ca bh=10-14 m) hojs papperet till A3 for att undvika overlapp (natrligt fallback). `startklart/routes/eldstad.py` skickar `kommunnamn=_kommunnamn`.

Nyckelord: A-01.

Testkorning (nytt + angivna + plan*/placering* + docs_storlek):

```
$ bash scripts/k.sh python3 -m pytest tests/test_planritning_namnruta_537.py tests/test_pil_etikett_531.py tests/test_sidnamn_532.py tests/test_innervagg_knappar_528b.py tests/test_innervagg_matt_528.py tests/test_plan*.py tests/test_placering*.py tests/test_docs_storlek.py
69 passed, 21 skipped, 6 warnings in ~13s
```

Delresultat forst (kort):

```
tests/test_planritning_namnruta_537.py .....                             [100%]
5 passed
```

```
tests/test_pil_etikett_531.py .....
tests/test_sidnamn_532.py ....s.s
tests/test_innervagg_knappar_528b.py ...sss.
tests/test_innervagg_matt_528.py ........
tests/test_docs_storlek.py .....
27 passed, 5 skipped
```

```
tests/test_planritning_namnruta_537.py .....
tests/test_planritning_pilar_355.py .......
tests/test_planritning_rum_316.py ........
tests/test_planritning_rum_ui_316.py ssssss
tests/test_placering.py ........
tests/test_placering_zoner_319.py .........
tests/test_placering_zoner_ui_319.py ssssssssss
37 passed, 16 skipped
```

Bilder — `output/exempel_537/`:

Innervagg-fallet (Lahall 10,6x13,7, rg=180, sidor=['hoger'] 0,60 m, pos=(1,25; 6,85)):

```
skala=1:100 papper=A3
sha256(PDF): 8cca3bf045e7b674801cac0a220530858abf23ef5b021511f0effacc4b85f71b
sha256(PNG): 986f0b8af2c64a66557833823122aa72b3b30256b25e66efb79364b06f1b74cc
```

Utan innervagg (Lahall 10,6x13,7, innervagg_finns='nej', pos=(1,4; 10,0)):

```
skala=1:100 papper=A3
sha256(PDF): d9d1a41c5ccd9369576e443cb4e8ec1c0725811b3e3b5766c63b6ec09ad735c5
sha256(PNG): 724fb42dd8c77163eb0a9fb8953a097eafee5900b7b5d3a1cce32318c1da4abb
```

PNG-beskrivning (bada):
- Namnruta nere till hoger med StartKlart-ruta (text 'Ritad utifran Lantmateriets byggnadsdata och angivna matt.'), rubrik **PLANRITNING**, underrubrik 'Anmalan – installation av eldstad', fem falt per rad (Fastighet=Lahall 12:9, Kommun=Stockholm kommun, Innehall='Plan, eldstadens placering', Skala='1:100 (A3)', Datum='2026-11-14', Ritad av='StartKlart', Ritningsnummer='A-01', Blad='1 / 1', Status='For anmalan').
- Norrpil uppe till hoger: svart vertikal linje med triangel i toppen och 'N' ovanfor, pekar rakt upp (+y = norr i varldskoord., samma symbol som i fasadritningens nyckelplan).
- Skalstock nere till vanster: fem svart-vita 1 m-segment 0-5 m med siffrorna 0, 1, 2, 3, 4, 5 under och texten 'Skala 1:100 (0-5 m)' ovanfor baren.
- Pilar: forsta PNG har grona pilar '0,7 m' (vaster) och lila innervagg med grona '0,60 m' pil till norr-vagg innanfor det lila omradet. Andra PNG har grona pilar '0,8 m' (vaster) och '3,1 m' (norr).
- Etiketter: 'VARDAGSRUM' under/intill eldstaden, legenden 'Ytterväggens insida' + 'Brandavstånd 500 mm' uppe till hoger ovanfor ritningen, radtexten under ritningen ('Innervägg 0,60 m norr om eldstaden (höger sett framifrån).' resp. 'Ingen innervägg inom 1 m från eldstaden.').

## AEU — dokument

Status: OK.

`STATUS.md`: ny `## Session 537 (2026-11-14) — Planritning: namnruta, norrpil, skalstock` overst; aldsta session (531) flyttad till `docs/status_arkiv.md` overst. `Senast uppdaterad: 2026-11-14 (session 537)`.

Storlekar efter skrivning:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md
   17670 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

`test_docs_storlek` slutrad:

```
5 passed in 0.12s
```

Nyckelord: STATUS.

## AEV — avslut

Status: OK.

Commits sedan bas:

```
e3518de docs: uppdatera CLAUDE.md och STATUS.md
d8c6514 537: planritning far namnruta, norrpil och skalstock (A-01, blad 1/1)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   23577ea..e3518de  main -> main
```

Spegla docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska 537 (bas = HEAD vid start):

```
SKREV /Users/max/StartKlart/output/granskning/537.md
```

Rapport aven skriven till `output/korningar/537/rapport.md`.

Nyckelord: granska.

## Forslag

- Namnrutan (fasadens funktion aterbrukad) satter paperstorlek i Skala-faltet (t.ex. '1:100 (A3)'). Ta stallning till om 'A4|A3' i parentesen ska tas bort i fallet nar paperhandeln kan vaxla A4 → A3 beroende pa byggnadsstorlek (ex: planritning Lahall 10,6x13,7 landar nu pa A3 istallet for A4 — namnrutan hinner krocka med byggnaden pa A4).

## HEAD

- HEAD lokalt: `e3518de94534a99319dc4f4f4bb61ae7f9d89323`
- origin/main: `e3518de94534a99319dc4f4f4bb61ae7f9d89323`
- VPS: ej kontrollerad (ingen deploy i spec).
