# Kort granskning session 694

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-29T13:05:47Z exit=1 python3 /Users/max/StartKlart/scripts/pilotklart.py --ut /Users/max/StartKlart/output/korningar/694/pilotklart
- 2026-11-29T13:06:26Z exit=1 python3 -c $'\nimport json\nfor kod in [\'0117\',\'0123\']:\n    d = json.load(open(\'/Users/max/StartKlart/startklart/d
- 2026-11-29T13:09:06Z exit=1 python3 -c $'\nimport geopandas as gpd, os\nfi = \'/Users/max/StartKlart/data/fi_0191\'\nf = [x for x in os.listdir(fi) 

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BGU - inventering av de 11 (nyckelord: inventering)
Status: OK
## BGV - testfastigheter for 7 nya (nyckelord: testfastigheter)
Status: OK
## BGW - rangordning (nyckelord: SAMLAT)
Status: OK

## FORSLAG
1. Kortaste vag till 11/11 PASS i pilotklart utan Max: lagg 0123, 0163, 0186,
2321, 2380, 2580 i scripts/pilotklart.py:MATRIS. Bygger pa kartlaggningarna
som redan finns (fasad_rokkanal_typer, bilagor_n_falt kan las ur
startklart/data/kommuner/<kod>.json). Fas A2 enligt plan.
2. 0160 Taby saknar kartlaggningsfil. Tabys e-tjanst (service.taby.se) ar nivab3
enligt profilen men ingen kartlaggning dokumenterad. Overvag en snabb
inloggad session dar innan kvallsplaneringen.
3. Topp i rangordningen: storstader Goteborg/Malmo/Linkoping saknar plattform
och eldstadssida i 685-data. Om fokus ar mall-aterbruk i Sokigo-gruppen
lonar det sig att bortrensa storstader manuellt och gora Kungsbacka 1384
(25k smahus, sokigo_byggr, niva1-kandidat, eldstadssida) till mall for
Sokigo-storstader istallet.
4. Testfastigheter utan adress: adress finns inte i LM-byggnadslagret. Vid
behov kan adress hamtas ur LM Belagenhetsadress GPKG eller konstateras via
kartdata innan kartlaggningens BankID-login.
