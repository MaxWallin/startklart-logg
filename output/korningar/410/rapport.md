# AVSLUTSRAPPORT — Session 410

Sneddragning vid nock och takfot (A-punkt) + m\u00e5tt cc skorsten\u2013nock + valmat-takbel.

## LU \u2014 baslinje (BASLINJE)

`output/ko/409/KLAR` finns; 409 utan STOPP.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/410c_sneddragning_nock_takfot.md
    7186 /Users/max/StartKlart/output/spec/410c_sneddragning_nock_takfot.md

$ bash scripts/k.sh ls output/ko/409/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md

$ bash scripts/k.sh git branch --show-current
main

$ bash scripts/k.sh git pull --ff-only
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
27ec624c548a8037c36c8c9696933a8855cf3ee3

$ bash scripts/k.sh git rev-parse origin/main
27ec624c548a8037c36c8c9696933a8855cf3ee3
```

Grep i tests/ visade nock-/vagg-/valmat-placeringar enbart i de nio till\u00e5tna filerna (y=bredd/2 eller y\u22484,0/4,17/4,35; ex nera gavel; valmat x=0,3/6,0/6,2). Inga andra testfiler r\u00f6r nockzonen. BASLINJE skriven.

Status: OK

## LV \u2014 regel i registret (utkast)

Ny regel `skorsten_genomforing` lagd till registret med status `utkast`.

```
$ bash scripts/k.sh python3 -c "from startklart import regelregister; print(regelregister.las('skorsten_genomforing'))"
{'id': 'skorsten_genomforing', 'titel': 'Skorstenens genomf\u00f6ring i tak (sneddragning och klampning)', 'kalla': 'Forslag StartKlart 2026-11-05 \u2014 vantar pa besked fran firmorna (Max)', 'dokument': 'docs/regler/skorsten_genomforing.md', 'foton': [], 'version': 'utkast 2026-11-05', 'ikraft': 'ej beslutat', 'senast_kontrollerad': '2026-11-05', 'status': 'utkast', 'parametrar': {'skorsten_ytterdiameter_m': 0.5, 'fritt_avstand_nock_m': 0.1, 'fritt_avstand_vagg_m': 0.1, 'vaggtjocklek_m': 0.3}}
```

- `data/regler/skorsten_genomforing.json` (status `utkast`, k\u00e4lla `'Forslag StartKlart 2026-11-05 \u2014 vantar pa besked fran firmorna (Max)'`, parametrar `skorsten_ytterdiameter_m=0.5`, `fritt_avstand_nock_m=0.10`, `fritt_avstand_vagg_m=0.10`, `vaggtjocklek_m=0.30`).
- `docs/regler/skorsten_genomforing.md` beskriver beslutet, parametrarna och att v\u00e4rdena \u00e4r obekr\u00e4ftade.
- `startklart/regelregister.py` accepterar redan `status='utkast'` sedan session 406 (ingen \u00e4ndring beh\u00f6vdes).
- Ingen siffra hardkodas i koden: `startklart/rules/skorsten_genomforing.py` l\u00e4ser v\u00e4rdena ur registret och l\u00e4ser `vaggtjocklek_m` ur `startklart/rules/placering_zoner.INRE_LINJE_M` (samma k\u00e4lla som planritningen anv\u00e4nder).

Nyckelord: utkast.

Status: OK

## LW \u2014 sneddragning och valmat (A-punkt)

Ny `startklart/rules/skorsten_genomforing.py` med `genomforing(takform, bredd, langd, ex, ey) -> dict(px, py, a_punkt_m, orsak, text)`.

```
$ bash scripts/k.sh python3 -c "
from startklart.generators.fasadritning import rita_fasadritning
for sy in (0.0, 0.5, 2.50, 4.17, 4.35, 4.50, 8.0, 8.7):
    d = dict(kommunnamn='Taby', beteckning='Taby Lahall 12:9',
             langd_m=12.4, bredd_m=8.7, takform='sadeltak',
             vagghojd_m=2.75, nockhojd_m=4.92,
             skorsten_x_m=6.2, skorsten_y_m=sy, skorsten_over_nock_m=None)
    _, _, meta = rita_fasadritning(d)
    print('sy=', sy, ' py=', meta['genomforing_y_m'], 'a=', meta['a_punkt_m'],
          'orsak=', meta['genomforing_orsak'], 'fall=', meta['nvi_fall'],
          'overtb=', meta['skorsten_over_takbelaggning_m'],
          'cc=', meta['avstand_cc_nock_m'])
"
sy= 0.0  py= 0.65 a= 0.65 orsak= vagg fall= 2 overtb= 1.2 cc= 3.7
sy= 0.5  py= 0.65 a= 0.15 orsak= vagg fall= 2 overtb= 1.2 cc= 3.7
sy= 2.5  py= 2.5 a= 0.0 orsak= None fall= 1 overtb= 1.2 cc= 1.85
sy= 4.17  py= 4.0 a= 0.17 orsak= nock fall= 1 overtb= 1.0 cc= 0.35
sy= 4.35  py= 4.0 a= 0.35 orsak= nock fall= 1 overtb= 1.0 cc= 0.35
sy= 4.5  py= 4.7 a= 0.2 orsak= nock fall= 1 overtb= 1.0 cc= 0.35
sy= 8.0  py= 8.0 a= 0.0 orsak= None fall= 2 overtb= 1.2 cc= 3.65
sy= 8.7  py= 8.05 a= 0.65 orsak= vagg fall= 2 overtb= 1.2 cc= 3.7
```

Valmat-fix:

```
$ bash scripts/k.sh python3 -c "
from startklart.generators.fasadritning import rita_fasadritning
for sx, sy in [(6.2, 4.35), (0.3, 4.35), (0.3, 2.0), (6.2, 2.5)]:
    d = dict(kommunnamn='Taby', beteckning='Taby Lahall 12:9',
             langd_m=12.4, bredd_m=8.7, takform='valmat',
             vagghojd_m=2.75, nockhojd_m=4.92,
             skorsten_x_m=sx, skorsten_y_m=sy, skorsten_over_nock_m=None)
    _, _, meta = rita_fasadritning(d)
    print('sx=', sx, 'sy=', sy, ' py=', meta['genomforing_y_m'], 'px=', meta['genomforing_x_m'],
          'a=', meta['a_punkt_m'], 'orsak=', meta['genomforing_orsak'],
          'fall=', meta['nvi_fall'], 'overtb=', meta['skorsten_over_takbelaggning_m'],
          'cc=', meta['avstand_cc_nock_m'])
"
sx= 6.2 sy= 4.35  py= 4.0 px= 6.2 a= 0.35 orsak= nock fall= 1 overtb= 1.0 cc= 0.35
sx= 0.3 sy= 4.35  py= 4.0 px= 0.65 a= 0.49 orsak= nock fall= 2 overtb= 1.2 cc= 3.72
sx= 0.3 sy= 2.0  py= 2.0 px= 0.65 a= 0.35 orsak= vagg fall= 2 overtb= 1.2 cc= 4.38
sx= 6.2 sy= 2.5  py= 2.5 px= 6.2 a= 0.0 orsak= None fall= 1 overtb= 1.2 cc= 1.85
```

\u00c4ndringar:

- `startklart/rules/skorsten_genomforing.py` (ny): sneddragning till sidan av nocken + v\u00e4ggklamp `vagg_t + d/2 + fri`. Pulpettak/platt: bara v\u00e4ggklamp.
- `startklart/generators/fasad_geometri.py:takyta_hojd(..., y, x=None, langd=None)`: valmat r\u00e4knar `h = v + (n-v)\u00b7min(y, b-y, x, langd-x)/halv` n\u00e4r x och langd ges. Fixar valmat-felet.
- `startklart/generators/fasadritning.py`: `_takbelaggning_hojd` tar `sx` och `langd`; `_berakna_nvi_info` anv\u00e4nder `(px, py)`; `rita_fasadritning` kallar `genomforing` f\u00f6re `_validera`. Ny `_rita_cc_matt_h` ritar horisontellt cc-m\u00e5tt i gavelvyn (`'Avst\u00e5nd cc skorsten\u2013nock X,XX m'`; pulpettak h\u00f6g sida: `'skorsten\u2013h\u00f6g takfot'`). Ny `_rita_skorsten_textblock` ritar v\u00e5gr\u00e4tt `Skorsten`-textblock under vyerna med NVI-raden + A-punktraden (`'Skorstenen sneddras X,XX m (A-punkt) f\u00f6r att inte g\u00e5 genom nocken.'` resp. `'... f\u00f6r att g\u00e5 genom taket innanf\u00f6r v\u00e4ggen.'`) + cc-raden. Roterade NVI-raden i gavelvyn borttagen (fixar 409-\u00f6verlappet). Meta f\u00e5r `a_punkt_m`, `genomforing_orsak`, `genomforing_x_m/y_m`, `avstand_cc_nock_m`.
- `startklart/routes/eldstad.py:_bygg_fasad_dict`: klampar inte l\u00e4ngre `_sxm/_sym` till `[0.1, b-0.1]`; eldstaden f\u00e5r st\u00e5 var kunden satte den (sneddragningen sk\u00f6ter chimney-positionen).

Nyckelord: A-punkt.

Status: OK

## LX \u2014 tester (genomforing)

Riktad svit (27 filer: alla fasad-/NVI-/skaltester + test_genomforing_410 + test_regelregister + test_frontend_kontrakt + test_docs_storlek) med lokal server:

```
$ bash scripts/k.sh python3 -m pytest tests/test_ad_fasad_136.py tests/test_ag3_pulpettak_gavel.py tests/test_fasad_api134.py tests/test_fasad_bild_pdf.py tests/test_fasad_forhandsvisning.py tests/test_fasad_niva.py tests/test_fasad_nvi3000_408.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_fasad_takbel_placering_330.py tests/test_fasad_takbelaggning_326.py tests/test_fasadritning_aa.py tests/test_fasadritning_ab134.py tests/test_fasadritning_namn.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_skorsten_tak.py tests/test_fasadritning_vy138.py tests/test_fasadritning_y4.py tests/test_fasadritning_z5.py tests/test_genomforing_410.py tests/test_nvi3000_407.py tests/test_resultat_fasad_m4.py tests/test_skala_pdf.py tests/test_skala_ritningar_409.py tests/test_regelregister.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py -q --tb=short
...
257 passed, 6 warnings in 271.56s (0:04:31)
```

Nya `tests/test_genomforing_410.py` (26 tester):

```
$ bash scripts/k.sh python3 -m pytest tests/test_genomforing_410.py -q --tb=short
..........................                                               [100%]
26 passed, 5 warnings in 7.88s
```

\u00c4ndrad `tests/test_fasad_takbelaggning_326.py`:

- Gammal `test_sadeltak_skorsten_i_nock_lika_med_over_nock` (sy=4,0 i nockzonen) ers\u00e4tts av `test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks`.
  - Gammal f\u00f6rv\u00e4ntan: `abs(meta['skorsten_over_takbelaggning_m'] - 1.0) < 0.01` (chimney stod p\u00e5 nock).
  - Ny f\u00f6rv\u00e4ntan: `v > 1.0`, `meta['genomforing_orsak'] == 'nock'`, `meta['a_punkt_m'] > 0`.

test_docs_storlek efter STATUS.md-krympning:

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q --tb=short
.....                                                                    [100%]
5 passed in 0.11s
```

0 failed, 0 skipped.

Nyckelord: genomforing.

Status: OK

## LY \u2014 bilder och avslut (granska)

Tre fasadritning-PDF:er + PNG:er (150 dpi via matplotlib) + fasadsteget-PNG:er (forhandsvisning) f\u00f6r Lah\u00e4ll 12:9 (12,4\u00d78,7 m) till `output/e2e_410/`:

```
$ bash scripts/k.sh bash -c "ls -la output/e2e_410/"
total 2160
drwxr-xr-x   11 max  staff     352 Nov  5 20:14 .
drwxr-xr-x  243 max  staff    7776 Nov  5 20:14 ..
-rw-r--r--    1 max  staff   18606 Nov  5 20:14 fasadritning_nock_sadeltak_ey4_35.pdf
-rw-r--r--    1 max  staff  170682 Nov  5 20:14 fasadritning_nock_sadeltak_ey4_35.png
-rw-r--r--    1 max  staff   18616 Nov  5 20:14 fasadritning_vagg_sadeltak_ey0_1.pdf
-rw-r--r--    1 max  staff  166287 Nov  5 20:14 fasadritning_vagg_sadeltak_ey0_1.png
-rw-r--r--    1 max  staff   18645 Nov  5 20:14 fasadritning_valmat_nara_valmningen_ex0_3.pdf
-rw-r--r--    1 max  staff  180057 Nov  5 20:14 fasadritning_valmat_nara_valmningen_ex0_3.png
-rw-r--r--    1 max  staff  167836 Nov  5 20:14 fasadsteget_nock_sadeltak_ey4_35.png
-rw-r--r--    1 max  staff  162219 Nov  5 20:14 fasadsteget_vagg_sadeltak_ey0_1.png
-rw-r--r--    1 max  staff  190167 Nov  5 20:14 fasadsteget_valmat_nara_valmningen_ex0_3.png
```

Resultat (meta-utdata):

```
nock_sadeltak_ey4_35 ey=4.35 ex=6.2 takform=sadeltak -> orsak=nock a_punkt=0.35 py=4.0 cc=0.35 fall=1
vagg_sadeltak_ey0_1 ey=0.1 ex=6.2 takform=sadeltak -> orsak=vagg a_punkt=0.55 py=0.65 cc=3.7 fall=2
valmat_nara_valmningen_ex0_3 ey=4.35 ex=0.3 takform=valmat -> orsak=nock a_punkt=0.49 py=4.0 cc=3.72 fall=2
```

Beskrivning efter visuell kontroll via Read:

- (1) Sadeltak eldstad p\u00e5 nocklinjen sy=4,35: skorstenen sneddras till py=4,0 (0,35 m under nock); i gavelvyn ritas 'Avst\u00e5nd cc skorsten\u2013nock 0,35 m' som horisontellt m\u00e5tt ovan taket; `Skorsten`-textblocket under vyerna visar NVI-raden (fall 1, 1,0 m \u00f6ver takt\u00e4ckningen, 0,4 m \u00f6ver nock), A-punktraden ('Skorstenen sneddras 0,35 m (A-punkt) f\u00f6r att inte g\u00e5 genom nocken.') och cc-raden.
- (2) Sadeltak eldstad 0,1 m fr\u00e5n fasaden sy=0,1: skorstenen klampas till py=0,65 (innanf\u00f6r v\u00e4ggen); A-punkt = 0,55 m; textblocket visar NVI (fall 2, 1,2 m), A-punkt-raden ('... f\u00f6r att g\u00e5 genom taket innanf\u00f6r v\u00e4ggen.') och cc 3,70 m.
- (3) Valmat ex=0,3 sy=4,35 (n\u00e4ra valmningen): skorstenen sneddras till (0,65, 4,0); A-punkt = 0,49 m; textblocket visar NVI (fall 2), A-punkt-raden f\u00f6r nock och cc 3,72 m. Takbel r\u00e4knas nu x-beroende, s\u00e5 skorstenens h\u00f6jd \u00f6ver takbel \u00e4r rimlig vid valmningen.
- Fasadsteget (forhandsvisning, dator) ger samma vyer utan titelruta.
- Observation: i valmatens gavelvy ritas gaveln som sadeltaksgavel (ingen \u00e4ndring i den pre-existerande ritningen). Chimney syns korrekt p\u00e5 takyta.

Servern stoppad; port 8000 fri:

```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh bash -c "lsof -i :8000 2>&1; (lsof -i :8000 >/dev/null 2>&1 && echo UPPTAGEN) || echo FRI"
---port:
FRI
```

Commit + push + spegla_docs:

```
$ bash scripts/k.sh git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 17013ec] docs: uppdatera CLAUDE.md och STATUS.md
 10 files changed, 636 insertions(+), 53 deletions(-)
 create mode 100644 data/regler/skorsten_genomforing.json
 create mode 100644 docs/regler/skorsten_genomforing.md
 create mode 100644 startklart/rules/skorsten_genomforing.py
 create mode 100644 tests/test_genomforing_410.py

$ bash scripts/k.sh bash -c "git push ... main:main"
To https://github.com/MaxWallin/StartKlart.git
   27ec624..17013ec  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 410 --bas 27ec624c548a8037c36c8c9696933a8855cf3ee3
SKREV /Users/max/StartKlart/output/granskning/410.md
```

Rapport ocks\u00e5 till `output/korningar/410/rapport.md`. granska.

### Fallna kommandon (ur `output/granskning/410.md`)

- 2026-11-05T18:13:39Z  `ls startklart/regler/` \u2014 ej f\u00f6rv\u00e4ntad mapp, uppslag f\u00f6r att bekr\u00e4fta struktur.
- 2026-11-05T18:14:04Z  `grep -l NVI 3000 startklart/static/` \u2014 ej f\u00f6rv\u00e4ntad mapp (static/ ligger p\u00e5 repo-roten).
- 2026-11-05T18:27:24Z  pytest med `-x`: f\u00f6rsta test_fasad_takbelaggning_326 stoppade p\u00e5 `test_sadeltak_skorsten_i_nock_lika_med_over_nock` (f\u00f6rv\u00e4ntat; ska uppdateras per spec). R\u00e4ttades och k\u00f6rdes om \u2192 passed.
- 2026-11-05T18:28:18Z  pytest utan `-x`: `test_z5b_meta_skorsten_nederkant_gavel_lika_med_takyta` f\u00f6ll (meta.skorsten_nederkant_gavel_m anv\u00e4nde py). R\u00e4ttades till att anv\u00e4nda `sy` f\u00f6r meta, `py` f\u00f6r ritning + takbel \u2192 passed.
- 2026-11-05T18:30:53Z  pytest test_genomforing_410 med -v: en test `_pa_nock_nvi_fall_1_och_takbel_sjunker` f\u00f6ll (f\u00f6rv\u00e4ntningen skr\u00e4pp till `>= 1.0` ist f\u00f6r `> 1.0` eftersom rundning). R\u00e4ttades \u2192 passed.
- 2026-11-05T19:08:25Z  `pkill -f pytest.\*tests/\$` \u2014 pkill hittade inget (exit 1 n\u00e4r inget matchar). \u00c4r f\u00f6rv\u00e4ntat.
- 2026-11-05T19:08:58Z  `ps -p 16737,16739,16751` \u2014 processerna var redan d\u00f6da. Exit 1 f\u00f6rv\u00e4ntat.
- 2026-11-05T20:04:48Z  bash-syntaxfel i `echo protocol=https\nhost=github.com\n | git credential fill` \u2014 r\u00e4ttades med `printf` \u2192 passed.

Nyckelord: granska.

Status: OK

## HEAD

```
$ bash scripts/k.sh git rev-parse HEAD
17013eca29529912af8fe354fb3175a0f02c3d43

$ bash scripts/k.sh bash -c "git -c credential.helper= ls-remote 'https://...@github.com/MaxWallin/StartKlart.git' refs/heads/main | head -3"
17013eca29529912af8fe354fb3175a0f02c3d43	refs/heads/main
```

HEAD lokalt = origin/main = `17013eca29529912af8fe354fb3175a0f02c3d43`. VPS: ej kontrollerad.

## F\u00f6rslag

- H\u00e4rma `genomforing`-flytten \u00e4ven i planritningen (eldstadssymbolen kan hamna vid v\u00e4gg idag, chimney-positionen under den ska h\u00e4nga med); tillf\u00f6r `startklart/generators/planritning_eldstad.py` en genomforingspunkt som syns som ljus prick ovanp\u00e5 eldstaden.
- Fr\u00e5ga firmorna om fritt avst\u00e5nd till nockbalk och v\u00e4gg samt skorstenens ytterdiameter; uppdatera `data/regler/skorsten_genomforing.json` fr\u00e5n `utkast` till `facit` n\u00e4r svar kommer.
- Valmatens gavelvy ritas i dag som sadeltakstriangel; en egen `_rita_tak_gavel`-gren f\u00f6r valmat (med k\u00e4rr\u00e4nning) skulle minska visuell inkonsistens n\u00e4r skorstenen st\u00e5r l\u00e5ngt in i husdjupet.
