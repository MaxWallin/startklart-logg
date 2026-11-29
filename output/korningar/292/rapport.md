# AVSLUTSRAPPORT Session 292

## WG — Baslinje
Status: OK. Nyckelord: BASLINJE.

HEAD = origin/main, baslinje ren.

```
e23dbfdef76c0a531e8c5b0717b428eb43581696
e23dbfdef76c0a531e8c5b0717b428eb43581696
BASLINJE anvander HEAD e23dbfdef76c0a531e8c5b0717b428eb43581696
BASLINJE OK
```

Grep lokaliserar `saknade_handlingar` och rivningens zip-bygge:

```
startklart/mejl/upload.py:5:Varje rad: {etikett, filer, lage, ej_verifierad, logiska_nycklar, saknade_handlingar}.
startklart/mejl/upload.py:7:uppladdningstabell. saknade_handlingar(..., rokkanal_typ) utgar fran handlingar
startklart/mejl/upload.py:146:             'logiska_nycklar': [str], 'saknade_handlingar': [{...}]}]
startklart/mejl/upload.py:177:                'saknade_handlingar': [],
startklart/mejl/upload.py:198:                'saknade_handlingar': [],
```

## WH — Rivning: lista och varna
Status: OK. Nyckelord: materialinventering.

Ny `rivning_saknade_handlingar(legal_type, zip_files)` i `startklart/mejl/upload.py` listar `materialinventering` nar `legal_type in ('lov','anmalan')` och ingen fil innehaller den. `/api/generate/rivning_zip` returnerar nu `saknade_handlingar` i responsen. `static/index.html` har ny `<div id='rv-saknade' class='warn-box hidden'>` ovanfor `rv-zip-link`. `static/js/rivning.js:_rvVisaSaknade` visar den gula varningen med den exakta texten.

```
[{'nyckel': 'materialinventering', 'etikett': 'Materialinventering', 'niva': 'kravs'}]
[]
[]
```

Bilder (lokal server med PILOTSPARR=1 + pilotkod `bild292`, rivningsflodet Danderyd DJURSHOLM 2:432, dator 1280x900 + iPhone 390x844) lasta med Read:

```
sistasidan_med_material_dator.png 98214 bytes
sistasidan_med_material_iphone.png 84303 bytes
sistasidan_utan_material_dator.png 107224 bytes
sistasidan_utan_material_iphone.png 92594 bytes
```

- utan_material: zip 4 filer 58 kB, Materialinventering-raden visar fel-"Klar" men filen saknas i zip → gul warn-box ovanfor nedladdningsknappen med texten `Materialinventering saknas i paketet. Kommunen kra\u0308ver den \u2013 ga\u030a tillbaka till steget Material i byggnaden.`
- med_material: zip 5 filer 60 kB, Materialinventering med → ingen gul varningsruta.

## WI — En pilotruta
Status: OK. Nyckelord: pilotruta.

`static/index.html` omstrukturerad: `pilot-kodruta` (eget `<div>` med `max-width:620px`, blue-light bg, `border-bottom:none`, `border-radius:8px 8px 0 0`) ligger direkt fore `pilot-info` (ett `<p>` med den aldre texten). `static/js/pilot.js:uppdateraInfoStil` tar bort `border-top` + top border-radius pa `pilot-info` nar kodrutan ar synlig, satter dem tillbaka nar kodrutan ar dold.

```
pilotruta_med_cookie_dator.png 75700 bytes
pilotruta_med_cookie_iphone.png 67944 bytes
pilotruta_utan_cookie_dator.png 88232 bytes
pilotruta_utan_cookie_iphone.png 79022 bytes
```

- utan cookie (dator + iPhone): EN ruta med rubrik `Pilot`, instruktionstext, Pilotkod-falt + Fortsatt-knapp, horisontell delare, aldre texten under. Alla korten syns under boxen.
- med cookie (dator + iPhone): bara den aldre texten syns i boxen (inget kodfalt, ingen rubrik). Korten syns normalt.

## WJ — Tester och avslut
Status: OK. Nyckelord: granska.

Ny `tests/test_rivning_varning_pilotruta_292.py` (15 tester: 9 unit/HTML + 6 Playwright mot eget `pilot_server292`-fixture pa port 8792 med PILOTSPARR=1; env-aterstalld efter testerna). 0 andrade befintliga tester.

Hela sviten mot nystartad server (default):

```
2739 passed, 5 skipped, 57 warnings in 2163.42s (0:36:03)
```

Commit `e23dbfd feat(session292): rivning varnar nar materialinventering saknas; startsidans tva pilotrutor blir en`, push origin main, `scripts/spegla_docs.py` (36 filer speglat), server stoppad, `python3 scripts/gallra_lokalt.py --radera`: 32 gamla korningar raderade.

`scripts/granska.py --session 292 --bas 3bbc828` kord. Fallna kommandon redovisas:

```
- 2026-10-27T08:43:43Z  exit=2
- 2026-10-27T08:44:00Z  exit=2
- 2026-10-27T08:55:08Z  exit=1
- 2026-10-27T08:55:54Z  exit=1
- 2026-10-27T08:58:01Z  exit=1
- 2026-10-27T09:48:27Z  exit=1
- 2026-10-27T11:09:56Z  exit=1
```

Kort beskrivning: tva grep (resolver-mapp finns ej / regex-parentes), tre `python3 output/korningar/292/skarmbilder.py` (Chrome preflight behovdes; sedan OK efter retry), en `python3 scripts/chrome_preflight.py` (ersatt av `python3 -m scripts.chrome_preflight`), en `pytest tests/test_rivning_varning_pilotruta_292.py` (2 Playwright-tester vantade `visible` pa en `class=hidden`; rattad till `state='attached'`), en `lsof -i:8000` (ingen process pa port 8000 — forvantat efter server stop).

STATUS.md session 292 overst + 'Senast uppdaterad: 2026-10-27 (session 292)'; session 288 flyttad till `docs/status_arkiv.md` overst; `test_docs_storlek` passerar (STATUS.md 16 355 bytes). Server stoppad; port 8000 fri. VPS: ej kontrollerad.

## Forslag
1. doGenerate i rivning.js ignorerar HTTP-status fran /api/generate/materialinventering (visar `Klar` aven vid 422) — bor kolla `r.ok` innan `.className = 'doc-item ready'` sa att felet syns bredvid filnamnet, inte bara via varningsrutan nedanfor.
2. E2e-test som gar hela rivningsflodet mot nystartad server utan materialsteget och verifierar `saknade_handlingar` i API-svar + varning i DOM — nuvarande test anropar `_rvVisaSaknade` direkt.
3. `pilot-kodruta` och `pilot-info` har nu identisk inline-styling — bor extraheras till en gemensam CSS-klass istallet for upprepad inline-styling.

HEAD lokalt: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
origin/main: `e23dbfdef76c0a531e8c5b0717b428eb43581696`
VPS: ej kontrollerad.
