# Session 467 — Avslutsrapport (2026-11-09)

Utredning (B-464-B + B-464-C). Dagsession pa main, ingen kodandring, ingen deploy. Ingen Neon-skrivning; LM bara lasande GPKG-slag. Spec: `output/spec/467_utredning_lm_tilluft.md` (3597 B).

## UH — (B) Lantmateriet (BASLINJE)

HEAD vid start:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
a5641bae01606fa615362fd3d81be343c322fc54
```

LM-klient: `startklart/api/lantmateriet.py`. Byggnadsdata via `DL1_BYGGNAD_URL` (`startklart/config/__init__.py:21`), lager `byggnad`. Schema (lika for alla fem kommuner):
```
objektidentitet, versiongiltigfran, lagesosakerhetplan, lagesosakerhethojd,
ursprunglig_organisation, objektversion, objekttypnr, objekttyp, insamlingslage,
byggnadsnamn1, byggnadsnamn2, byggnadsnamn3, husnummer, huvudbyggnad,
andamal1, andamal2, andamal3, andamal4, andamal5, geometry
```
Prov (5/5 kommuner, byggnad 0):
```
0160 Taby       LAHALL 12:9       2 byggn   andamal1='Bostad;Smahus friliggande' objekttyp='Bostad'
0188 Norrtalje  MARUM 8:32        1 byggn   andamal1='Bostad;Smahus friliggande' objekttyp='Bostad'
0115 Vallentuna HACKSTA 1:14      6 byggn   andamal1='Ovrig byggnad;'            objekttyp='Ovrig byggnad'
0117 Osteraker  MARGRETELUND 13:4 6 byggn   andamal1='Komplementbyggnad;'        objekttyp='Komplementbyggnad'
0162 Danderyd   MENJA :6          2 byggn   andamal1='Bostad;Smahus friliggande' objekttyp='Bostad'
```

Resultat per falt:
```
antal_vaningar   : FINNS INTE i LM-byggnads-GPKG
andamal (typ)    : FINNS JA, falt 'andamal1' (tackning 5/5). Mappning: Bostad;Smahus friliggande -> enbostadshus
hojd (vagg/nock) : FINNS INTE (lagesosakerhethojd ar en osakerhet, inte byggnadshojd)
takform          : FINNS INTE
```
Hojd/takform kraver annan LM-produkt (Hojddata/laser via STAC_HOJD_URL) + egen bearbetning — Max.

Ravärden: `output/utredning_467/lm_byggnad_ra.json`.

Status: OK.

## UI — (C) tilluft grannhus (tilluft)

Regelexpert kord mot `docs/regler/kallor/` + `data/regler/`. Granskningsfil: `output/granskning_regel/467.md`.

Stod i kallorna:
```
PBF 6:5 (installation + vasentlig andring)       docs/regler/kallor/pbf_2011_338.txt:1492-1497
Vasentlig andring vid eldstadsbyte (rokgastemp)  docs/regler/kallor/taby_eldstad.txt:118
                                                 docs/regler/kallor/vallentuna_eldstad.txt:58
NVI 3000 - bara skorstenshojd, ej tilluftsintag  data/regler/skorstenshojd_nvi3000.json:16-24
                                                 startklart/rules/nvi3000.py:27-103
Falt 'tilluftsintag' finns i alla fem kommuner   startklart/data/byggr/0115.json:125,132,225
                                                 startklart/data/byggr/0117.json:137,210,213
                                                 startklart/data/byggr/0160.json:97,634
                                                 startklart/data/byggr/0162.json:132,229
                                                 startklart/data/byggr/0188.json:107,436-438
```

Kalla saknas:
```
BBR 6:741 'Rokgasutslapp'  kallor_metadata.json:304-314 (hamtad=null, Blazor-SPA blockerade)
BFS 2024:7 brand           kallor_metadata.json:280-290
BFS 2024:8 hygien/halsa    kallor_metadata.json:292-302
Konkreta meter-matt        0 traffar i taby_eldstad.txt, vallentuna_eldstad.txt, osteraker_eldstad.txt, danderyd_eldstad.txt, boverket_eldstad.txt, boverket_pbl_skorsten.txt
```

Faltet per kommun (valfri textarea):
```
0115 Vallentuna VA-PBL_487_field       'Tilluftsintag pa grannhus'
0117 Osteraker  OST-BYGG-PBL_487_field 'Tilluftsintag pa grannhus' + hjalptext
0160 Taby       TAB-BYGG-PBL_487_field 'Om det finns nagra tilluftsintag pa grannhus som kan storas av roken'
0162 Danderyd   DAN_PBL_487_field      'Tilluftsintag pa grannhus'
0188 Norrtalje  PBL_487_field          'Om det finns nagra tilluftsintag pa grannhus som kan storas av roken'
```

Forslag (lika for ny invandig, ny utanpaliggande, befintlig):
```
Finns det kanda tilluftsintag pa grannhusen i narheten av skorstensmynningen?
  ( ) Nej, inte vad jag kanner till.
  ( ) Ja — beskriv kort var: [textfalt 0-400 tecken]
  ( ) Jag vet inte.
```
Placering: steg 2 (Uppgifter), sist under sektionen Rokkanal. Mappas till `PBL_487`-falt. Kraver Max: fragetexten + ny regelpost i `data/regler/` (regelgaranti 434).

Status: OK.

## UJ — resultat, avslut (granska)

Resultatfil (<3 sidor): `output/spec/467_utredning_resultat.md`.
```
B1 Bygg forifyllning av byggnadstyp fran andamal1          (ingen kostnad)
B2 Bygg INTE hojd/takform/antal vaningar                   (kraver Max + Hojddata)
C1 Infor gemensam fraga om tilluftsintag i steg 2          (kraver Max + ny regel)
C2 Hamta BBR 6:741 + BFS 2024:8 nar Blazor-blockeringen lossnar
```

STATUS.md:
```
 17799 /Users/max/StartKlart/STATUS.md
  8607 /Users/max/StartKlart/CLAUDE.md
 26406 total
```
Session 464 flyttad till docs/status_arkiv.md. Senast uppdaterad: 2026-11-09 (session 467).

test_docs_storlek.py:
```
.....                                                                    [100%]
5 passed in 0.11s
```

Commit + push:
```
[main 8b44ba5] docs: utredning LM och tilluft (session 467)
 2 files changed, 17 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   a5641ba..8b44ba5  main -> main
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/467.md
```

Status: OK.

## HEAD
```
lokalt      : 8b44ba53ea5355326058fa7a10eee7b317fba5e1
origin/main : 8b44ba53ea5355326058fa7a10eee7b317fba5e1
VPS         : ej kontrollerad (ingen deploy)
```

## Forslag

- Nar Max bestammer sig for C1: lagg `data/regler/tilluft_grannhus.json` med `kalla.{dokument,citat,utgivare}` (t.ex. BBR 6:741 nar den gar att hamta), `kontrollerad_av=Max`, `status=facit`. Tills kallan finns kan den ligga som `status=utkast` + post i `_sparrar/undantag.json`.
- For B1 (byggnadstyp): valj byggnaden med `huvudbyggnad='Ja'` (eller storst area om flera) som skar fastigheten. Mappa `andamal1`-vardena till kundflodets befintliga vardelista (`Bostad;Smahus friliggande` -> enbostadshus, `Komplementbyggnad` -> komplement, ovrig -> annan).
- BBR + BFS 2024:7/8 blockerade av Blazor SPA. Forslag: manuell nedladdning av PDF-versionerna fran Boverket och laggning i `docs/regler/kallor/` med metadata-raden kompletterad.
