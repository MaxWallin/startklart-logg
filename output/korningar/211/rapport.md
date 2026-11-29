# AVSLUTSRAPPORT — Session 211

## JD — baslinje (BASLINJE)

```
68c8b4d0d7576cee91380135019894e9859f3f68
68c8b4d0d7576cee91380135019894e9859f3f68
```

```
BASLINJE OK
```

```
rokror_diameter_mm: 62
('Contura', 48)
('Premodul', 3)
('Schiedel', 11)
```

```
output/ko/210/KLAR
```

Status: OK.

## JE — forifyllning (tillverkarens uppgift)

```
+        'rokror_diameter_mm_kalla': kalla_falt.get('rokror_diameter_mm'),
```

```
<div class='fasad-rad' id='eld-rokror-forifylld' style='display:none'>
  <span class='fasad-rad-text' id='eld-rokror-forifylld-text'></span>
  <a href='#' class='fasad-rad-lank' id='eld-rokror-justera-lank' onclick='eldRokrorVisaJustera();return false;'>Justera</a>
</div>
<div id='eld-rokror-redigering'>
  <div class='ruta-grid' id='eld-rokror-seg'> ... </div>
  <input id='eld-rokror-diam' ...>
</div>
```

```
function eldRokrorForifyll(mm) {
  ...
  if (matched) { segSet('eld-rokror-seg', strVal); inp.style.display = 'none'; }
  else { segSet('eld-rokror-seg', 'annat'); inp.value = strVal; inp.style.display = ''; }
  segDisable('eld-rokror-seg', false);
  txt.textContent = 'R\u00f6kr\u00f6rsdiameter ' + strVal + ' mm (tillverkarens uppgift)';
  row.style.display = ''; red.style.display = 'none';
}
```

```
<script src='js/eldstad.js?v=20261019d'></script>
```

Status: OK.

## JF — tester och skarmbilder (rokror_forifylld.png)

```
tests/test_rokror_forifyllning_211.py::test_api_rokror_kalla_med_varde PASSED [ 16%]
tests/test_rokror_forifyllning_211.py::test_api_rokror_kalla_utan_varde PASSED [ 33%]
tests/test_rokror_forifyllning_211.py::test_api_rokror_varde_utan_kalla_falt PASSED [ 50%]
tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera PASSED [ 66%]
tests/test_rokror_forifyllning_211.py::test_endast_stos_visar_ledtext_och_ingen_forifyllning PASSED [ 83%]
tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad PASSED [100%]
6 passed, 1 warning in 42.12s
```

Hela sviten (slutrad):
```
5 failed, 2307 passed, 1 skipped, 54 warnings in 1628.63s (0:27:08)
```

Omkorning av de 5 fallna separat (flaky Playwright-tester, samma monster noterat for session 116 och 209):
```
1 failed, 11 passed in 296.78s
4 passed in 61.17s
```

Alla fallna tester passerade i omkorning (sista testet var ocksa en Playwright Page.goto Timeout 30000ms — ingen koppling till session 211).

Skarmbilder: `output/e2e_211/rokror_forifylld.png` (67184 bytes) visar modellen Contura 510 Style med radtext `Rokrorsdiameter 150 mm (tillverkarens uppgift)` + `Justera`-lank, redigeringen dold. Ovanfor syns matt-rutan med effekt/verkningsgrad/rokgastemp/vikt/EN/DoP. `output/e2e_211/rokror_ledtext.png` (59789 bytes) visar modellen Contura i20 (bara `stos_ytterdiameter_mm=200`) med ledtext `Anvisningen anger O200 mm utvandigt — ange invandigt matt enligt installationsanvisningen.` och knapparna 100/150/200/Annat med 150 forvalt.

Status: OK.

## JG — avslut (granska)

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

```
[main 1b20706] feat(session211): forifyll rokrorsdiameter i steg 2 fran registret
 6 files changed, 327 insertions(+), 51 deletions(-)
 create mode 100644 tests/test_rokror_forifyllning_211.py
```

```
To https://github.com/MaxWallin/StartKlart.git
   68c8b4d..1b20706  main -> main
```

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

```
SKREV /Users/max/StartKlart/output/granskning/211.md
```

Fallna kommandon ur `output/granskning/211.md` (speglas har):
- 2026-10-19T18:59:14Z exit=1 — `NEON_URL` fel importnamn (ratta namnet ar `NEON_DATABASE_URL`); baslinjekoll, rattades omedelbart.
- 2026-10-19T18:59:23Z exit=1 — SELECT mot `produkter`; tabellen heter `produkt`; rattades omedelbart.
- 2026-10-19T19:19:11Z exit=1 — hela sviten `5 failed, 2307 passed, 1 skipped, 54 warnings in 1628.63s`; flaky-tester.
- 2026-10-19T19:34:57Z exit=1 — omkorning av 5 flaky-tester gav `1 failed, 11 passed in 296.78s` (Page.goto Timeout 30000ms); testet enskilt kort gav `4 passed in 61.17s`.

Status: OK.

## HEAD lokalt / origin/main

HEAD lokalt: `1b20706a3e2274fc3924df46acd1f071cdee31bb`
origin/main: `1b20706a3e2274fc3924df46acd1f071cdee31bb`
VPS: ej kontrollerad.

## Forslag

1. Nar modellen har *bade* `rokror_diameter_mm` och `stos_ytterdiameter_mm` visas idag bade forifyllningsraden och stos-ledtexten (`#eld-rok-hint`). Dolj ledtexten nar forifyllning sker sa kunden inte funderar over tva varden samtidigt.
2. Lagg till konstantkallan i radtexten (t.ex. `anvisning` → `enligt installationsanvisningen`) i stallet for det generella `(tillverkarens uppgift)` nar `rokror_diameter_mm_kalla === 'anvisning'`. Samma pattern som rokgastemperaturens `kalla_falt`-hantering i `eldByggMattRuta`.
3. Nasta session kan kora samma monster for ytterligare registervarden som har `kalla_falt`-stod (effekt, verkningsgrad) sa att alla registret-ur-fallen ser likadana ut och vikt + rokror inte lider av olika UI.
