# Session 472 — Rapport (2026-11-09)

Spec: `output/spec/472_visa_skorsten.md` (4188 bytes).
Granskning regelexpert: `output/granskning/472_regelexpert.md` — godkant (inga regelkrav rorda).

## VB — baslinje

Status: OK

```
$ bash scripts/k.sh git rev-parse HEAD
d6cb2b25d5e8aba3a117a004b656194bf3a85fcb
$ bash scripts/k.sh git rev-parse origin/main
d6cb2b25d5e8aba3a117a004b656194bf3a85fcb
```

Neon SELECT - 14 verifierade skorstensmodeller, tackning per falt:

```
ANTAL=14
  benamning             : 14/14
  dop_nummer            : 14/14
  en_standarder         : 3/14
  en_standarder_stod    : 3/14
  installationsbeteckningar : 11/14
  kalla_falt            : 14/14
  rokror_diameter_kalla : 3/14
  rokror_diameter_mm    : 14/14
  soknamn               : 3/14
  temperaturklasser     : 14/14
  tryckhallfasthet_m    : 11/14
  varumarke             : 3/14
EN_STANDARD: 14/14
```

Vad kunden ser idag efter vald skorstensmodell (dator 1440):
`skModChange` i `static/js/eldstad.js:3623-3634` fyller 4 readonly-falt
(`eld-sk-tillverkare`, `eld-sk-modell`, `eld-sk-inner-diam`,
`eld-sk-max-temp`) i manuellt-sektionen; ingen kompakt `Ur registret:`-rad
finns for skorsten (eldstaden har det via `eldByggMattRuta`).

Fasadsteg automatiska skorstensvarden (alla tre typer):
- `eld-skorsten-rad` (`eldstad.js:2402-2412`): "Skorstenens hojd over
  taket beraknas enligt branschstandard: X m over taktackningen (fall Y)."
- `eld-apunkt-rad` (`eldstad.js:2308-2330`): A-punkt i meter.
- `eld-cc-rad` (`eldstad.js:2311-2340`): cc skorsten-nock i meter.
- `eld-befintlig-krav-rad` (`eldstad.js:2355-2371`): "Krav enligt
  branschstandard: minst X m over taktackningen (fall Y)." (bara
  rokkanal=befintlig).

Hojdreglage behalls: `eld-skorsten-over-nock` 0,3-3,0 m (ny) +
`eld-befintlig-hojd` 0,3-5,0 m (befintlig).

## VC — andringar (KUNDFLODE=1)

Status: OK

1. `static/index.html:737` ny `<div id='sk-matt-ruta' class='matt-ruta' style='display:none;'></div>` efter `sk-mod-sel` i `sk-reg-sec`.
2. `static/js/eldstad.js:3627-3673` ny `_skMattRutaKompakt(mod)` + `skByggMattRuta(mod)`. `skModChange` kallar den. `skRensa` nollstaller. Gate `_KUNDFLODE === true`.
3. `startklart/routes/produkter.py:116` API-posten kompletterad med `dop_nummer`.

Match mot eldstadens rokror lases ur `_eldRokrorDiam()` (befintlig
funktion, `eldstad.js:1014-1018`): vid lika rundade mm visas
`innerdiameter 150 mm (passar eldstadens rokror 150 mm)`.

Fasadsteget: redan laaas-rader for alla tre typer i baslinjen - ingen
kodandring, verifierat i test `test_fasadsteget_las_rad_texter_oforandrade_i_js`.

For befintlig i rokkanalsektionen: ingen fast text om "kontrolleras
automatiskt i fasadsteget" finns i appen idag. Spec: "annars ingen ny
text, redovisa" - ingen ny text laggs till.

```
$ bash scripts/k.sh git diff --stat d6cb2b2..HEAD
 STATUS.md                        | 29 +++++++++++++++---------
 docs/status_arkiv.md             |  6 +++++
 scripts/bilder_472.py            | ...
 startklart/routes/produkter.py   |  1 +
 static/index.html                |  1 +
 static/js/eldstad.js             | 42 +++++++++++++++++++++++++++++-
 tests/test_visa_skorsten_472.py  | ...
```

## VD — tester, bilder, avslut

Status: OK

Nytt `tests/test_visa_skorsten_472.py` (10 tester):
- 6 statiska (sk-matt-ruta i HTML; `function skByggMattRuta`/`_skMattRutaKompakt`/`Ur registret:` i JS; etiketter med unicode-escape; API returnerar `dop_nummer`; fasadsteg-id finns; fasadsteg-texter oforandrade i JS).
- 4 Playwright (dator + iPhone las-rad med alla led; befintlig har ingen skorstensmodellrad; montorsflode KUNDFLODE=0 har ingen las-rad).

Lokal server KUNDFLODE=1, pytest tests/test_visa_skorsten_472.py + Tillatna + 466 + 470 + 449 + 414 + frontend_kontrakt + docs_storlek:

```
========================= 96 passed, 6 warnings in 296.15s (0:04:56) ==========================
```

Playwright-slutrad: alla Playwright-tester ingick i pytest-korningen ovan (ingen separat pytest-playwright-fil).

Bilder i `output/e2e_472/` via riktiga flodet (mock `/api/produkter/skorsten/*`, Taby 0160, Premodul 150 TL):
- `steg2_invandig_dator.png` (1440x900) och `steg2_invandig_iphone.png` (390x844): vald skorstensmodell "150 TL" och kompakt las-rad ordagrant: `Ur registret: innerdiameter 150 mm \u00b7 T450/T600 \u00b7 max r\u00f6kgastemperatur 450 \u00b0C \u00b7 EN 1856-1:2009 \u00b7 DoP 150-CPR-130626`. Ingen "passar eldstadens rokror"-tag eftersom eldstadens rokrordiameter ar tom i scenariot (ingen eldstadsmodell vald).
- `steg4_invandig_dator.png` + `_iphone.png`: fasadstegets las-rader ordagrant: `V\u00e4ggh\u00f6jd 2,75 m (standard)` [Justera], `Taklutning 27\u00b0 (standard)` [Justera], `Nockh\u00f6jd 5,0 m (ber\u00e4knad)` [Justera], `Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt branschstandard: 1,3 m \u00f6ver takt\u00e4ckningen (fall 1).` [Justera], `Avst\u00e5nd cc skorsten\u2013nock 1,85 m`. Reglaget (Justera) kvar.
- `steg4_befintlig_dator.png` + `_iphone.png`: reglaget `SKORSTENENS H\u00d6JD \u00d6VER TAKET VID SKORSTENEN (M)` 0,3-5,0 m med textfalt 1,0; hintraden `M\u00e4t lodr\u00e4tt fr\u00e5n takytan intill skorstenen till mynningen.`; kallraden `Krav enligt branschstandard: minst 1,3 m \u00f6ver takt\u00e4ckningen (fall 1).`; gul varning `Skorstenen uppfyller inte branschstandard (minst 1,3 m \u00f6ver takt\u00e4ckningen). Fr\u00e5ga kommunen om den godtar befintlig skorsten eller om den m\u00e5ste h\u00f6jas.`; `Avst\u00e5nd cc skorsten\u2013nock 1,85 m`.

STATUS.md uppdaterad (19794 bytes < 20000), 467 flyttat till `docs/status_arkiv.md`. Servern stoppad. `scripts/spegla_docs.py` kort. Commit och push:

```
$ git log -1 --oneline
a6cbde5 472: visa skorstensinformation i kundflodet som las-rad (KUNDFLODE=1)
$ git push origin main
   d6cb2b2..a6cbde5  main -> main
```

`scripts/granska.py --session 472 --bas d6cb2b25d5e8aba3a117a004b656194bf3a85fcb` kord, skrev `output/granskning/472.md`.

## Forslag

- API-posten for skorsten kunde kompletteras med `benamning` (14/14 i databasen) om Max vill visa produktkategori ("Flervaggig systemskorsten av metall") i las-raden. Spec tog inte upp detta, sa jag lamnade bort det.
- `material` och `ytterdiameter` ar 0/14 i registret. Innan de kan visas for kund behover sorteringsbotten fyllas pa i produktregistret.
- Fasadstegets las-rader ser sjalvklara ut nu nar jag tittat, men verifierat visuellt i steg 4-bilderna.

## HEAD

- Lokal: `a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856`
- origin/main: `a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856`
- VPS: ej kontrollerad (ingen deploy).
