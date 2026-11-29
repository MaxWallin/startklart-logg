# Avslutsrapport — Session 439b

Rivningens steg Bedomning foljer lagtexten (50,0 kvm, PBL 9 kap. 45 §, Vet ej, texter ur registret). Tester, ingen deploy.

## QN — baslinje och kartlaggning

Status: OK. Nyckelord: BASLINJE.

Specen laste och storlekskontrollerad:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/439b_rivning_bedomning_ui.md
    5565 /Users/max/StartKlart/output/spec/439b_rivning_bedomning_ui.md
```

HEAD-kontroll:

```
$ bash scripts/k.sh git switch main
Already on 'main'
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
e35a96ff19a5092ee0c5a349db276bc96feb3d6e
$ bash scripts/k.sh git rev-parse origin/main
e35a96ff19a5092ee0c5a349db276bc96feb3d6e
```

Kartlaggning av nuvarande kodbas visar att hela QO-forandringen redan ligger pa main sedan sessionerna 443 (`53a0301`), 445 (`8aaf848`) och 449 (`e35a96f`):

- `static/js/rivning.js`: `renderBedomning()` ar async, laser `rv-plan-val` via `_rvPlanstatus()` (ja/nej/vet), anropar `/api/actions/resolve` med `far_uppforas_utan_bygglov`. Ingen hardkodad lagrumstext i JS. `_rvRakna()` speglar serverns tabell exakt for fallback.
- `static/index.html:164`: etiketten `Byggnadsarea (kvm)` (inte `Area (kvm)`). `rv-area` ar `type='text' inputmode='decimal'` utan default (449).
- `data/regler/rivningsregler.json`: innehaller `utanfor_citat`, `utanfor_paragraf` (`PBL 9 kap. 44 §`) och `utanfor_citat_rader` ordagrant fran kallfilen.
- `startklart/actions/__init__.py:224`: `conditions` = `'Rivning. Lagrum och grans vardena laeses ur data/regler.'` (ingen PBL-strang).
- `startklart/actions/resolver.py`: rivningsgrenen har `okand → inom+far+!kult → inom → utanfor+kult → utanfor+area>50 → utanfor+area<=50`; lagrum lases ur `rivningsregler` och `pbf_6_1_anmalan_rivning`.
- `startklart/routes/actions.py`: `inom_detaljplan: Optional[bool]` + `far_uppforas_utan_bygglov: bool`.

Grep efter nyckeltermerna i tests:

```
$ Grep 'uppfördes utan bygglov' (verktyg)
Found 2 files: docs/status_arkiv.md, STATUS.md  (ingen tests/-fil)

$ Grep '4 veckor|giltigt i 2|Handläggningstid' i tests/
tests/test_rivning_ui_439.py:208: assert '4 veckor' not in kombo
tests/test_rivning_ui_439.py:209: assert 'giltigt i 2' not in kombo
tests/test_rivning_ui_439.py:210: assert 'Handlaeggningstid' not in kombo
```

Dessa tester kraever frånvaro av texterna — ingen test laeser dem som narvaro.

Regelexpertens svar ligger i `output/granskning_regel/439.md` (last, inte omfragat): 45 § 2 galler bara inom detaljplan (modifierar 43 § 1); utanfor detaljplan + kulturhistoriskt vardefull → rivningslov enligt PBL 9 kap. 44 § 2-3.

## QO — kod och register

Status: OK. Nyckelord: bedomning.

Inga kodandringar gjordes — hela QO-mallet finns redan i produktion sedan 443/445/449. Verifierat genom API-anrop:

```
$ bash scripts/k.sh curl -s -X POST http://localhost:8000/api/actions/resolve \
    -H 'Content-Type: application/json' \
    -d '{"action_id":"rivning","inom_detaljplan":false,"area":60,"kulturhistorisk":false,"far_uppforas_utan_bygglov":false}'
{"action_id":"rivning","label":"Rivning","legal_type":"anmalan",
 "reason":"Rivningsanmälan krävs enligt plan- och byggförordningen 6 kap. 1 §
  eftersom byggnadens area är större än 50,0 kvm utanför detaljplan.
  Handlingar: kontrollplan för rivning, materialinventering.",
 "documents":["kontrollplan_rivning","rivningsplan"],
 "optional_documents":["foto"],"inom_detaljplan":false}
```

Lagrum/citat/graensvarden kommer ur `data/regler/rivningsregler.json` och `data/regler/pbf_6_1_anmalan_rivning.json`. UI-sidan (`renderBedomning`) anropar `/api/actions/resolve` och visar dess `reason`; fallback-tabellen i `_rvRakna` ar en spegel, inte en egen regel.

## QP — tester och bilder

Status: STOPP.

```
$ bash scripts/k.sh python3 -m pytest tests/test_rivning_ui_439.py \
    tests/test_rivning_bedomning_227.py tests/test_rivning_lagrum_436.py \
    tests/test_rivning_default_223.py tests/test_lagrum_432.py \
    tests/test_regelgaranti_434.py tests/test_frontend_kontrakt.py \
    tests/test_docs_storlek.py -p no:cacheprovider --tb=short

collected 64 items
tests/test_rivning_ui_439.py .......
tests/test_rivning_bedomning_227.py ..........
tests/test_rivning_lagrum_436.py ............
tests/test_rivning_default_223.py ..F
tests/test_lagrum_432.py ........
tests/test_regelgaranti_434.py ..........
tests/test_frontend_kontrakt.py .........
tests/test_docs_storlek.py .....

FAILED tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
    assert titel == 'Rivningslov krävs'
    AssertionError: assert 'Kontakta kommunen' == 'Rivningslov krävs'
=================== 1 failed, 63 passed in 228.92s (0:03:48) ===================
```

**Orsak:** Session 449 (`e35a96f`) andrade `static/index.html:165` fran `type='number' value='30'` till `type='text' placeholder='Välj byggnad på kartan'` utan default. Testet pa `tests/test_rivning_default_223.py:66-94` gar direkt till wp3 utan att satta `rv-area`, saa resolvern faller tillbaka pa `okand` → bannerns titel blir 'Kontakta kommunen' istallet for 'Rivningslov krävs'.

**Varfor STOPP, inte fix:** Specens regel ("I 223 far bara assert-raden for rutans text (rad ca 66, 'Byggnaden uppfördes utan bygglov') bytas till den nya texten och 'Nej, inget sarskilt galler'-rutans undertext till 'Inget av ovanstående gäller'. ... inga andra assert-rader andras, inga tester tas bort eller skippas.") tillater inte en setup-rad som satter `rv-area.value` eller andring av den asserten pa rad 93. Fallet faller utanfor sessionens scope (areafaltets default-byte tillhor 449).

**Inga bilder genererade** eftersom testet faller.

## QQ — avslut

Status: EJ KORD (orsak: QP stoppade pa pre-existerande testfail fran 449). Ingen commit, ingen push, ingen `spegla_docs.py`, ingen `granska.py`. Servern ar stoppad.

## Forslag

1. Lagg till `page.evaluate("document.getElementById('rv-area').value = '30';")` fore `wizStep(3)` i `tests/test_rivning_default_223.py:82` som eget uppdrag (inte som del av 439b). Det ar strikt en setup-rad, inte en assert-andring, men den ligger utanfor spec 439b.
2. Alternativt: aterstall en default-value pa `rv-area` i HTML eller i `startRivning`, saa UI och testet aterspeglar sessionens 443-utseende. Val av vag bor Max fatta.
3. Innan nasta deploy: ett regressionstest som bevarar "default state visar en bedomning", saa att UI-andringar framtida sessioner inte brytes tyst.

## HEAD

- HEAD lokalt: `e35a96ff19a5092ee0c5a349db276bc96feb3d6e`
- origin/main: `e35a96ff19a5092ee0c5a349db276bc96feb3d6e`
- VPS: ej kontrollerad.
