# AVSLUTSRAPPORT — Session 286

## VH — baslinje

```
$ bash scripts/k.sh git rev-parse HEAD
2b9a9e966c13ff43f0d063c5ab8013a03e06f9bc
$ bash scripts/k.sh git rev-parse origin/main
2b9a9e966c13ff43f0d063c5ab8013a03e06f9bc
$ bash scripts/k.sh ls output/ko/285/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 2b9a9e966c13ff43f0d063c5ab8013a03e06f9bc
STOPP: arbetskatalogen ar inte ren
```

HEAD lokalt = origin/main = `2b9a9e9`. `output/ko/285/KLAR` finns.

Grep varför korten doldes utan cookie i dag:

```
$ bash scripts/k.sh grep -n "pilot-bakom\|dolj.*bakom" static/js/pilot.js
static/js/pilot.js:5:  function elBakom(){ return document.getElementById('pilot-bakom'); }
static/js/pilot.js:24:      visa(bakom);
static/js/pilot.js:27:      dolj(bakom);
```

`static/js/pilot.js:27` kallar `dolj(bakom)` när `pilotsparr && !ok`. `#pilot-bakom` wrapper omslöt hela startsidans view-cats (hero, section-labels, pilot-grid, cat-grid), så korten doldes med.

Nyckelord: BASLINJE.

**Status: AVVIKELSE** (pre-existerande ospårade `startklart/data/{byggnad_,fi_}*/`-mappar från lokal serverkörning — gör arbetskatalogen "inte ren" vid baslinjekontroll. Ej orsakad av denna session.)

## VI — startsidan med kort och kodruta

Krav 1-2 uppfyllda:
- `static/index.html`: `#view-cats` flyttad ut ur `#pilot-bakom`. `#pilot-bakom` wrapper kvar runt wizarderna med `display:none;min-height:1px`.
- `static/js/pilot.js`: `uppdateraKort(hasCookie)` växlar kortklass mellan `.start-card` (utan cookie) och `.pilot-card` (med cookie). `visaKod()` scrollar till kodrutan, fokuserar fältet och skriver "Ange pilotkod för att fortsätta.".
- `static/js/ui.js:buildPilotCards`: `window.pilotHarCookie()` väljer klass och onclick (startar flödet eller öppnar kodrutan).
- `static/css/main.css`: `.start-card` delar styling med `.pilot-card`.
- JS/CSS-versioner i `index.html` → `20261026a`.

Bilder i `output/korningar/286/`:

```
$ bash scripts/k.sh ls output/korningar/286/*.png
output/korningar/286/efter_ratt_kod_dator.png
output/korningar/286/efter_ratt_kod_iphone.png
output/korningar/286/klick_eldstad_utan_cookie_dator.png
output/korningar/286/klick_eldstad_utan_cookie_iphone.png
output/korningar/286/pilotkoder_dator.png
output/korningar/286/pilotkoder_iphone.png
output/korningar/286/startsidan_utan_cookie_dator.png
output/korningar/286/startsidan_utan_cookie_iphone.png
```

Beskrivning: `startsidan_utan_cookie_dator` visar kodrutan överst (Pilot-rubrik, text, Pilotkod-fält, Fortsätt-knapp) och under den hela startsidan — pilot-info, hero "Välj vad du behöver hjälp med", section-labels, Eldstad- och Rivning-korten, "Kommer snart" med Bygga nytt / Bygga till / Installationer / Vatten & Avlopp / Mark & Tomt. `startsidan_utan_cookie_iphone` samma innehåll på 390×844. `klick_eldstad_utan_cookie_dator` visar kodrutan med fokus på input (blå ram) + den röda raden "Ange pilotkod för att fortsätta.", korten syns oförändrat under. `efter_ratt_kod_dator` visar sidan utan kodrutan — pilot-info, hero och korten. Nyckelord: korten.

**Status: OK**

## VJ — adminsidan

Krav 3 uppfyllt:
- `startklart/pilotkod_store.py:lista_koder` returnerar `kod_norm`.
- `startklart/routes/pilotkod.py:pilot_koder_lista` lägger `kod`-fält i svaret.
- `static/pilotkoder.html`: `<header>` med `.logo-dot` + `Start<span>Klart`, `main`-wrapper, `<th>Kod</th>` mellan Namn och Aktiv, `.tbl-wrap { overflow-x:auto }` + `table { min-width:520px; white-space:nowrap }` för iPhone-rullning.
- `static/js/pilotkoder.js` renderar `k.kod` mellan `k.namn` och `k.aktiv`.

```
$ bash scripts/k.sh ls output/korningar/286/pilotkoder_*.png
output/korningar/286/pilotkoder_dator.png
output/korningar/286/pilotkoder_iphone.png
```

`pilotkoder_dator`: StartKlart-logga överst, "Pilotkoder"-rubrik, formulär "Kod | Namn | Ny kod"-knapp, tabellrubriker "Namn | Kod | Aktiv | Senast använd | Antal", en rad med Test 286 | eldanorrtaljetest286 | Ja | 2026-10-26 | 2 + "Stäng av"-knapp. `pilotkoder_iphone`: samma på 390 bred — tabellen scrollar horisontellt inom wrap-divan utan att sidan själv rullar. Nyckelord: pilotkoder.

**Status: OK**

## VK — tester och avslut

Ny testfil `tests/test_pilotkod_ratt_286.py` (10 tester, alla PASSED):

```
$ bash scripts/k.sh python3 -m pytest tests/test_pilotkod_ratt_286.py -v 2>&1 | tail -15
tests/test_pilotkod_ratt_286.py::test_koder_endpoint_returnerar_kod_falt PASSED
tests/test_pilotkod_ratt_286.py::test_pilotkoder_sida_har_kod_kolumn PASSED
tests/test_pilotkod_ratt_286.py::test_pilotkoder_sida_har_startklart_header PASSED
tests/test_pilotkod_ratt_286.py::test_utan_cookie_korten_syns_och_rutan_overst_dator PASSED
tests/test_pilotkod_ratt_286.py::test_utan_cookie_korten_syns_iphone PASSED
tests/test_pilotkod_ratt_286.py::test_klick_eldstad_utan_cookie_oppnar_inte_flodet PASSED
tests/test_pilotkod_ratt_286.py::test_ratt_kod_sedan_klick_pa_eldstad_oppnar_flodet PASSED
tests/test_pilotkod_ratt_286.py::test_med_cookie_visar_ingen_ruta PASSED
tests/test_pilotkod_ratt_286.py::test_pilotkoder_har_kod_kolumn_pa_sidan PASSED
tests/test_pilotkod_ratt_286.py::test_pilotkoder_iphone_ingen_horisontell_sidrullning PASSED
```

Hela sviten mot nystartad lokal server (standardmiljö), slutraden:

```
2708 passed, 5 skipped, 57 warnings in 2147.18s (0:35:47)
```

285:s testfil fortfarande grön:

```
$ bash scripts/k.sh python3 -m pytest tests/test_pilotkod_285.py 2>&1 | tail -2
======================== 22 passed, 1 warning in 58.74s ========================
```

Commit + push:

```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   2b9a9e9..1d43dc5  main -> main
```

Spegling:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Granskning:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 286 --bas 2b9a9e9
SKREV /Users/max/StartKlart/output/granskning/286.md
```

Fallna kommandon ur `output/granskning/286.md`:
- 2026-10-26T14:36:18Z `python3 scripts/baslinje.py` exit=1 (sex pre-existerande ospårade data-mappar)
- 2026-10-26T14:36:31Z `git check-ignore startklart/data/byggnad_0115/` exit=1 (filer inte gitignored)
- 2026-10-26T14:50:39Z `python3 scripts/screenshots_286.py` exit=1 (sys.path saknade projektroten; rättat)
- 2026-10-26T14:52:25Z `python3 scripts/screenshots_286.py` exit=1 (admin-cookie saknades i iPhone-iteration; rättat)
- 2026-10-26T16:27:20Z `lsof -i :8000` exit=1 (ingen output = port fri)

Serverstatus: `stoppad`. Nyckelord: granska. VPS: ej kontrollerad.

**Status: OK**

## Förslag

- Lägg till `startklart/data/byggnad_*/` och `startklart/data/fi_*/` i `.gitignore` i en separat husrensnings-commit — annars faller `baslinje.py` i varje session (`AVVIKELSE` i VH).
- Tidsstämpelraderna "Senast uppdaterad: 2026-10-26 (session N)" i STATUS.md bumpas manuellt och det är lätt att glömma — ett litet skript som läser översta session-rubriken och synkar raden skulle fånga avvikelser automatiskt.
- Spar-knappen på `/pilotkoder` saknar återkoppling vid framgång (lägg till en kort "Sparat" en sekund efter ny kod läggs till) — litet men förbättrar admin-UX märkbart för pilotpartner.

## HEAD lokalt / origin/main / VPS

- HEAD lokalt: `1d43dc54bf9d133ddef8e476f1c10adb5d19fc8e`
- origin/main: `1d43dc54bf9d133ddef8e476f1c10adb5d19fc8e`
- VPS: ej kontrollerad
