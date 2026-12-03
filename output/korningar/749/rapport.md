# Session 749 - Fas B profiler + kundguide efter kartlaggningens komplettering 2026-12-02 (0184, 0183, 0139, 0187)

Spec: /Users/max/StartKlart/output/spec/749_fasB_komplettering.md (3365 bytes)
Ko: output/ko/749/ (PAGAR; ingen annan PAGAR utan KLAR/AVBRUTEN)
Start HEAD: a521acf... == origin/main. Working tree ren vid start (otrackad logs/server.pid ignorerad).

## BMO - profilerna (D)

Status: OK

Nyckelord: etjanst_svar

### 0184 (sokigo_byggr)

`startklart/data/kommuner/0184.json`:

- `etjanst_svar.byggstart` lades till med kalla:

```
"byggstart": {
  "etikett": "Ange \u00f6nskat datum f\u00f6r byggstart",
  "tvingande": false,
  "format": null,
  "steg": "\u00d6vrig information",
  "placering": "ovrig_information",
  "kalla": "kartlaggning_0184_2026-12-01.md komplettering 2026-12-02 - Steg 9 \u00d6vrig information (92 %): 'Ange \u00f6nskat datum f\u00f6r byggstart' (frivilligt, ingen *; inget format angivet i f\u00e4ltet)"
}
```

- `etjanst_svar.sista_knapp` null -> "Slutf\u00f6r" med kalla (Steg 10 Sammanfattningssida). `sista_knapp_not` borttagen.
- Nytt `etjanst_svar.mina_ombud_fraga` (villkorad, svar Nej) med kalla ur komplettering 2026-12-02.
- Ny `kundguide_noter`-rad om Mina ombud-fragan.

Verifiering:

```
bash scripts/k.sh python3 -c "from startklart.kommuner.profil import las_profil as _p; es=(_p('0184')['eldstad'] or {})['etjanst_svar']; import json; print(json.dumps({k:es[k] for k in ('byggstart','sista_knapp','sista_knapp_kalla','mina_ombud_fraga') if k in es}, ensure_ascii=False, indent=2))"
{
  "byggstart": {
    "etikett": "Ange \u00f6nskat datum f\u00f6r byggstart",
    "tvingande": false,
    "format": null,
    "steg": "\u00d6vrig information",
    "placering": "ovrig_information",
    "kalla": "kartlaggning_0184_2026-12-01.md komplettering 2026-12-02 - Steg 9 \u00d6vrig information (92 %): 'Ange \u00f6nskat datum f\u00f6r byggstart' (frivilligt, ingen *; inget format angivet i f\u00e4ltet)"
  },
  "sista_knapp": "Slutf\u00f6r",
  "sista_knapp_kalla": "kartlaggning_0184_2026-12-01.md komplettering 2026-12-02 - Steg 10 Sammanfattningssida (94 %): 'Slutf\u00f6r' (= sista knappen, skickar in)",
  "mina_ombud_fraga": {
    "etikett": "Vill du h\u00e4mta f\u00f6retag fr\u00e5n Bolagsverkets tj\u00e4nst 'Mina ombud' f\u00f6r bygg\u00e4renden?",
    "svar": "Nej",
    "villkorad": true,
    "steg": "Sammanfattningssida",
    "kalla": "kartlaggning_0184_2026-12-01.md komplettering 2026-12-02 - Steg 10 Sammanfattningssida: 'Vill du h\u00e4mta f\u00f6retag fr\u00e5n Bolagsverkets tj\u00e4nst Mina ombud f\u00f6r bygg\u00e4renden?' Nej"
  }
}
```

### 0183/0139 (sokigo_medborgarservice)

`startklart/data/kommuner/0183.json` och `0139.json`:

- `etjanst_svar.byggstart` nu villkorad post (enligt regelgranskning 749, FEL 1):

```
"byggstart": {
  "etikett": "Ange tidpunkt f\u00f6r planerad byggstart",
  "tvingande": false,
  "villkorad": true,
  "format": "MM/DD/\u00c5\u00c5\u00c5\u00c5",
  "steg": "Anm\u00e4lan",
  "kalla": "kartlaggning_0183_2026-12-01.md - Steg 2 Anm\u00e4lan: 'Ange tidpunkt f\u00f6r planerad byggstart' ... Komplettering 2026-12-02: f\u00e4ltet visades INTE (fanns 2026-12-01) \u2192 villkorad"
}
```

- `etjanst_svar.sista_knapp` null -> "Ans\u00f6k" med kalla ur komplettering 2026-12-02 (Steg 4 Personuppgifter, skickar in direkt, ingen granskningssida). `sista_knapp_not` borttagen.
- Nytt `etjanst_svar.personuppgifter_steg` (Namn/Personnummer/Adress forifyllda; Telefon/E-postadress frivilliga) med kalla.
- Ny `kundguide_noter`-rad som rekommenderar att Telefon/E-postadress fylls i.

Verifiering (0183 och 0139):

```
bash scripts/k.sh python3 -c "from startklart.kommuner.profil import las_profil as _p; [print(k, (_p(k)['eldstad'] or {})['etjanst_svar']['byggstart']['villkorad'], (_p(k)['eldstad'] or {})['etjanst_svar']['byggstart']['tvingande'], (_p(k)['eldstad'] or {})['etjanst_svar']['sista_knapp']) for k in ('0183','0139')]"
0183 True False Ans\u00f6k
0139 True False Ans\u00f6k
```

### 0187 (sokigo_medborgarservice)

`startklart/data/kommuner/0187.json`:

- `etjanst_svar.byggstart` tvingande null -> false, villkorad true (samma plattform/formular som 0183/0139 dar faltet forsvann 2026-12-02); format MM/DD/AAAA, steg Anmalan, kalla uppdaterad. `tvingande_not` borttagen.
- Sista_knapp 'Ans\u00f6k' oforandrad (satt sedan 748). Telefon/E-postadress markeras EJ som frivilliga (ingen kalla for 0187 enligt regelgranskning).

Verifiering:

```
bash scripts/k.sh python3 -c "from startklart.kommuner.profil import las_profil as _p; print(_p('0187')['eldstad']['etjanst_svar']['byggstart'])"
{'etikett': 'Ange tidpunkt f\u00f6r planerad byggstart', 'tvingande': False, 'villkorad': True, 'format': 'MM/DD/\u00c5\u00c5\u00c5\u00c5', 'steg': 'Anm\u00e4lan', 'kalla': "kartlaggning_0187_2026-12-01.md - Steg 2 Anm\u00e4lan: 'Datum f\u00f6r byggstart' med rubriken i formul\u00e4ret. Identisk plattform/formul\u00e4r med 0183/0139 d\u00e4r f\u00e4ltet var villkorat 2026-12-02 \u2192 villkorad"}
```

## BMP - kundguiden (T)

Status: OK

Nyckelord: kundguide

Andringar i `startklart/generators/kundguide.py`:

- `_bygg_fyll_i_717` sokigo_medborgarservice-grenen: byggstart med `villkorad=True` skriver nu "Om f\u00e4ltet 'Datum f\u00f6r byggstart' visas p\u00e5 sidan Anm\u00e4lan: ange planerat startdatum (MM/DD/\u00c5\u00c5\u00c5\u00c5). F\u00e4ltet \u00e4r inte obligatoriskt. Arbetet f\u00e5r inte p\u00e5b\u00f6rjas f\u00f6rr\u00e4n kommunen gett startbesked." (galler 0183/0139/0187). Icke-villkorade byggstart far oforandrad text.

Andringar i `startklart/mejl/innehall.py`:

- `sokanderoll_steg('0184')`: utokat med 'Ovrig information' (byggstart frivillig) och 'Sammanfattningssida' (Mina ombud villkorad: Nej).
- `sokanderoll_steg('0183'/'0139')`: ersatt tom lista med 'Personuppgifter'-steg som rekommenderar att Telefon/E-postadress fylls i (frivilliga).
- 0187 oforandrad (behaller 'Personuppgifter' utan frivilliga-markering - ingen kalla).

Guider genererade till `output/kartlaggning_749/guide_0184.txt / 0183.txt / 0139.txt / 0187.txt` via `output/korningar/749/gen_guides.py`:

```
0184 OK -> guide_0184.txt
0183 OK -> guide_0183.txt
0139 OK -> guide_0139.txt
0187 OK -> guide_0187.txt
```

Diff mot 748 (PDF-text extraherad med pymupdf): `output/korningar/749/diff_vs_748.txt` (531 rader). Nyckelrader for 0184/0183/0139:

- 0184: 'Granska och skicka in' -> 'Granska och klicka Slutf\u00f6r'; nya steg 'Ovrig information' (byggstart frivillig) och 'Sammanfattningssida' (Mina ombud villkorad Nej); ny kundguide-not om Mina ombud.
- 0183/0139: 'Granska och skicka in' -> 'Klicka Ans\u00f6k' + "skickas direkt / ingen granskningssida"; byggstart-rad i Fyll i-tabellen fick villkorad text "Om f\u00e4ltet ... visas p\u00e5 sidan Anm\u00e4lan: ange ... (MM/DD/AAAA). F\u00e4ltet \u00e4r inte obligatoriskt. Arbetet f\u00e5r inte p\u00e5b\u00f6rjas ..."; nytt 'Personuppgifter'-steg rekommenderar Telefon/E-postadress; ny kundguide-not.
- 0187: byggstart-raden fick samma villkorade formulering; i ovrigt oforandrad (Telefon/E-postadress ej frivilliga-markerade; sista_knapp Ans\u00f6k oforandrad sedan 748).

Verifiering via testerna (se BMQ nedan):

```
bash scripts/k.sh python3 -m pytest tests/test_kundguide_fasB_749.py -q
25 passed, 5 warnings in 2.79s
```

## BMQ - tester, commit

Status: STOPP (pre-existing svit-fail; commit ej utford)

Nyckelord: SAMLAT

### Nya + uppdaterade tester

Alla asserts foljer av 749:s specandringar + regelgranskning:

- Ny: `tests/test_kundguide_fasB_749.py` (25 tester): profil 0184/0183/0139/0187 (sista_knapp, byggstart, villkorad, kalla, mina_ombud), kundguide (Ovrig information, Sammanfattningssida, villkorad byggstartsrad, aldrig obligatorisk, Personuppgifter-steg med/utan frivilliga-markering, en sida).
- `tests/test_kundguide_fasB_742.py`: `test_sista_knapp_okand_for_0184` -> `test_sista_knapp_slutfor_for_0184` (Slutf\u00f6r nu bekraftad); `test_byggstart_saknas_for_0184` -> `test_byggstart_i_ovrig_information_for_0184` (byggstart finns men i Ovrig information-steget, ej i Fyll i-tabellen).
- `tests/test_kundguide_fasB_743.py`: `test_sista_knapp_generisk_for_okand_slut` -> `test_sista_knapp_ansok_direkt_for_0183_0139` (sista_knapp Ans\u00f6k nu bekraftad, 'skickas direkt / ingen granskningssida').
- `tests/test_kundguide_fasB_744.py`: `test_sokigo_sista_steg_saknar_bekraftelse_via_epost` forenklat - 0183/0139/0187 har nu alla 'skickas direkt' + 'ingen granskningssida'.
- `tests/fixtures/kommunprofil_baslinje_571.json`: regenererad efter sokanderoll_steg-andringar for 0184/0183/0139.
- `tests/test_kundguide_fasB_745.py`, `tests/test_kundguide_fasB_748.py`, `tests/test_pilotklart_fasB_746.py`, `tests/test_kommunprofil_571.py`: oforandrade; passerar utan andring.

Diff-stat:

```
bash scripts/k.sh git -C /Users/max/StartKlart diff --stat HEAD
 startklart/data/kommuner/0139.json            |  23 ++++--
 startklart/data/kommuner/0183.json            |  23 ++++--
 startklart/data/kommuner/0184.json            |  27 +++++--
 startklart/data/kommuner/0187.json            |  12 +--
 startklart/generators/kundguide.py            |  12 ++-
 startklart/mejl/innehall.py                   |  22 +++++-
 tests/fixtures/kommunprofil_baslinje_571.json | 103 ++++++++++++++++++++++----
 tests/test_kundguide_fasB_742.py              |  32 ++++++--
 tests/test_kundguide_fasB_743.py              |  22 +++---
 tests/test_kundguide_fasB_744.py              |  25 ++-----
 10 files changed, 220 insertions(+), 81 deletions(-)
```

(`tests/test_kundguide_fasB_749.py` otrackad, ca 320 rader.)

### Riktad kornig

```
bash scripts/k.sh python3 -m pytest tests/ -k "kundguide or pilotklart or profil" -q
582 passed, 15 skipped, 4286 deselected, 6 warnings in 128.80s (0:02:08)
```

### Sviten

```
bash scripts/k.sh bash scripts/svit.sh 749
grep '^FAS\|^SVIT RESULTAT' /tmp/svit_749.log
FAS A RESULTAT: passed=4785 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4861 failed=1 errors=0 skipped=21
```

Fas A hade 1 FAIL: `tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit`:

```
E       AssertionError: cacheversion 20261128 ar aldre an senaste js/css-commit 20261202
E       assert '20261128' >= '20261202'
tests/test_cacheversion_519.py:46: AssertionError
```

Diagnos:

```
bash scripts/k.sh git -C /Users/max/StartKlart log -1 --format="%cd %s" --date=format:%Y%m%d -- static/js static/css
20261202 Ko 747/748: Fas B som pilotkommuner + rattningar efter pilotkontroll och regelgranskning
bash scripts/k.sh grep "?v=" /Users/max/StartKlart/static/index.html | head -1
<link rel='stylesheet' href='css/main.css?v=20261128a'>
```

Felet ar PRE-EXISTING pa main vid sessionsstart: commit a521acf (748) andrade i `static/js` men bumpade INTE `?v=20261128a` i `static/index.html`. Mina andringar ror inte `static/*` eller `tests/test_cacheversion_519.py` (inte i specens listor).

Ej "kand instabil" (inte i svit_kundflode.txt, inte namnd i 748:s rapport); re-run skulle ge samma deterministiska fail.

### Pilotklart

```
bash scripts/k.sh python3 scripts/pilotklart.py --alla --ut output/korningar/749/pilotklart
Totalt: 17/18 PASS, 0 FAIL, 1 KAND LUCKA
  0114 (Upplands V\u00e4sby) KAND LUCKA (sektionsritning/gavelfasad genereras ej)
  [alla 17 ovriga PASS, inklusive fas B 0184/0183/0139/0187/0191/0380]
```

### Commit

Commit och push EJ utforda per spec-regel "Bara gront: commit". Sviten hade 1 FAIL (pre-existing).

Diffarna ligger ostagade (git status visar 10 modified + 1 untracked, se BMQ.diff-stat ovan).

## Forslag

Till Max, i prioritetsordning:

1. **Pre-existing cacheversion-bug fran 748**: `static/index.html` har `?v=20261128a` men 748:s commit a521acf andrade `static/js/pilot.js`, `static/js/ui.js` m.fl. Behovs bump: `?v=20261128a` -> `?v=20261202a` i alla fem rader (css/main.css, js/pilot.js, js/ui.js, js/api.js, js/map.js) + ev. fler. Inte i 749:s tillatna fillista; foreslar separat 749b-prompt eller att 749:s fillista utokas sa kan commit utforas.

2. **749-commiten vantar pa gront**: Nar cacheversion ar fixad kan commit "Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139)" skapas med 11 filer (10 modified + 1 untracked test).

3. **0184 Mina ombud-steget ej fullt kartlagt**: Kartlaggningen namner fragan pa Sammanfattningssidan men vilket steg den dyker upp pa en logik-niva ar inte belagt. Nasta BankID-session kan bekrafta om fragan visas (den visas t.ex. bara nar sokanderoll = Privatperson?). Villkorad formulering 'Om den visas' tacker fallet.

4. **0183/0139 byggstart visades 2026-12-01 men inte 2026-12-02**: Villkorad post i profilen tacker bada tillstanden. Om nasta BankID-session kan se villkoret (t.ex. 'bara om Enbostadshus') kan profilen berika faltet med `villkor: "..."`-nyckel.

5. **Pymupdf-import-varning i gen_guides-helper**: `fitz` deprecated, anvand `pymupdf`. Helper-script, inte produktion; kan uppdateras senare.

## HEAD lokalt / origin / status

HEAD lokalt: a521acf42519639ae80fd332528339aa57996522
origin/main: a521acf42519639ae80fd332528339aa57996522
VPS och startklart-ko ej kontrollerade per promptinstruktion.

git status:
```
On branch main
Your branch is up to date with 'origin/main'.
Changes not staged for commit:
	modified:   startklart/data/kommuner/0139.json
	modified:   startklart/data/kommuner/0183.json
	modified:   startklart/data/kommuner/0184.json
	modified:   startklart/data/kommuner/0187.json
	modified:   startklart/generators/kundguide.py
	modified:   startklart/mejl/innehall.py
	modified:   tests/fixtures/kommunprofil_baslinje_571.json
	modified:   tests/test_kundguide_fasB_742.py
	modified:   tests/test_kundguide_fasB_743.py
	modified:   tests/test_kundguide_fasB_744.py
Untracked files:
	tests/test_kundguide_fasB_749.py
```
