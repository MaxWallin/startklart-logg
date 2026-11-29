# Kort granskning session 425

## COMMITS
2e27932 425: kontrollplan rad 8 kontrollant blir Skorstensfejartekniker; bbox-test; riktigt flode for fasadsteg-bilder

## FALLNA KOMMANDON
- 2026-11-06T15:34:25Z exit=1 python3 -c $'\nfrom startklart.generators.kontrollplan_eldstad import generate_kontrollplan_eldstad\ngenerate_kontrollpl
- 2026-11-06T15:38:23Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_k
- 2026-11-06T15:38:59Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
- 2026-11-06T15:43:12Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
- 2026-11-06T15:44:42Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
- 2026-11-06T15:45:05Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode
- 2026-11-06T16:00:50Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rattning_425.py (ny)
- Edit tests/test_rattning_425.py (ny)
  - gammal: assert nvi_bbox is not None, 'NVI 3000-raden saknas'
  + ny: assert y_rad is not None, 'raden med "kontrollerad pa plats mot" saknas'
- Edit tests/test_rattning_425.py (ny)
  - gammal: assert aktiv_panel == 'eldp4f', aktiv_panel
  + ny: assert aktiv == ['eldp4f'], aktiv

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OD — baslinje och kontrollplanen
Status: OK
## OE — riktiga bilder av fasadsteget
Status: OK
## OF — tester, bilder och avslut
Status: OK

## FORSLAG
- `Avstånd cc skorsten–nock X,X m` visas i fasadsteget även vid `rokkanal_typ=befintlig`, trots att befintlig inte sneddras (A-punkt=0). Raden är därför missvisande för befintlig. Föreslår: dölj `#eld-cc-rad-wrap` i `_eldFasadVisaBefintligFalt()` när rokkanal=befintlig (speglar hur A-punkt redan döljs).
- `_oppna_steg4_befintlig` i `tests/test_befintlig_skorsten_424.py` tvingar fortfarande `eldp4f.className = 'wiz-panel active'` på panelen i stället för att gå genom Nasta-knapparna. Spec 425 ersätter visserligen de bilderna, men testerna 9a–9e i 424 kan vara skört. Föreslår: byt `_oppna_steg4_befintlig` till samma `_ga_till_steg4_riktigt` som i 425 (låt båda filerna dela hjälpfunktion i en ny `tests/_steg4_helpers.py` efter Maxs godkännande).
- 425:s Playwright-tester är nu beroende av `/fastighet/search` mot riktiga Lantmäteriet (LAHÄLL 12:9). Testerna hoppas över när server/credentials saknas, men LM-avbrott gör dem instabila i CI. Föreslår: en lokal fixture som mockar `/fastighet/search` med LAHÄLL 12:9-polygon (behåller riktiga Nasta-knappsflödet utan nätberoende).
HEAD lokalt: `2e279321d2274bf123d7be3b6b36d768fc14921a`
origin/main: `2e279321d2274bf123d7be3b6b36d768fc14921a`
VPS: ej kontrollerad.
