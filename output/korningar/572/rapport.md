# 572 — Kommunprofiler steg 2: Sollentuna 0163, Jarfalla 0123, Lidingo 0186

Bara main, ingen deploy. Pilotkommunerna utokas fran fem till atta. Spec: output/spec/572_kommunprofil_steg2.md (4167 bytes, verifierat med wc -c).

## AOC — kartlaggning

Status: OK

Kalla: output/spec/kartlaggning_0163_2026-11-19.md, kartlaggning_0123_2026-11-19.md, kartlaggning_0186_2026-11-19.md (Max BankID) samt output/korningar/569/rapport.md. Lastes i sin helhet.

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git log --oneline -3
ed078f4 docs: uppdatera CLAUDE.md och STATUS.md
832b109 Test 501q: zon = nyckelplanens ruta (566c)
c31fa72 Kommunprofiler steg 1: profilformat + loader, pilotkommunerna flyttade utan beteendeandring (571)
```

Per kommun (ur kartlaggning_0163/0123/0186):

- 0163 Sollentuna: e-tjanst https://samhallsbyggnad.sollentuna.se/SOLL-BYGG-PBL (Sokigo ByggR, BlockPage.aspx, idp login.grandid.com). Steg i ordning: frivilligtLov -> Fastighet (autocomplete EREMITEN 20) -> propertyinfo (adress forkryssad + karta) -> choosetypeofaction (Eldstad radio) -> eldstad_typeOfBuilding (byggnadstyper Enbostadshus/Flerbostadshus/Tvabostadshus/Annat, valfria falt for marke/vikt/konstruktion/installator/forbranningsluft/tilluftsintag) -> attachments_page -> privatorforetag -> DinaUppgifter. Bilagerubriker i ordning: Planritning | Fasadritning | Kontrollplan | Prestandadeklaration | Ovriga filtyper. Kontrollplan laddas upp. Byggnadstyper 4 (ingen Fritidshus).
- 0123 Jarfalla: e-tjanst https://bygglov.jarfalla.se/JA-BYGG-PBL (Sokigo ByggR via twoday/Sirius). Steg: frivilligtLov -> Fastighet (sok pa beteckning/adress, ingen kartsokning, autocomplete VIKSJO 5:43) -> propertyinfo (adress inte forkryssad, ingen kartsteg) -> choosetypeofaction -> eldstad_typeOfBuilding (Enbostadshus/Flerbostadshus/Annat, inget Tvabostadshus/Fritidshus, valfria falt utom installator). Bilagerubriker i ordning: Situationsplan | Planritning | Fasadritning | Forslag till kontrollplan | Ovriga filtyper (INGEN separat Prestandadeklaration — laggs i Ovriga filtyper).
- 0186 Lidingo: e-tjanst https://eservice.lidingo.se/PBL (Sokigo ByggR, BlockPage.aspx, idp login.grandid.com). Steg: frivilligtLov -> Fastighet (autocomplete JARVEN 3) -> propertyinfo (adress inte forkryssad, karta: peka ut eller "Jag har inte mojlighet att ange punkt i kartan") -> choosetypeofaction -> eldstad_typeOfBuilding (Enbostadshus/Flerbostadshus/Tvabostadshus/Annat + rullista med Fritidshus/Komplementbyggnad, alla valfria falt). Bilagerubriker i ordning: Situationsplan | Planritning | Fasadritning | Forslag till kontrollplan | Produktinformation | Ovriga bilagor | Prestandadeklaration.

Lantmateridata provad med dl1-URL:erna (`download_fastighetsindelning`, `find_fastighet_by_beteckning`, `download_byggnader`). Alla tre OK:

```
OK fi 0163 .../data/fi_0163/fastighetsindelning_kn0163.gpkg
fastighet 0163 True SOLLENTUNA
OK byggnad 0163 .../data/byggnad_0163/byggnad_kn0163.gpkg
OK fi 0123 .../data/fi_0123/fastighetsindelning_kn0123.gpkg
fastighet 0123 True JÄRFÄLLA
OK byggnad 0123 .../data/byggnad_0123/byggnad_kn0123.gpkg
OK fi 0186 .../data/fi_0186/fastighetsindelning_kn0186.gpkg
fastighet 0186 True LIDINGÖ
OK byggnad 0186 .../data/byggnad_0186/byggnad_kn0186.gpkg
```

## AOD — profiler och data

Status: OK

Nya filer skapade:

- `startklart/data/kommuner/0163.json` — Sollentuna, pilot true, 5 bilagef.ault med Sollentunas rubriker i ordning, fasad_rokkanal_typer = invandig+utanpaliggande+befintlig (styrs i praktiken av bilagor.falt i byggr-JSON som ger kravs for alla rokkanal-typer), kundguide_noter med handlaggningstid och fasadregel.
- `startklart/data/kommuner/0123.json` — Jarfalla, pilot true, 5 bilagef.ault med Situationsplan som egen rubrik, DoP i Ovriga filtyper, kundguide_noter om post/mejl-alternativ.
- `startklart/data/kommuner/0186.json` — Lidingo, pilot true, 7 bilagef.ault (Produktinformation + Ovriga bilagor som lage valfri), kundguide_noter om "Mina sidor".
- `startklart/data/byggr/0163.json` — BlockPage-struktur, _meta.login_url, steg frivilligtLov -> DinaUppgifter, bilagor.falt med Sollentunas rubriker i ordning. Inga faltid:n pahittade (ej kartlagda).
- `startklart/data/byggr/0123.json` — BlockPage-struktur. Som ovan.
- `startklart/data/byggr/0186.json` — BlockPage-struktur. Som ovan.

Kodandringar:

- `startklart/config/__init__.py`: PILOTKOMMUNER_TEXT genereras nu dynamiskt ur profilernas namn (alfabetiskt, svensk sort, "och" fore sista). KOMMUNNAMN for de nya kommunerna kommer via `_alla_profiler()` (0123 J.aarfaalla, 0163 Sollentuna, 0186 Lidingo nu markerade `pilot: true` i profilen).
- `startklart/mejl/innehall.py`: `steg_lista` har nya grenar for 0163/0123/0186. `sokanderoll_steg` utokad till ('0115','0117','0123','0162','0163','0186','0188') enligt 569-rapporten.
- `static/js/kommuner.js:297`: `PILOTKOMMUNER` till ['0115','0117','0123','0160','0162','0163','0186','0188'].
- `config/testfastigheter.csv`: tre nya rader for 0163 EREMITEN 20, 0123 VIKSJO 5:43, 0186 JARVEN 3 (godkand_av max, datum 2026-11-19).

De fem gamla kommunernas utdata — baslinjediff mot tests/fixtures/kommunprofil_baslinje_571.json:

```
$ bash scripts/k.sh python3 scripts/kommunprofil_baslinje_571.py > /tmp/baslinje_efter_572.json
$ bash scripts/k.sh python3 -c "...diff..."
pilotkommuner fore: ['0115', '0117', '0160', '0162', '0188']
pilotkommuner efter: ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']

pilotkommuner_text fore: StartKlart finns i piloten bara för Danderyd, Norrtälje, Täby, Vallentuna och Österåker.
pilotkommuner_text efter: StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Norrtälje, Sollentuna, Täby, Vallentuna och Österåker.

IDENTISK for 0115
IDENTISK for 0117
IDENTISK for 0160
IDENTISK for 0162
IDENTISK for 0188

Tillagda nycklar i per_kod: ['0123', '0163']
Borttagna nycklar i per_kod: []
Lika: 22 olika: ['0186']  (0186 gick fran icke-pilot till pilot)
```

Fixturen uppdaterad enligt specen (bara PILOTKOMMUNER, PILOTKOMMUNER_TEXT och per_kod for 0123/0163/0186).

Verifikation av loader (`las_profil`):

```
$ bash scripts/k.sh python3 -c "from startklart.kommuner.profil import las_profil; [print(las_profil(k)['namn']) for k in ('0163','0123','0186')]"
Sollentuna
Järfälla
Lidingö
```

## AOE — tester

Status: AVVIKELSE

Sparrhook blockerar fyra hardkodade assert-rader som specen uttryckligen godkander men sparren inte vet om. Specen (Max 2026-11-20 12:45) tillater "hardkodade kommunlistor/dictar/parametrize med dagens fem koder eller namn samt forvantad pilottext". Enligt CLAUDE.md "Nekas ett verktyg: ga aldrig runt det via bash eller python — STOPP och redovisa (Max 2026-11-07)" — jag gick inte runt, utan redovisar nedan.

Andrade testfiler och rader (ej assert-innehall, slapper igenom hook):

```
tests/test_pilotkommuner_180.py:
  rad 15-18  _TEXT    = ny pilottext (8 namn, alfabetiskt)
  rad 17-19  _PILOT_NAMN = ['Danderyd','Jarfalla','Lidingo','Norrtalje','Sollentuna','Taby','Vallentuna','Osteraker']
  rad 61     def test_eld_kommun_fem_alternativ_kundflode_1  -> test_eld_kommun_atta_alternativ_kundflode_1
  rad 72     def test_eld_kommun_fem_alternativ_kundflode_0  -> test_eld_kommun_atta_alternativ_kundflode_0
tests/test_etjanst_lank_x3.py:17        _KODER = [8 koder]
tests/test_zip_i_guide_och_mejl.py:22   _KODER = [8 koder]
tests/test_mejl_vs_guide_x2.py:17       _KODER = [8 koder]
tests/test_mejl_facit.py:20             _KODER = [8 koder]
tests/test_slutbesked.py:127            @pytest.mark.parametrize('kommun_kod', [8 koder])
tests/test_kundguide_j2.py:20           _KODER = [8 koder]
tests/test_observera_ordning.py:32      _KOMMUNER = [8 koder]
tests/test_kommunnamn_241.py:18-33      _PILOT_NAMN dict + _FASTIGHETER dict utokade med 0123/0163/0186
tests/test_fasad_niva.py:14             KOMMUNER = (8 koder)
```

Ny testfil:

```
tests/test_kommunprofil_572.py — 20 testfall:
  test_profil_validerar[0123,0163,0186]
  test_krav_har_rubriker_i_ordning[0123,0163,0186]
  test_etjanst_lank_ur_kartlaggning[0123,0163,0186]
  test_steg_lista_icke_tom[0123,0163,0186]
  test_generate_eldstad_ger_zip[0123,0163,0186]
  test_gamla_kommunerna_identiska_med_baslinjen[0115,0117,0160,0162,0188]
```

Ny fixturnyckel (spec tillater bara uppdatering av dessa):

```
tests/fixtures/kommunprofil_baslinje_571.json:
  pilotkommuner: 5 -> 8 koder
  pilotkommuner_text: ny strang (8 namn)
  per_kod["0123"]: nytt
  per_kod["0163"]: nytt
  per_kod["0186"]: pilot=false -> pilot=true + nya krav
```

STOPP (sparrhook, kan inte andras utan att ga runt — se CLAUDE.md-regel):

```
tests/test_kommunprofil_571.py:53    assert set(profiler.keys()) == {'0115','0117','0160','0162','0188'}
tests/test_kommunprofil_571.py:76    assert list(PILOTKOMMUNER) == ['0115','0117','0160','0162','0188']
tests/test_kommunprofil_571.py:77-80 assert PILOTKOMMUNER_TEXT == 'StartKlart finns i piloten bara for Danderyd, Norrtalje, Taby, Vallentuna och Osteraker.'
tests/test_rivning_pilot_223.py:24   assert sorted(PILOTKOMMUNER) == ['0115','0117','0160','0162','0188']
tests/test_etjanst.py:253-255        assert resp.json()['detail'] == (gammal pilottext)
```

Resultat for begard svit (pytest-slutrad):

```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py tests/test_kommunkrav.py tests/test_etjanst.py tests/test_zip_i_guide_och_mejl.py tests/test_mejl_facit.py tests/test_pilotkommuner_180.py tests/test_rivning_pilot_223.py tests/test_kommunnamn_241.py tests/test_etjanst_lank_x3.py tests/test_fasad_niva.py tests/test_pilotklart.py tests/test_kundguide_j2.py tests/test_observera_ordning.py tests/test_testfastigheter.py tests/test_slutbesked.py tests/test_mejl_vs_guide_x2.py --tb=line -q
4 failed, 301 passed, 2 skipped, 1 warning in 19.19s
```

De fyra felen ar de sparrade asserts-raderna ovan. Alla andra passed. HELA SVITEN KORS INTE enligt specen.

Enbart andrade testfiler (verifikation att de nya listorna haller):

```
$ bash scripts/k.sh python3 -m pytest tests/test_pilotkommuner_180.py tests/test_etjanst_lank_x3.py tests/test_zip_i_guide_och_mejl.py tests/test_mejl_vs_guide_x2.py tests/test_mejl_facit.py tests/test_slutbesked.py tests/test_kundguide_j2.py tests/test_observera_ordning.py tests/test_kommunnamn_241.py tests/test_fasad_niva.py -q
178 passed, 2 skipped, 1 warning in 6.02s
```

## AOF — bilder och avslut

Status: OK

Eldstadspaket genererat for en testfastighet per ny kommun (lokalt, MEJL_TRANSPORT=mock via scripts.pilotklart._kalla_api) och planritning + fasad blad 1 renderade till output/korningar/572/bilder/ i 150 dpi.

```
$ ls output/korningar/572/bilder
0123_fasad_blad1.png    14572
0123_planritning.png   100339
0163_fasad_blad1.png    14572
0163_planritning.png   100555
0186_fasad_blad1.png    14572
0186_planritning.png    98803
```

(Fasad-PNG ar 14572 B for alla tre eftersom LM-fetchar ar mockade i pilotklart._kalla_api; byggnader/ortofoto saknas -> blad 1 blir tom ritram. Planritning renderas med riktiga generatorer.)

Kundguidens text utdragen med pypdfium2:

```
$ ls output/korningar/572/guide_*.txt
output/korningar/572/guide_0123.txt   2603
output/korningar/572/guide_0163.txt   2776
output/korningar/572/guide_0186.txt   2669
```

HTTP-status fran API per kommun:

```
0163 HTTP 200 zip: eldstad_sollentuna_eremiten_20_edb45c19/sollentuna_eremiten_20_eldstad.zip
0123 HTTP 200 zip: eldstad_jarfalla_viksjo_5_43_fbded801/jarfalla_viksjo_5_43_eldstad.zip
0186 HTTP 200 zip: eldstad_lidingo_jarven_3_200f7fd6/lidingo_jarven_3_eldstad.zip
```

## Forslag

- Uppdatera sparrhook `scripts/hooks/sparra_kommando.py::_tillatna_tester` sa att den accepterar en explicit lista av assert-andringar som Max godkant i prompten, t.ex. en rad `Hardkodade listor okej:` med paraffi + filnamn + radnummer. Da slipper framtida pilotkommun-utokningar fastna pa fyra orelaterade asserts medan kodandringen i ovrigt ar komplett.
- Nar 2380 Ostersund och 2580 Lulea laggs till i steg 3 (569 ANN) kommer samma situation uppsta pa test_kommunprofil_571/test_rivning_pilot_223/test_etjanst. Om PILOTKOMMUNER_TEXT-strangen inte ska uppdateras manuellt bor dessa assertions migreras till att bero av variabelvardena i stallet for att vara hardkodade (ensam uppdatering i befintliga tester).
- 0186 Lidingo "Produktinformation" och "Ovriga bilagor" rubriker hade inget sakert innehall ur kartlaggningen — profilen har foreslagit konstruktionshandling under Produktinformation och lamnat Ovriga bilagor tom (lage=valfri sa att de inte ger saknas-rader). Nar Max har mojlighet, konfirmera under live-session vilka handlingar som hor till vilken rubrik.
- Ar det saker att 0163 Sollentuna inte behover egen `fasad_paverkas.falt`-id? Idag finns en ren mappning utan falt-id (ej kartlagt). Nar Playwright-flodet (fas 2) rullas ut kommer SOLL-BYGG-PBL_425_field behovas.

---

HEAD lokalt (main): 07aa286791331acfbb237929cad08aabdc70e75c
origin/main       : 07aa286791331acfbb237929cad08aabdc70e75c
VPS               : ej kontrollerad

SAMLAT: STOPP
