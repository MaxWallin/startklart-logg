# AVSLUTSRAPPORT — Session 189

## GD — baslinje och källan för rökgastemperaturen

Status: OK

Baslinje (`python3 scripts/baslinje.py --head de5e200`):
```
BASLINJE OK
```

Hela sviten med lokal server (standardmiljö):
```
2248 passed, 1 skipped, 54 warnings in 1094.68s (0:18:14)
```

SELECT 10 slumpvisa verifierade eldstäder — `rokgas_temp_c`, `rokgas_temp_stos_c`, `kalla_falt->>'rokgas_temp_c'`:
```
('Contura', 'i10', '290', '290', 'stos')
('Contura', '130', '337', '337', 'stos')
('Contura', '34T', '300', '300', 'stos')
('Jøtul', 'F 200 V2', '276', '276', 'stos')
('Contura', 'i60', '334', '334', 'stos')
('Jøtul', 'F 520', '305.0', '305', 'stos')
('Jøtul', 'F 500 ECO', '310', '310', 'stos')
('Jøtul', 'F 400 ECO', '296.0', '296', 'stos')
('Contura', '520T Style', '359.0', '359', 'stos')
('Contura', '320', '369', '369', 'stos')
```

Alla verifierade eldstäder: `('stos', 270)`. Värdet kommer alltid ur prestandadeklarationen; tilläggsraden `(tillverkarens uppgift)` på Rökgastemperatur aktiveras bara när källan ligger utanför `stos`/`nominell` (ska inte hända med dagens täckning). Vikt får alltid `(tillverkarens uppgift)` enligt specifikationen. Nyckelord: BASLINJE.

## GE — rutan

Status: OK

Kodändring:
- `startklart/routes/produkter.py:46-74` — `_bygg_eldstad_post` lägger till `rokgas_temp_c_kalla` ur `specs.kalla_falt`.
- `static/index.html:502` — ny `<div id='eld-matt-ruta' class='matt-ruta'>` direkt under `#eld-mod-sel` i `#eld-reg-sec`.
- `static/css/main.css:187-194` — nya klasser `.matt-ruta`, `.matt-ruta-titel`, `.matt-ruta-rad`, `.matt-ruta-fot` som använder designsystemets variabler.
- `static/js/eldstad.js` — `_eldFmtEffekt` (decimalkomma, inga onödiga nollor), `_eldFmtVg` (round(vg*100)+' %'), `_eldRad`, `eldByggMattRuta(mod)`; anropas i `eldModChange` och i `eldBrandSelect` (rensar vid varumärkesbyte).

API-svaret för kontrollprodukterna:
```
110 EN 16510-2-1:2022 effekt=5.0 vg=0.79 rok=349 kalla=stos vikt=65.0 dop=C110-CPR-251015
i41 EN 16510-2-1:2022 effekt=7.0 vg=0.81 rok=328 kalla=stos vikt=None dop=Ci41-CPR-251015
```

Nya tester (ny fil `tests/test_matt_ruta_189.py`, 2 tester) — KUNDFLODE=1 (modell med vikt och utan, mobil 390 px) och KUNDFLODE=0:
```
tests/test_matt_ruta_189.py::test_matt_ruta_kundflode_med_och_utan_vikt PASSED [ 50%]
tests/test_matt_ruta_189.py::test_matt_ruta_kundflode_av PASSED          [100%]

============================== 2 passed in 28.02s ==============================
```

Skärmbilder (öppnade med Read, beskrivna):
- `output/e2e_189/matt_ruta.png` — desktop, kundflödet, modell `110`. Rubrik `110`, Nominell effekt `5 kW`, Verkningsgrad `79 %`, Rökgastemperatur `349 °C` (ingen tagg eftersom källa=stos), Vikt `65 kg (tillverkarens uppgift)`, Provad enligt `EN 16510-2-1:2022`, Prestandadeklaration `C110-CPR-251015`. Grå fotnot: `Uppgifterna kommer ur tillverkarens prestandadeklaration.`.
- `output/e2e_189/matt_ruta_mobil.png` — 390 px bred. Samma innehåll ryms snyggt; raden `Vikt` och `Prestandadeklaration` wrappar inte, hela rutan hålls inom bredden.

Nyckelord: Nominell effekt.

## GF — svit

Status: OK

Hela sviten med lokal server (standardmiljö) efter kodändringen:
```
2250 passed, 1 skipped, 54 warnings in 1137.74s (0:18:57)
```

Förväntat 2248 passed + 2 nya + 1 skipped. Fick 2250 passed + 1 skipped. OK.

`scripts/e2e_prod.py` mot `http://localhost:8000` (server startad med `KUNDFLODE=1 MEJL_AKTIV=1`), utan `--skicka`, utmapp `output/e2e_189/<kod>/`:
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_5f4b523c
e2e_prod OK, run_id=eldstad_danderyd_menja_6_0422801f
```

`zip.txt` 0160:
```
Archive:  output/e2e_189/0160/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    50906  10-18-2026 20:00   kundguide.pdf
  1077487  10-18-2026 20:00   1_Situationsplan.pdf
    13844  10-18-2026 20:00   2_Planritning.pdf
    15599  10-18-2026 20:00   3_Fasadritning.pdf
   537334  10-18-2026 20:00   4_Prestandadeklaration_eldstad.pdf
     2779  10-18-2026 20:00   5_Kontrollplan.pdf
---------                     -------
  1697949                     6 files
```

`zip.txt` 0162:
```
Archive:  output/e2e_189/0162/paket.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    51520  10-18-2026 20:01   kundguide.pdf
    13686  10-18-2026 20:01   1_Planritning.pdf
    15506  10-18-2026 20:01   2_Fasadritning.pdf
     2775  10-18-2026 20:01   3_Kontrollplan.pdf
   537334  10-18-2026 20:01   4_Prestandadeklaration_eldstad.pdf
  1053346  10-18-2026 20:01   5_Situationsplan.pdf
---------                     -------
  1674167                     6 files
```

`falt_steg4.txt` båda kommuner:
```
forhandsvisning: ok
```

Fallna kommandon under sessionen:
```
2026-10-18T17:17:39Z  exit=2   python3 scripts/baslinje.py  (saknad --head; kört om med --head de5e200 → BASLINJE OK)
2026-10-18T17:18:02Z  exit=1   python3 -c ... from startklart.db import db  (fel API; kört om med get_pool)
2026-10-18T17:48:02Z  exit=1   grep -n testfastigheter config/testfastigheter.csv  (sökterm fanns ej i filen; cat visade innehållet)
2026-10-18T17:56:56Z  exit=1   python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 ... --takform sadeltak  (TimeoutError 15 s på forhandsvisning — fasadsteget döljdes utan KUNDFLODE=1; servern startades om med KUNDFLODE=1 MEJL_AKTIV=1, andra körningen OK)
2026-10-18T17:59:10Z  exit=1   cat output/e2e_189/0160/zip.txt output/e2e_189/0160/falt_steg4.txt ...  (falt_steg4.txt saknades efter föregående fall; produceras i andra körningen)
2026-10-18T18:18:24Z  exit=127 wait 80370  (PID var inte barn till shell; kontrollerades i stället via pgrep)
2026-10-18T18:21:27Z  exit=1   lsof -i :8000  (tomt resultat efter server stop — port är fri)
```

Inga ändrade tester, inga skippade tester. Nyckelord: passed.

## GG — avslut

Status: OK

Commits:
```
86fc35c docs: uppdatera CLAUDE.md och STATUS.md
598ba40 feat(session189): eldstadens matt under modellvalet
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   de5e200..598ba40  main -> main
To https://github.com/MaxWallin/StartKlart.git
   598ba40..86fc35c  main -> main
```

STATUS.md session 189 överst, 186 → arkiv, `test_docs_storlek` passerar (`5 passed in 0.09s`, STATUS.md 19 786 bytes).

Avslutsskript:
```
pilotklart.py: Totalt: 5/5 PASS
sok_personnummer.py: Inga personnummer hittade.
kontrollera_integritet.py: RESULTAT: OK
spegla_docs.py: Speglat 30 filer till /Users/max/StartKlart/output/docs
server.sh stop: stoppad
granska.py --session 189 --bas de5e200: SKREV /Users/max/StartKlart/output/granskning/189.md
```

Port 8000:
```
# lsof -i :8000 - tomt (ingen rad)
```

VPS: ej kontrollerad (inga serverkommandon). Nyckelord: granska.

## HEAD lokalt / origin

```
HEAD lokalt: 86fc35c  docs: uppdatera CLAUDE.md och STATUS.md
origin/main: 86fc35c  docs: uppdatera CLAUDE.md och STATUS.md
VPS: ej kontrollerad
```

## Förslag

1. Lägg till en SELECT-driven test (`tests/test_matt_ruta_apifalt.py`) som verifierar att `_bygg_eldstad_post` returnerar `rokgas_temp_c_kalla` för alla varumärken utan browser — snabbare feedback om nyckeln tappas i framtida refactor.
2. `scripts/e2e_prod.py --bas http://localhost:8000` kräver att servern är startad med `KUNDFLODE=1` för att fasadsteget ska aktiveras; en kort rad i `--help` eller en förcheck i början av scriptet (`GET /api/mejl/status` → verifiera `kundflode:true`) skulle spara en förspilld körning.
3. Lägg till en kort rad i `docs/ref/frontend.md` om `matt-ruta`-klasserna så att nästa UI-ändring återanvänder samma mönster istället för att hitta på nya.
