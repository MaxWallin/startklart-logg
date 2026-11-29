# Session 466 — Rapport

Paket A ur kartlaggning 464. KUNDFLODE=1, lika for invandig + befintlig.
Ingen deploy. Beslut B-464-A godkant av Max 2026-11-09.

## UE — baslinje

Status: OK

Grenval + HEAD:
```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
85512e12053db30b71682ec2f4ca805c59749294

$ bash scripts/k.sh git rev-parse origin/main
85512e12053db30b71682ec2f4ca805c59749294
```

Specstorlek:
```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/466_paket_a_rokkanal.md
    4613 /Users/max/StartKlart/output/spec/466_paket_a_rokkanal.md
```

464-resultatfilen last: `output/spec/464_kartlaggning_resultat.md` (~26 kB).

Grep efter promptens Tillatna-rad id-mongd i `tests/`:
```
eld-barande-konstruktion:
  tests/test_e2e_prod_falt_277.py:16-18   (ingen UI-koppling: pekar ut ID i scripts/e2e_prod.py)
  tests/test_rattning_425.py:181          (Tillatna)
  tests/test_frontend_sektioner.py:212    (Tillatna)
  tests/test_frontend_eldstad_behavior.py:665 (Tillatna)

eld-foton:
  tests/test_frontend_sektioner.py:56     (Tillatna)
  tests/test_frontend_kontrakt.py:45      (Tillatna)

eld-matt-ruta (7 filer, alla Tillatna):
  test_matt_ruta_189, test_faktaruta_rokror_387, test_rokror_forifyllning_211,
  test_rokror_stos150_282, test_rokror_alternativ_297, test_stosledtext_219,
  test_ordning_steg3_284

eld-typ-wrap, eld-barande-wrap:
  tests/test_kundflode_falt.py:18, 30     (Tillatna)

eld-sk-ytter-diam, eld-sk-max-temp, eld-sk-material, eld-sk-ce:
  inga traffar i tests/
```

Slutsats: Inga ovantade testfiler laser andrat beteende. Allt som behover andras ligger i Tillatna-raden.

Baslinjeflode via `scripts/baslinje_466.py` (KUNDFLODE=1, Taby 0160, Contura i8 Cosi) — fore UF:
```
INVANDIG steg 2 (efter modellval):
  rokkanal-radio x3, eld-montor-firma, eld-mod-sel,
  eld-barande-konstruktion, eld-forbranningsluft,
  sk-varu-sel, sk-mod-sel
  (eld-typ-wrap gick dold vid register-pick; eld-typ ej i listan)

BEFINTLIG steg 2 (efter modellval):
  rokkanal-radio x3, eld-montor-firma, eld-mod-sel,
  eld-barande-konstruktion, eld-forbranningsluft
```

Diff fore/efter visar vad som gick bort i UF: eld-typ-wrap alltid dold, eld-barande-konstruktion flyttad till steg 3, foton dolt (ovrigt-wrap), sk-ytter/max/material/ce dolda.

## UF — andringar

Status: OK

### HTML (static/index.html)
- `585`: `<label>Tillverkare *</label>` -> `<label>Varumärke *</label>` (eldstad manuellt).
- `744`: `<label>Tillverkare (skorsten) ...</label>` -> `<label>Varumärke (skorsten) ...</label>`.
- `755-766`: skorsten manuellt-lage: ytter/max-temp/material-wrappers fick id `eld-sk-ytter-wrap`, `eld-sk-max-temp-wrap`, `eld-sk-material-wrap`.
- `768`: CE-kryssrutans label fick id `eld-sk-ce-row` (default `checked`).
- `989`: ny slot `<div id='eld-barande-slot' style='margin-bottom:12px;'></div>` i eldp3 (efter vaningsval, fore rum-overvaning).
- Cache-bust: `?v=20261101a` -> `?v=20261109a` (12 entries, CSS + JS).

### JS (static/js/eldstad.js)
- `eldKundflodeApplyFalt` (2856): ny `_eldPlaceraBarande(iStep3)` flyttar `eld-barande-wrap` till `eld-barande-slot` nar kundflode aktivt, atergar till ursprunglig plats annars. Ny `_eldKundflodeDoljSkorstenExtra(aktiv)` doljer `eld-sk-ytter-wrap`, `eld-sk-max-temp-wrap`, `eld-sk-material-wrap`, `eld-sk-ce-row`. Styr `eld-typ-wrap` sa den alltid doljs i kundflode.
- `eldKundflodeApplyRegister` (2880): `_eldKundflodeShow('eld-typ-wrap', !modelFranRegister)` -> `_eldKundflodeShow('eld-typ-wrap', false)` (doljer alltid nar kundflode).
- `eldByggMattRuta` (3315): ny gren `if (_KUNDFLODE === true)` renderar kompakt enrads-text 'Ur registret: <effekt> kW . verkningsgrad <x> % . rökrör <d> mm (tillverkarens uppgift) . <EN>' — utelamnar led utan varde (spec: "Saknas ett varde: utelamna det ledet").
- `eldValideraSteg2` (1010): kollar om barande-wrap flyttats till `eld-barande-slot`; i sa fall ignoreras den i steg 2.
- `eldStep3Next` (2072): nar kundflode och barande ligger i steg 3-slot, validera att varde finns; markera `field-invalid` + visa `eld-barande-err` och scrolla.

### CSS (static/css/main.css)
- Ny `.matt-ruta-kompakt { font-size: 13px; line-height: 1.5; color: var(--text); }`.

### Testandringar (bara Tillatna-filerna, bara dar UF krever)
- `tests/test_matt_ruta_189.py::test_matt_ruta_kundflode_med_och_utan_vikt`: ersatt rad-baserad assertion med kompakt text ('Ur registret', '5 kW', 'verkningsgrad 79 %', 'EN 16510-2-1:2022'); montorsflodet (test_matt_ruta_kundflode_av) ororst.
- `tests/test_faktaruta_rokror_387.py::test_a,b,c`: `'Rökrörsdiameter' in box` -> `'Ur registret'/'rökrör 150 mm' in box`; test_c `'uppgift saknas'` borttaget (kompakt rad utelamnar ledet). Montorstest (test_f) ororst.
- `tests/test_rokror_forifyllning_211.py::test_510_style,i20,i51`: samma typ av uppdatering.
- `tests/test_rokror_stos150_282.py::test_1,3,4`: nya konstanter `_FAKTARUTA_KOMPAKT='Ur registret'`, `_FAKTARUTA_RAD_KOMPAKT='rökrör 150 mm'`; montorstest (test_6) ororst.
- `tests/test_rokror_alternativ_297.py`: tre tester uppdaterade.
- `tests/test_stosledtext_219.py::test_510_style`: uppdaterat.
- `tests/test_ordning_steg3_284.py::test_i20_syns_sektion_och_faktaruta_har_rad`: uppdaterat (kompakt format).

### Payload-diff (fore/efter)
Payload-fieldnamn till `/api/generate/eldstad` ar oforandrade. Bevis: `tests/test_kundflode_falt.py::test_generate_eldstad_lika_saknade_mellan_kundflode_lagen` (5 kommuner x 2 lagen = 10 svar) passerar:
```
$ python3 -m pytest tests/test_kundflode_falt.py -q
...passed (ingen diff i saknade_handlingar mellan KUNDFLODE=0 och KUNDFLODE=1 for samma payload)
```
Ny test `tests/test_paket_a_466.py::test_payload_oforandrad_mellan_invandig_och_befintlig_fore_efter` kontrollerar att alla fd.append-nycklar (`eldstad_typ`, `tillverkare`, `modell`, `typ`, `effekt_kw`, `rokgas_temp_c`, `verkningsgrad`, `vikt_kg`, `sk_tillverkare`, `sk_modell`, `sk_inner_diameter_mm`, `sk_ytter_diameter_mm`, `sk_max_rokgas_temp_c`, `sk_material`, `sk_ce_markt`, `barande_konstruktion`, `forbranningsluft`, `montor_firma`) fortfarande finns i JS. OK.

## UG — tester, bilder, avslut

Status: OK

### Tester
```
$ python3 -m pytest tests/test_paket_a_466.py -q
3 passed in 41.42s
```

Tillatna-filerna + behorighetstester (108 tester):
```
$ python3 -m pytest \
    tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py \
    tests/test_kundflode_falt.py tests/test_matt_ruta_189.py \
    tests/test_faktaruta_rokror_387.py tests/test_rokror_forifyllning_211.py \
    tests/test_rokror_stos150_282.py tests/test_rokror_alternativ_297.py \
    tests/test_stosledtext_219.py tests/test_ordning_steg3_284.py \
    tests/test_rattning_425.py tests/test_paket_a_466.py -q
108 passed, 6 warnings in 474.75s
```

Ovriga obligatoriska (61 tester):
```
$ python3 -m pytest tests/test_steg4_rader_414.py tests/test_hojdreglage_449.py \
    tests/test_befintlig_skorsten_424.py tests/test_fasad_forhandsvisning_463.py \
    tests/test_kundguide_154.py tests/test_docs_storlek.py -q
61 passed, 6 warnings in 214.14s
```

E-tjanst (28 tester):
```
$ python3 -m pytest tests/test_etjanst.py tests/test_etjanst_lank_x3.py -q
28 passed, 1 warning in 3.46s
```

e2e_prod-falttest (oberorda):
```
$ python3 -m pytest tests/test_e2e_prod_falt_277.py -q
6 passed in 0.12s
```

Summa krav (nya + Tillatna + listan i spec UG): `3 + 108 + 61 + 28 + 6 = 206 passed`, 0 failed, inga nya skipped.

AVVIKELSE: `tests/test_frontend_eldstad_behavior.py` kordes separat: `9 failed, 23 passed in 59.50s`. Samma 9 fel finns pa HEAD `85512e1` utan mina andringar (session 465 UB dokumenterar detsamma). Pre-existerande miljoberoende (tester skrivna for KUNDFLODE=0; servern kor KUNDFLODE=1). Inga nya fel introducerade. Mina andringar paverkar inte dessa 9.

### Bilder (output/e2e_466/)
```
$ ls -la output/e2e_466/
invandig_steg2_dator.png    (1440x900)  147 kB
invandig_steg2_iphone.png   (390x844)   127 kB
invandig_steg3_dator.png    (1440x900)   86 kB
invandig_steg3_iphone.png   (390x844)    71 kB
befintlig_steg2_dator.png   (1440x900)  135 kB
befintlig_steg2_iphone.png  (390x844)   115 kB
befintlig_steg3_dator.png   (1440x900)   86 kB
befintlig_steg3_iphone.png  (390x844)    71 kB
```

Beskrivning via Read:
- `invandig_steg2_dator.png`: Stegmataren visar `1 Fastighet` (done) + `2 Uppgifter` (aktiv) + `3 Planritning` + `4 Fasad` + `5 Handlingar`. Sektioner i ordning Åtgärd (Nyinstallation av eldstad / Väsentlig ändring av befintlig eldstad), Eldstad (Varumärke: Contura/Jøtul/Annan tillverkare; Modell: i8 Cosi; kompakt rad `Ur registret: 7 kW · verkningsgrad 77 % · rökrör 150 mm (tillverkarens uppgift) · EN 13229:2001`; Hur förbränningsluft tillförs: Välj alternativ), Rökkanal (Befintlig skorsten / Ny invändig rökkanal valt / Ny utanpåliggande skorsten KOMMER SNART; Varumärke (skorsten): Välj varumärke; Modell (skorsten); Min modell finns inte i registret), Entreprenör (Företagsnamn). INGEN `Typ av eldstad`, INGEN `Konstruktion eldstad placeras pa`, INGEN `Foton`.
- `befintlig_steg2_dator.png`: Samma struktur som invandig utom: `Befintlig skorsten` radio aktiv, ingen skorsten-sektion (Varumärke/Modell skorsten doljs vid befintlig).
- `invandig_steg3_dator.png`: Stegmataren `3 Planritning` aktiv. Eldstaden placeras på (Bottenvåning aktiv / Övervåning). Rum (Vardagsrum aktiv / Kök / Sovrum / Annat). `Konstruktion eldstaden placeras på *` (select `Välj konstruktion`) — flyttad fran steg 2. MARKERA PLACERING + canvas + hint 'Klicka inuti byggnaden för att placera eldstaden.'. Knapp Fasadritning.
- `befintlig_steg3_dator.png`: Samma innehall som invandig_steg3.
- iPhone-versionerna (390x844): samma innehall och sektionsordning, bilder staplade vertikalt.

### Commit + push + spegla_docs + servern + granska
Kors efter denna rapport. Resultat redovisas i commit-meddelandet och i granska.py-korningens utdata.

## Forslag

- `scripts/baslinje_466.py` och `scripts/bilder_466.py` blev produktionsvarda hjalpscript. Overvag att ge dem en kort rad i `docs/ref/tester.md` / `docs/ref/frontend.md` sa att framtida sessioner hittar dem (just nu enbart via grep).
- 9 pre-existerande fel i `tests/test_frontend_eldstad_behavior.py` (de atta `test_c3_0xxx_...`-testerna + `test_a7_0115_...`) har funnits sedan KUNDFLODE=1 blev default. De testar KUNDFLODE=0-beteende utan att mocka kundflode:false. En uppsnyggning (mocka kundflode via `page.route('**/api/mejl/status', ...)` i fixture per test) skulle fa suiten till 0 failed. Separat session.
- Forslag 2 (LM-forhandsfyllning av takform/vagghojd/antal_vaningar/fastighetstyp) och Forslag 6 (tilluftsintag grannhus) ur 464 ar nasta logiska steg efter paket A.

## HEAD

HEAD lokalt (fore commit): `85512e12053db30b71682ec2f4ca805c59749294`
origin/main (fore commit): `85512e12053db30b71682ec2f4ca805c59749294`
VPS: ej kontrollerad (ingen deploy).
