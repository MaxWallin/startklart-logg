# Kort granskning session 238

## COMMITS
711a15c feat(session238): rivningens karta: en zoomkontroll, flygbilden tacker hela ytan, unikt /ortofoto per fastighet

## FALLNA KOMMANDON
- 2026-10-21T14:18:39Z exit=1 find startklart/static -name \*.html -o -name \*.js
- 2026-10-21T14:18:43Z exit=1 ls startklart/webb/
- 2026-10-21T14:18:57Z exit=1 ls startklart/\*.html startklart/\*.js
- 2026-10-21T14:21:24Z exit=2 grep -n rv-map\\\|kb-map\\\|.map\,\\\|#rv-map static/index.html static/js/\*.css
- 2026-10-21T14:25:18Z exit=1 ls node_modules/
- 2026-10-21T14:29:00Z exit=1 python3 output/korningar/238/skarmbild.py \\u00d6ster\\u00e5ker MARGRETELUND 13 4 margretelund_desktop 1280 900
- 2026-10-21T14:29:23Z exit=1 python3 output/korningar/238/skarmbild.py $'�\226ster\\u00e5ker' MARGRETELUND 13 4 margretelund_desktop 1280 900
- 2026-10-21T14:30:32Z exit=1 python3 -c import subprocess\; subprocess.run\(\[\'python3\'\, \'output/korningar/238/skarmbild.py\'\, \'\\u00d6ster\\u0
- 2026-10-21T15:14:57Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-21T15:14:03Z  2488 passed, 1 skipped, 54 warnings in 1893.20s (0:31:33)

## TESTANDRINGAR
- Write tests/test_rivning_karta_238.py (ny)
- Edit tests/test_rivning_karta_238.py (ny)
  + ny: assert "'_ortofoto.png'" not in fp, 'delad fil kvar i fastighet.py'
- Edit tests/test_rivning_karta_238.py (ny)
  + ny: assert r['zoomar'] == 1, 'antal .leaflet-control-zoom: ' + str(r['zoomar'])

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NQ — baslinje
## NR — rättning
## NS — kontroll i webbläsaren
## NT — avslut

## FORSLAG
- `output/korningar/238/skarmbild.py` kunde generaliseras till ett verktyg under `scripts/` för kartkontroll (parametriserad kommun/trakt/block/enhet, både desktop och mobil). Nytta: snabb manuell kontroll av kartlagret vid framtida fastighetsregister-byten. Risk: liten — skriptet rör bara läsande endpoints.
- `_rvHamtaOrtofoto`-logiken kunde flyttas till en gemensam `startklart/static/js/karta_hamta.js` när kbInitMap (attefall) också byter till Lantmäteriets flygbild. Nytta: en enda ortofoto-anropare framöver. Risk: ingen förändring behövs före attefalls-övergången.
- Lägg en Playwright-test med riktig Leaflet (lokalt vendorerad `static/vendor/leaflet.js`) för starkare bevis att verklig minZoom + maxBounds täcker viewport. Nytta: mock-oberoende regressionsskydd. Risk: ökad bundel-storlek (~160 kB) och ännu en version att hålla aktuell.
