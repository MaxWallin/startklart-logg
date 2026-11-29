# Session 695 - Pilotkontrollen 11/11

Nyckelord: MATRIS, SAMLAT

## BGX - MATRIS

Status: AVVIKELSE (7/11 PASS; 4 FAIL redovisas som AVVIKELSE enligt spec)

Las MATRIS-strukturen i scripts/pilotklart.py och kartlaggningsfiler for 0123, 0163, 0186, 2321, 2380, 2580. Lagt till 6 poster i MATRIS med nycklar enligt spec. Kallan ar kartlaggningsfilerna; for 2321 (e-tjansten saknar eldstadsval, blankett) och 2580 (annan plattform, falt_id-struktur saknas i kartlaggning) satt 'etjanst_falt_med_id' till tom lista och 'fasad_paverkas_invandig' till None, extra nyckel 'kalla': 'profil' lagd.

Varden per ny kommun (fran kartlaggning):

- 0123 Jarfalla: 8 falt (atgard, byggnadstyp, fasad_paverkas, marke_modell, vikt, konstruktion, forbranningsluft, tilluftsintag; INGET installator), bilagor_n_falt=5, fasad_check=True
- 0163 Sollentuna: 9 falt (med installator), bilagor_n_falt=5, fasad_check=True
- 0186 Lidingo: 9 falt, bilagor_n_falt=7, fasad_check=True
- 2321 Are: 0 falt (blankett), bilagor_n_falt=5, fasad_check=True, kalla=profil
- 2380 Ostersund: 10 falt (marke_eldstad + marke_rokkanal som tva fritextfalt), bilagor_n_falt=7, fasad_check=True
- 2580 Lulea: 0 falt (annan plattform), bilagor_n_falt=4, fasad_check=True, kalla=profil

Korning lokalt (TestClient + mock):

```
Totalt: 7/11 PASS
  OK 0115 0117 0160 0162 0188 2321 2580
  FAIL 0123: etjanst.falt med falt_id: forvantade 8, fick 0; fasad_paverkas-falt saknas
  FAIL 0163: etjanst.falt med falt_id: forvantade 9, fick 0; fasad_paverkas-falt saknas
  FAIL 0186: etjanst.falt med falt_id: forvantade 9, fick 0; fasad_paverkas-falt saknas
  FAIL 2380: etjanst.falt med falt_id: forvantade 10, fick 0; fasad_paverkas-falt saknas
```

AVVIKELSE (forvantat vs faktiskt):
- 0123, 0163, 0186, 2380: kartlaggning dokumenterar 8-10 falt med falt_id i steg "Eldstad" (atgard/fasad_paverkas/byggnadstyp/marke_modell/vikt/konstruktion/installator/forbranningsluft/tilluftsintag, plus marke_eldstad+marke_rokkanal for 2380). API:et genererar inga falt eftersom `startklart/data/byggr/<kod>.json` saknar `etjanst_falt`-blocket. Enligt spec: profil/MATRIS ej andrad. Underlag for kvallens kartlaggning.
- 2321, 2580 passerade med tom etjanst_falt_med_id (markerade 'kalla': 'profil' i MATRIS).

Grund for AVVIKELSE: `grep -l etjanst_falt startklart/data/byggr/*.json` returnerar bara 0115, 0117, 0160, 0162, 0188 (de 5 ursprungliga pilotkommunerna).

## BGY - tester och commit

Status: OK

Uppdatering i tests/test_pilotklart.py:

```
-def test_matris_har_alla_fem_kommuner():
-    assert set(MATRIS.keys()) == {'0115', '0117', '0160', '0162', '0188'}
+def test_matris_har_alla_fem_kommuner():
+    assert set(MATRIS.keys()) == {
+        '0115', '0117', '0160', '0162', '0188',
+        '0123', '0163', '0186', '2321', '2380', '2580',
+    }
```

Inga andra forvantningar andrade.

Kor riktat:

```
pytest tests/test_pilotklart.py tests/test_pilotkontroll_657.py
37 passed, 1 warning in 8.65s
```

Lokal commit:

```
a3e3439 Ko 695: pilotkontrollen MATRIS for alla 11
 2 files changed, 79 insertions(+), 1 deletion(-)
```

Ingen push.

## Forslag

- Komplettera `startklart/data/byggr/0123.json`, `0163.json`, `0186.json`, `2380.json` med `etjanst_falt`-block (falt_id, etikett per logiskt falt) utifran BankID-kartlaggningarna. Nar det ar gjort blir 10/11 PASS. 2321 och 2580 passerar bara med tom lista (ingen separat plattform i kod).
- Kartlaggning behover verifiera falt_id-formatet for 0123 (JA-BYGG-PBL), 0163 (SOLL-BYGG-PBL), 0186 (eservice.lidingo.se/PBL), 2380 (minut.ostersund.se/PBL). Krysruta for "fasad_paverkas" ar bekraftad som Ja/Nej i alla fyra kartlaggningar.
- 2321 Are: utreda om pilotkontrollen bor koras alls, eller bytas mot blankett-validering (byggenheten@are.se). Nuvarande MATRIS validerar bara ZIP.
- 2580 Lulea: egen plattform (login.grandid.com + Open ePlatform eldstadstjanst), eldstadsanmalan som egen tjanst. MATRIS-nycklar for 'etjanst_falt_med_id' behover troligen en annan struktur (kryssrutor + 'Anmalan'-steg).

## HEAD

```
lokalt:    a3e3439 Ko 695: pilotkontrollen MATRIS for alla 11
origin:    f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern
VPS:       ej kontrollerad
git status: On branch main, 2 commits ahead of origin/main, clean
```
