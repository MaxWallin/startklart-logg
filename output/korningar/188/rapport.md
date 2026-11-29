# AVSLUTSRAPPORT — Session 188

## GA — läget

```
4327ab3d377b922a252c06400a2e058024fbed2c
BASLINJE OK
```

Steg 2 modellval (static/js/eldstad.js:1998-2003):

```
1998:  eldSetReadonly('eld-effekt', mod.effekt_kw);
1999:  eldSetReadonly('eld-rokgas-temp', mod.rokgas_temp_c);
2000:  eldSetReadonly('eld-verkningsgrad', mod.verkningsgrad);
2001:  eldSetReadonly('eld-vikt', mod.vikt_kg);
2002:  eldSetReadonly('eld-rokror-diam', mod.rokror_diameter_mm);
```

Backend-urval (startklart/routes/produkter.py:117-125):

```
117:@router.get('/eldstad/modeller')
118:def get_eldstad_modeller(varumarke: str = Query(...)):
119:    rows = _safe_db_query(
120:        'SELECT id::text, varumarke, tillverkare, modell, en_standard, specs'
121:        " FROM produkt"
122:        " WHERE varumarke = %s AND typ = 'eldstad' AND status = 'verifierad'"
123:        " AND NOT (specs ? 'dold')"
124:        ' ORDER BY modell, en_standard',
```

DoP i generatorer: ingen generator laser specs-falt eller `dop_meta` direkt (grep i startklart/generators/ efter effekt_kw/verkningsgrad/vikt_kg/rokror_diameter/rokgas_temp/en_standard/avstand_bak/avstand_sida/stos_ytterdiameter/anslutning_alternativ/benamning/dop_nummer: 0 traffar). Specs anvands i startklart/routes/eldstad.py:544-572 for att overskrida formularvarden:

```
548:            for falt, key in (('effekt_kw', 'effekt_kw'), ('verkningsgrad', 'verkningsgrad'),
549:                               ('rokgas_temp_c', 'rokgas_temp_c'), ('vikt_kg', 'vikt_kg')):
550:                val = specs.get(key)
```

Nyckelord: BASLINJE. Status: OK.

## GB — täckning per mått

Nytt skript `scripts/eldstad_matt_tackning.py` (bara SELECT, inget skrivs). Antal verifierade eldstader: 269. `jsonb_object_keys`-utdrag (sortering: andel):

```
Totalt verifierade eldstader: 269

ALLA SPECS-NYCKLAR (jsonb_object_keys), sortering: andel
nyckel                                n  andel%  exempel
varumarke                           269   100.0  Jøtul | Jøtul | Jøtul
kalla_falt                          269   100.0  {"typ": "dop", "modell": "dop", "vikt_kg": "katalog", "effek
verkningsgrad                       269   100.0  0.81 | 0.81 | 0.82
rokgas_temp_c                       269   100.0  313 | 313 | 276
dop_nummer                          269   100.0  CPR-F130-20102025 | CPR-F130-20102025 | CPR-F200V2-17072025
en_standarder                       269   100.0  ["EN 16510-2-1:2022"] | ["EN 16510-2-1:2022"]
effekt_kw                           269   100.0  5.5 | 5.5 | 5.0
rokgas_temp_stos_c                  269   100.0  313 | 313 | 276
benamning                           264    98.1  F 136 | F 137 | F 200 V2
vikt_kg                             197    73.2  120.0 | 120.0 | 138.0
flaggor                             178    66.2  [] | []
stos_ytterdiameter_mm               130    48.3  150 | 200 | 150
manuella_andringar                  108    40.1  {"vikt_kg_datum": "2026-10-01", ...}
modell_kalla                        100    37.2  multimodell_dop
modell_dop_original                 100    37.2  F 134, F 136, F 135, F 137
modell_pdf                           87    32.3  690 | 11 | 21
rokgas_temp_nominell_c               77    28.6  267 | 278 | 273
vikt_kg_kalla                        68    25.3  {"typ": "produktsida", ...}
en_standarder_stod                   12     4.5  ["EN 16510-1:2022"]
anslutning_alternativ                 6     2.2  [{"ytterdiameter_mm": 125}]
serie                                 5     1.9  MyCube
soknamn                               2     0.7  ["Fornax M", "Fornax L"]
```

Rimlighet och källa (0 utanför rimligt intervall för alla mått med data):

```
RIMLIGHET FOR KUND-/MONTORS-NYCKLAR (numeriska)
nyckel                       enhet          n      min   median      max    utanfor
effekt_kw                    kW           269        4        5       10     0 (2-20)
verkningsgrad                (decimal)    269     0.75     0.81     0.86     0 (0.6-0.95)
vikt_kg                      kg           197       65      130      470     0 (30-3000)
rokror_diameter_mm           mm             0
rokgas_temp_c                °C           269      200      314      389     0 (150-450)
avstand_bak_brannbart_cm     cm             0
avstand_sida_brannbart_cm    cm             0
stos_ytterdiameter_mm        mm           130      125      150      200     0 (100-220)

KALLA PER NYCKEL (specs.kalla_falt)
effekt_kw                    dop=269
verkningsgrad                dop=269
vikt_kg                      katalog=68, aterforsaljare=5
rokror_diameter_mm           dop=77
rokgas_temp_c                stos=269
stos_ytterdiameter_mm        (ingen kalla_falt)
anslutning_alternativ        (ingen kalla_falt)
benamning                    (ingen kalla_falt)
dop_nummer                   (ingen kalla_falt)
en_standarder                (ingen kalla_falt)

en_standard (kolumn, inte specs): 269 (100.0%)
Produkter med DoP-dokument i tabellen dokument: 269 (100.0%)
```

Nyckelord: jsonb_object_keys. Status: OK.

## GC — förslag och avslut

`docs/ref/eldstad_matt_tackning.md` skrivet med tabellen ur GB och ett förslag på 4-6 mått med minst 90 % täckning och källan prestandadeklarationen.

```
1. Nominell effekt {effekt_kw} kW — enligt prestandadeklarationen.
2. Verkningsgrad {verkningsgrad * 100 avrundat} % — enligt prestandadeklarationen.
3. Rökgastemperatur {rokgas_temp_c} °C — enligt prestandadeklarationen.
4. Standard {en_standard} (t.ex. EN 16510-2-1:2022) — enligt prestandadeklarationen.
5. Prestandadeklaration {dop_nummer} — ur dokumentet.
```

Vikt (73.2 %) lämnas utanför tröskeln. Saknat värde: raden visar `uppgift saknas` eller döljs.

Commit och push:

```
docs(session188): tackning for eldstadens matt   -> 42d305f
docs: uppdatera CLAUDE.md och STATUS.md          -> de5e200
```

Fallna kommandon (ur granskningen, utforskande greps som inte matchade):

```
- 2026-10-18T16:39:39Z  exit=2  python3 scripts/baslinje.py (saknade --head, prov utan arg)
- 2026-10-18T16:40:17Z  exit=1  grep kundguide_layout.py (0 traffar)
- 2026-10-18T16:40:21Z  exit=1  grep startklart/generators/ (0 traffar)
- 2026-10-18T16:40:28Z  exit=1  grep specs.get i generators (0 traffar)
- 2026-10-18T16:40:36Z  exit=1  grep startklart/mejl/ (0 traffar)
```

granska. Nyckelord: granska. Status: OK.

## Förslag

1. Lägg in de 4-5 måtten i steg 2 under modellvalet när vi är redo att röra UI — kort rad per mått med `enligt prestandadeklarationen` som liten gråtext under måttblocket, inte per rad.
2. Backfilla `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm` ur DoP eller installationsanvisningen — fält som finns i koden men saknar data i registret.
3. Rensa koden i `startklart/routes/produkter.py:46-75` från spec-nycklar som aldrig får värden (`avstand_*`, `rokror_diameter_mm` kommer via `stos_ytterdiameter_mm`-vägen), så backend-posten speglar det registret faktiskt levererar.

## HEAD lokalt och origin/main

```
de5e20038f53d83e389af3af0b003b9bee0ce389
de5e20038f53d83e389af3af0b003b9bee0ce389
```

Port 8000: fri (`lsof -i :8000` exit=1).
VPS: ej kontrollerad.
