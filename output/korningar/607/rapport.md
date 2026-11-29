# Session 607 — Jotul-skorden rattas (dag/606)

## ATF — klassning och sprak
Status: OK

Nyckelord: forsakran

### 1. Ny klass 'forsakran' for DOC_/DoC_
Andring i `startklart/dop/katalog.py` — `klassa_jotul_fil` returnerar nu 'forsakran' for filnamn som borjar med DOC_/DoC_. DATASHEET_* behalls som 'produktblad'. DOC_-poster laddas inte ner och ingar inte i manifestet (doktypen 'forsakran' finns inte i `_REGISTRETS_DOKTYPER = ('dop','manual','monteringsanvisning','ce','produktblad')`, hoppas over och raknas).

```
$ python3 -c "from startklart.dop.katalog import klassa_jotul_fil as k; \
  print(k('DOC_F_305_P02_EN16510.pdf')); print(k('DoC_F_230_EN16510.pdf')); \
  print(k('DATASHEET_ENERGY_LABEL_F_305_P03_10061402_EN16510.pdf'))"
forsakran
forsakran
produktblad
```

Lasta forstasidor (3 DATASHEET + 3 INST_MEASURE):

```
=== DATASHEET_ENERGY_LABEL_F_305_P03_10061402_EN16510.pdf  (energi)
EU no. 2015/1186 - 24/04/2015
Datasheet / Fiche Technique / Ficha tecnica / Scheda dati / Datasheet / Datenblatt
Jotul AS. Modeller: JOTUL F 305 B, LL, SL, R B, R LL, R SL.
Energy efficiency class: A.

=== DATASHEET_ENERGY_LABEL_F_602_ECO_P03_10061412.pdf  (energi)
EU no. 2015/1186. Modeller: JOTUL F 602 ECO. Klass: A+.
Direct heat output, energy efficiency index.

=== DATASHEET_ENERGY_LABEL_F_620_P03_10063353.pdf  (energi)
EU no. 2015/1186. SE/NO/DK/FI. Nominell varmeavgivning 8,7 kW.
Energieffektivitetsindex 102.

=== INST_MEASURE_F_130_P03_EN16510_SE.pdf  (matt)
900189-P03. Jotul F 134 Socker, F 136 Pelare.
Min. matt eldstadsplan X/Y. Avstand till brannbar vagg, mobler.

=== INST_MEASURE_F_360_ADV_P03_EN16510_SE.pdf  (matt)
900250-P03. Jotul F 361/F 363 Advance. Avstand till brannbar vagg.
Hal i golv for frisklufttillforsel O100mm. EN 16510.

=== Inst_measure_F_602_ECO_SE.pdf  (matt)
Jotul F 602 ECO. Ø80 skorsten, min. avstand brannbar vagg,
matt figurer med/utan skarmplat.
```

Slutsats: DATASHEET_* = EU 2015/1186 energidatablad (energi + grundlaggande specs). INST_MEASURE_* = tekniska mattritningar for installation.

### 2. Sprakval per modell och klass
`_jotul_sprak` tokeniserar pa `_` OCH `-` (SE-P04, DE-P00 kannas nu igen), UK behandlas som en. `_valj_en_fil` plockar EN fil per (modell, klass): SE > EN/UK > sprakfri. Modell hoppas och raknas om varken SE eller EN finns. Enhetstester gar igenom.

```
$ python3 -m pytest tests/test_jotul_produktblad_606.py -q
.................                                                        [100%]
17 passed in 0.46s
```

### 3. Stada output/produktinfo/jotul/
Icke-valda filer flyttades till `output/korningar/607/bortvalda/` och deras poster togs bort ur manifestet. Contura/Schiedel orord.

```
Antal per tillverkare i manifest.json:
                fore    efter
jotul            61      35
contura         301     301   (orord)
schiedel          7       7   (orord)

Flyttade till bortvalda/: 37 filer (15 DOC/DoC + 1 CZ + 1 AT + duplicat SE + 20 andra sprak)
Kvar i output/produktinfo/jotul/: 35 filer
```

## ATG — hela katalogen
Status: OK

Nyckelord: bortvalda

### 1. Tak 200 filer / 200 MB efter sha256-dedup
`scripts/skorda_produktinfo.py`: `_MAX_FILER=200`, `_MAX_BYTES=200MB`. Dedup via sha256 sker nu inom `skorda` (set `sedda_sha`), inte bara i main. Taket natt ej denna korning.

```
$ grep -n "_MAX_" scripts/skorda_produktinfo.py | head -2
19:_MAX_FILER = 200
20:_MAX_BYTES = 200 * 1024 * 1024
```

### 2. Skordning for alla 57 SE-produkter
Sitemap ger 57 produkt-URLs. Varje sida GET + 1,5 s delay. Totalt 81 valda poster (produktblad + monteringsanvisning), efter sha256-dedup 35 unika Jotul-filer i manifest. 4 modeller (I 620 F, FR, FL, FRL) hoppade: inga produkt-PDF:er alls pa produktsidan (bara forsakran DOC_). Resttabell: `output/korningar/607/jotul_tabell.md` (57 rader).

```
Sitemap: 57 SE-produkter
Valda poster: 81
Dedupade jotul-filer i manifest: 35
Hoppade modeller: 4 (JOTUL I 620 F/FR/FL/FRL)
```

Urdrag ur tabellen (modell | produktblad | monteringsanvisning | sprak | hoppad_skal):

```
JOTUL F 305 B                 | DATASHEET...F_305.pdf     | Inst_measure_F_305_Series...SE.pdf        | pb=none,ma=se | forsakran=1
JOTUL F 232                   | DATASHEET...F_230...SE... | INST_AND_USER_MAN_JOTUL_F_230_SE...pdf    | pb=se,ma=se   | forsakran=1
JOTUL I 400 HARMONY           | DATASHEET...I_C_400.pdf   | Inst_measure_I_400_NO_EN.pdf              | pb=none,ma=en | forsakran=1
JOTUL I 620 F                 | -                         | -                                         | pb=-,ma=-     | forsakran=1;modell_hoppad
JOTUL F 500 ECO               | -                         | inst_measures_F_500_ECO_SE-P04.pdf        | pb=-,ma=se    | forsakran=1
```

### 3. Tester
`tests/test_jotul_produktblad_606.py` uppdaterades: DOC -> forsakran (test_doc_ar_forsakran, test_doc_lowercase_ar_forsakran), DE/DK laddas inte ner (test_de_och_dk_laddas_inte_ner), NO_SE_DK_FI -> SE (test_no_se_dk_fi_valjs_som_se), UK -> EN-fallback (test_uk_valjs_som_en_fallback), DOC filtreras bort (test_doc_filer_filtreras_bort). Match-tester fick DATASHEET-URL:er istallet for DOC_.

## ATH — avslut
Status: OK

Nyckelord: SAMLAT

Pytest-slutrad (test_katalog + test_skorda_produktinfo_592 + test_produktblad_kallor_594 + test_jotul_produktblad_606):

```
$ python3 -m pytest tests/test_katalog.py tests/test_skorda_produktinfo_592.py \
    tests/test_produktblad_kallor_594.py tests/test_jotul_produktblad_606.py -q
.................................................                        [100%]
49 passed in 0.85s
```

Playwright kordes ej (ingen frontend-andring).

Manifest kopierad till `output/korningar/607/manifest.json`:

```
$ python3 -c "import json; d=json.load(open('output/korningar/607/manifest.json')); \
  print('poster:', len(d['poster']))"
poster: 343
```

Commit + push till dag/606:

```
$ git log --oneline origin/dag/606 -2
bdbcb65 Jotul: forsakran ej produktblad, bara SE/EN, hela katalogen (607)
35f06d4 Jotul produktblad (606)
```

Granska:

```
$ python3 scripts/granska.py --session 607 --bas 35f06d4
SKREV /Users/max/StartKlart/output/granskning/607.md
```

Arbetskopian tillbaka pa main (ren):

```
$ git checkout main
Switched to branch 'main'
$ git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
$ git branch --show-current
main
```

## Forslag
1. 'forsakran' kan infogas i `_REGISTRETS_DOKTYPER` och `migrations/006_doktyp_produktblad.sql` CHECK-constrainten om vi vill behalla dem i registret som rattsdokument (DoC = EU-forsakran). Da behover handlingsflodet besluta om de skickas med kunden eller bara arkiveras.
2. I 620 F/FR/FL/FRL saknar bade produktblad och monteringsanvisning pa jotul.com/se. De 4 modellerna behover antingen tas bort ur produktregistret eller fa dokument fran annat sprak (NO) som fallback.
3. `_hamta_jotul_alla` ar nu dubbelkallad: ingar i `_KALLOR['jotul_produktblad']` men `hamta_produktblad` har inte langre specialfallet. Overvag att helt ta bort `jotul_produktblad` ur `_KALLOR` eller aterinfora specialvagen, sa `scripts/skorda_produktinfo.py --tillverkare jotul` fungerar via standardvagen.

---

HEAD dag/606:      bdbcb6573e3732971a5be555139bc3a2abf7c42a
origin/dag/606:    bdbcb6573e3732971a5be555139bc3a2abf7c42a
HEAD main:         812438e376735214c8fd0b47f489fca58e8fd273
origin/main:       812438e376735214c8fd0b47f489fca58e8fd273
git branch --show-current: main

VPS ej kontrollerad.

SAMLAT: OK
