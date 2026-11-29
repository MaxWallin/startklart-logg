AVSLUTSRAPPORT session 401 — Deploy-kontroll av produktion 65d0133 efter deploy 399

## KM — förkontroll

Status: OK

Spec-storlek (`bash scripts/k.sh wc -c output/spec/401_kontroll_prod_lasande.md`):

```
    4881 /Users/max/StartKlart/output/spec/401_kontroll_prod_lasande.md
```

`git switch main` / `git pull --ff-only` / HEAD / origin/main:

```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
0732215a0dfc0caaf96858952eec14413de36449
0732215a0dfc0caaf96858952eec14413de36449
```

`python3 scripts/baslinje.py --head 0732215a0dfc0caaf96858952eec14413de36449`:

```
BASLINJE OK
```

`output/ko/399/KLAR`:

```
/Users/max/StartKlart/output/ko/399/KLAR
```

`python3 -m scripts.chrome_preflight` (EN gång):

```
variant=ny_profil omg=1 status=200 ms=14090
OK variant=ny_profil omg=1
```

BASLINJE OK, HEAD = origin/main = `0732215a0dfc0caaf96858952eec14413de36449` (40 tecken), session 399 KLAR finns, Chrome-preflight OK (status 200, första försöket).

## KN — kontroll i produktion

Status: OK

**Punkt 1 — e2e_prod.py fem kommuner** (via `output/e2e_prod_401/kor.py` utan `--skicka`, Chrome med `--no-proxy-server`, mot `https://startklart.ai`, körningar via `bash scripts/k.sh`):

```
0160 LAHALL 12:9 (--rokkanal befintlig --innervagg-ja framfor,vanster): e2e_prod OK, run_id=eldstad_taby_lahall_12_9_5bd65566
0188 MARUM 8:32 (utan rokrorsklick enligt scripts/e2e_prod.py:244): e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_8faf81c3
0115 HACKSTA 1:14: e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_a43c0a76
0117 MARGRETELUND 13:4: e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_b9d98169
0162 MENJA :6: e2e_prod OK, run_id=eldstad_danderyd_menja_6_e7a564ba
```

Zip-innehåll per kommun (`cat output/e2e_prod_401/<kod>/zip.txt`):

```
=== 0160 ===
    50531  11-05-2026 06:20   kundguide.pdf
    15417  11-05-2026 06:20   1_Situationsplan.pdf
    15524  11-05-2026 06:20   2_Planritning.pdf
    15724  11-05-2026 06:20   3_Fasadritning.pdf
   537334  11-05-2026 06:20   4_Prestandadeklaration_eldstad.pdf
     2779  11-05-2026 06:20   5_Kontrollplan.pdf
=== 0188 ===
    50994  11-05-2026 06:22   kundguide.pdf
    13822  11-05-2026 06:22   1_Situationsplan.pdf
    15208  11-05-2026 06:22   2_Planritning.pdf
    15653  11-05-2026 06:22   3_Fasadritning.pdf
   537334  11-05-2026 06:22   4_Prestandadeklaration_eldstad.pdf
     2783  11-05-2026 06:22   5_Kontrollplan.pdf
=== 0115 ===
    50998  11-05-2026 06:22   kundguide.pdf
    15765  11-05-2026 06:22   1_Fasadritning.pdf
    15021  11-05-2026 06:22   2_Planritning.pdf
    14360  11-05-2026 06:22   3_Situationsplan.pdf
   537334  11-05-2026 06:22   4_Prestandadeklaration_eldstad.pdf
     2779  11-05-2026 06:22   5_Kontrollplan.pdf
=== 0117 ===
    51321  11-05-2026 06:24   kundguide.pdf
    15011  11-05-2026 06:24   1_Planritning.pdf
    15795  11-05-2026 06:24   2_Fasadritning.pdf
   537334  11-05-2026 06:24   3_Prestandadeklaration_eldstad.pdf
    15326  11-05-2026 06:24   4_Situationsplan.pdf
     2789  11-05-2026 06:24   5_Kontrollplan.pdf
=== 0162 ===
    50931  11-05-2026 06:34   kundguide.pdf
    15098  11-05-2026 06:34   1_Planritning.pdf
    15619  11-05-2026 06:34   2_Fasadritning.pdf
     2775  11-05-2026 06:34   3_Kontrollplan.pdf
   537334  11-05-2026 06:34   4_Prestandadeklaration_eldstad.pdf
    14586  11-05-2026 06:34   5_Situationsplan.pdf
```

Fasadritning finns i alla fem zippar.

Antal sidor i kundguide.pdf per kommun (`pymupdf`):

```
0160 kundguide sidor: 1
0188 kundguide sidor: 1
0115 kundguide sidor: 1
0117 kundguide sidor: 1
0162 kundguide sidor: 1
```

Danderyd (0162) är 1 sida — under spec-gränsen "hogst 2".

Sista sidan (resultatsida) per kommun (`cat output/e2e_prod_401/<kod>/resultatsida_text.txt`):

```
MARKE: 5 handlingar klara
...
DOC_LIST:
  - Situationsplan | PDF
  - Planritning | Skala 1:100 | PDF
  - Fasadritning | PDF
  - Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
  - Kontrollplan | Förslag till kontrollplan | PDF
  - Kundguide | Steg för steg för dig | PDF
KUNDFLODE: mejlsteget doljs
```

Skriptet följer fem steg (Fastighet → Uppgifter → Planritning → Fasad → Handlingar) — Fasad före Handlingar.

**Punkt 2 — UI-flöde Taby LAHÄLL 12:9 (output/e2e_prod_401/extra/)** via `kor_bilder.py` (Chrome `--no-proxy-server`, `channel='chrome'`, `wait_until='domcontentloaded'`, `antal_van=2` sa övervåningen visas):

Startsida-labels (`cat extra/startsida_dator_labels.txt`, `startsida_iphone_labels.txt`):

```
[
  "Bygga till eller ändra",
  "Installationer",
  "Vatten & Avlopp",
  "Mark & Tomt"
]
```

`startsida_dator_1440.png` (visuell inspektion via Read): rubrik "Välj vad du behöver hjälp med", pilotrutan överst, sektionen "Tillgängligt i piloten" med två kort (Eldstad + Rivning), sektionen "Kommer snart" med fyra blurrade kort (Bygga till eller ändra, Installationer, Vatten & Avlopp, Mark & Tomt) — ingen "Bygga nytt".

`startsida_iphone.png` (visuell inspektion): samma layout anpassad till 390x844, 2 pilotkort (Eldstad, Rivning) ovanpå 4 "Kommer snart"-kort i 2x2-grid.

`steg2_iphone.png` (full_page): wizard-stegmätaren visar 5 steg (Fastighet, Uppgifter, Planritning, Fasad, Handlingar), ELDSTAD-sektionen visar VARUMÄRKE Contura vald + MODELL "510 Style" vald. Faktarutan under modellen innehåller "Rökrörsdiameter 150 mm (tillverkarens uppgift)". Längre ner på sidan syns RÖKKANAL med "Befintlig skorsten" vald (radioknapp markerad + blå ram), under den "Ny invändig rökkanal" gråad med "KOMMER SNART"-etikett, och under den "Ny utanpåliggande skorsten" gråad med "KOMMER SNART"-etikett.

Forsok-klick-diagnostik (`cat extra/steg2_iphone_forsok_klick.txt`):

```
{
  "invandig": {"fore": false, "efter": false, "disabled": true},
  "utanpaliggande": {"fore": false, "efter": false, "disabled": true},
  "befintlig_checked": true
}
```

`invandig` och `utanpaliggande` är `disabled=true` och klick ändrade inget. `befintlig` förblir valt.

Faktarutans text (`cat extra/steg2_iphone_info.txt`):

```
510 Style
Nominell effekt 5 kW
Verkningsgrad 80 %
Rökgastemperatur 359 °C
Rökrörsdiameter 150 mm (tillverkarens uppgift)
Vikt 105 kg (tillverkarens uppgift)
Provad enligt EN 16510-2-1:2022
Prestandadeklaration C510-CPR-251015
```

`steg3_rum_dator_1440.png` och `steg3_rum_iphone.png` (visuell inspektion): sektionen "RUM" bottenvåning visar fyra knappar på en rad — Vardagsrum (vald, aktiv), Kök, Sovrum, Annat. Under den, sektionen "I VILKET RUM GÅR SKORSTENEN GENOM ÖVERVÅNINGEN?" visar fyra knappar på en rad — Sovrum (vald, aktiv), Vardagsrum, Kök, Annat. Ingen "Hall"-knapp i någon rad. Eldstaden är placerad mitt i rumsritningen med en flamma-ikon och två gröna pilar med etiketter "0,6 m" och "1,6 m" till husets ytterväggar. Stegmätaren överst visar 5 steg (Fastighet, Uppgifter, Planritning, Fasad, Handlingar). Ingen bokstav "A" över eldstaden.

Rum-info (`cat extra/steg3_rum_dator_info.txt`):

```
"bottenvaning": [
  {"label": "Vardagsrum", "active": true, "aria_pressed": "true"},
  {"label": "Kök", "active": false, ...},
  {"label": "Sovrum", "active": false, ...},
  {"label": "Annat", "active": false, ...}
],
"overvaning": [
  {"label": "Sovrum", "active": true, "aria_pressed": "true"},
  {"label": "Vardagsrum", "active": false, ...},
  {"label": "Kök", "active": false, ...},
  {"label": "Annat", "active": false, ...}
],
"hall_knappar": []
```

Planritning ur UI-zip med övervåning (`output/e2e_prod_401/kor_plan.py`, PyMuPDF 200 dpi) — `plan_ov.png`:

```
=== sida 1 ===
Planritning – Eldstad – Bottenvåning (skala 1:100)
Täby Lahäll 12:9
VARDAGSRUM
Ingen innervägg inom 1 m från eldstaden.
Skorstenen passerar övervåningen i: Sovrum
Ytterväggens insida
Brandavstånd 500 mm
0,6 m
1,6 m
Skala 1:100 (A4)
```

Visuell inspektion av `plan_ov.png`: rubrik "Planritning – Eldstad – Bottenvåning (skala 1:100)", undertext "Täby Lahäll 12:9". Husets form (polygon med ytterväggens insida som streckad linje) ritas med rumsnamn `VARDAGSRUM` skrivet inom huset. Eldstaden markerad med röd streckad cirkel (Brandavstånd 500 mm) och orangerod flamma-ikon innanför. Två gröna pilar med etiketter "1,6 m" (upp-vänster mot övervägg) och "0,6 m" (nedåt mot övervägg). Ingen bokstav "A" över eldstaden eller nära den. Under husbilden: "Ingen innervägg inom 1 m från eldstaden." och "Skorstenen passerar övervåningen i: Sovrum" — exakt som specifikationen begär. Rumsnamn, pilar och etiketter ligger inom husets kontur. "Skala 1:100 (A4)" i foten.

e2e_prod_401.

## KO — avslut

Status: OK

STATUS.md uppdaterad: session 401-blocket överst, session 396 flyttad till `docs/status_arkiv.md`, `Senast uppdaterad: 2026-11-05 (session 401)`.

Dokstorlek-test (`python3 -m pytest tests/test_docs_storlek.py -v`):

```
5 passed in 0.16s
STATUS.md: 16433 bytes (gräns 20000)
CLAUDE.md: 29994 bytes (gräns 30000)
```

Commit + push (`git commit -m 'docs: kontroll av produktion (session 401)' && git push origin main`):

```
[main 55c1a5d] docs: kontroll av produktion (session 401)
 2 files changed, 19 insertions(+), 11 deletions(-)
   0732215..55c1a5d  main -> main
```

Övriga avslutssteg:

```
$ python3 scripts/kontrollera_integritet.py
...
RESULTAT: OK

$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh status
stoppad

$ bash -c 'if lsof -ti:8000 2>/dev/null; then echo upptagen; else echo fri; fi'
port 8000 fri
```

`python3 scripts/granska.py --session 401 --bas 0732215a0dfc0caaf96858952eec14413de36449`:

```
SKREV /Users/max/StartKlart/output/granskning/401.md
```

Fallna kommandon (ur `output/granskning/401.md ## FALLNA KOMMANDON`):

```
- 2026-11-04T20:01:30Z  exit=1  ls -la tests/test_svit_sh*.py
- 2026-11-04T20:06:34Z  exit=1  lsof -i :8000
- 2026-11-05T06:38:05Z  exit=1  kor_bilder.py dator (eldp4f.active timeout — innervagg ej satt)
- 2026-11-05T06:40:07Z  exit=1  kor_bilder.py iphone (plan_ov.zip saknas — rendera innan generera)
- 2026-11-05T06:42:06Z  exit=1  kor_plan.py (eldp4f.active timeout)
- 2026-11-05T06:46:13Z  exit=1  kor_plan.py (wait_for_function timeout)
- 2026-11-05T06:48:28Z  exit=1  kor_plan.py (wait_for_function timeout)
- 2026-11-05T06:50:40Z  exit=1  kor_plan.py (wait_for_function 30000ms timeout — eldInnerCoords)
- 2026-11-05T06:52:32Z  exit=1  kor_plan.py (wait_for_function 20000ms timeout — eldp3.active)
- 2026-11-05T07:12:09Z  exit=1  lsof -ti:8000 (ingen träff när porten var fri)
```

Orsak till `kor_plan.py`-fallen: `eldValideraSteg2()` returnerade false eftersom `eld-barande-konstruktion` och `eld-forbranningsluft` var tomma. Efter att fälten fylls och `antal_van=2` sätts i steg 1 fungerar hela flödet (övervåningen blir synlig och planritningen får "Skorstenen passerar övervåningen i: Sovrum").

granska.

## Förslag

- Lägg till `docs/ref/kundflode_utredning.md`-not eller `scripts/e2e_prod.py --antal-van 2`-flagga så övervåningsfallet kan köras utan hjälp-skript. I dag defaultar e2e_prod till 1 våning, vilket gjorde att 0160-zippen för deploy 399 saknade övervåningssidan tills `kor_plan.py` byggdes. Nytta: en entrypoint för alla kommande kontroll-sessioner som behöver övervåningsplan. Risk: liten (en flagga).
- `_vanta(page, '#eldp3')` med default `state='attached'` returnerar direkt eftersom panelen alltid finns i DOM. Byt till `state='visible'` eller `wait_for_function(... classList.contains('active'))` i både `scripts/e2e_prod.py` och i mall-skripten under `output/e2e_prod_<NNN>/`. Nytta: slipper falsk-positiv progress när validering tyst ratar step-bytet. Risk: ingen.
- `scripts/e2e_prod.py` genererar kundguide på en sida för alla fem kommuner i kundflödet (även Danderyd som historiskt varit 2 sidor). Specen tillåter "Danderyd hogst 2" — men när alla är 1 sida kan guiderna tryckas i 1-sida-format utan risk för överfyllnad. Nytta: ensar layouten. Risk: kan överfyllas när fler fält/handlingar läggs till.

## HEAD

- HEAD lokalt: 55c1a5d08fb0cc3a210b1245df1e25d3e17a3c2d
- origin/main: 55c1a5d08fb0cc3a210b1245df1e25d3e17a3c2d
- VPS: ej kontrollerad
