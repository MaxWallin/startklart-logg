# AVSLUTSRAPPORT Session 161

## BL — baslinje och återskapat fel
Status: OK

Baslinje OK. Server startad med `KUNDFLODE=1`. `scripts/snapshot_161.py` körde steg 1-sökning för Täby/LAHÄLL 12:9, valde `Befintlig skorsten` i steg 2 och tog `output/e2e_161/steg2_fore.png`. Panelstatus från sidan: `eldp2=true`, `step4_syns=False`, `line4_syns=False`, `dot4_text='4'`, `rokkanal_vald='befintlig'`. Bilden öppnad med Read: stegmätaren visar fyra steg — 1 Fastighet (klar/grön), 2 Uppgifter (aktiv/mörkblå), 3 Planritning (grå), 4 Handlingar (grå). Fasadsteget saknas trots att 0160 kräver fasadritning också vid befintlig skorsten.

Stegmätaren byggs i `static/js/wizard.js:35 eldWizStep` (step4-wrap/line/dot4-text sätts ur `eldFasadStegAktivt()`, `static/js/eldstad.js:885`). Rökkanalvalet hanteras i `static/js/eldstad.js:251 eldUpdateRokkanal`, bunden från HTML via `onchange='eldUpdateRokkanal()'` på rökkanal-radioknapparna i `static/index.html:598,602,606`. Före rättningen anropar `eldUpdateRokkanal` inget som bygger om stegmätaren, så step4-wrap/line/dot4-text uppdateras bara när `eldWizStep` körs.

```
$ bash scripts/server.sh start KUNDFLODE=1
SERVER OK

$ python3 scripts/baslinje.py --head 6d0332577a1656ddeb468f3a4854134f09069b2f
BASLINJE OK

$ python3 /Users/max/StartKlart/scripts/snapshot_161.py
{'aktiv': 'eldp1=false,eldp2=true,eldp3=false,eldp4f=false,eldp4=false', 'step4_syns': False, 'line4_syns': False, 'dot4_text': '4', 'rokkanal_vald': 'befintlig'}

$ ls output/e2e_161/
steg2_fore.png

$ grep -n "eldFasadStegAktivt" static/js/eldstad.js
885:function eldFasadStegAktivt() {

$ grep -n "eld-step4-wrap\|eldlinef\|eldd4" static/js/wizard.js
# steg4-wrap uppdateras bara i eldWizStep (rad 50-56 fore rattningen)
```

## BM — stegmätaren följer rökkanalvalet
Status: OK

Ny helper `eldStegmatareSynka()` i `static/js/wizard.js:35-44` lyfter ut step4-wrap/line/dot4-text-logiken ur `eldWizStep` (som nu kallar helpern). `eldUpdateRokkanal` i `static/js/eldstad.js:299` fick en rad längst ned: `if (typeof eldStegmatareSynka === 'function') eldStegmatareSynka();` — stegmätaren byggs därmed om direkt när rökkanalen ändras i steg 2. Efterbilden `output/e2e_161/steg2_efter.png`: panelstatus `step4_syns=True, line4_syns=True, dot4_text='5'`. Bilden öppnad med Read: stegmätaren visar fem steg — 1 Fastighet (klar/grön), 2 Uppgifter (aktiv/mörkblå), 3 Planritning (grå), 4 Fasad (grå), 5 Handlingar (grå).

Nytt Playwright-test `tests/test_stegmatare_rokkanal.py` (2 tester). `test_befintlig_ger_fem_steg_i_steg2` verifierar att 0160 med `befintlig` ger `dot4_text='5'`, `step4_syns=True`, `line4_syns=True`. `test_antalet_steg_folger_eldFasadStegAktivt` använder en syntetisk `fasadritning_niva_per_rokkanal`-karta där `befintlig='ingen'` och övriga `kravs`, växlar rökkanalen i steg 2 och assertar att `step4_syns == eldFasadStegAktivt()` och att `dot4_text` är `'5'` eller `'4'` enligt samma regel — alla kommuner/rökkanaler i produkt-datan ger fasadsteg, så testen matar in en syntetisk utan-fall. Båda PASSED.

Commit `fa79bc0 fix(session161): stegmataren foljer rokkanalvalet` + push.

```
$ python3 /Users/max/StartKlart/scripts/snapshot_161.py  # LAGE=efter
{'aktiv': 'eldp1=false,eldp2=true,eldp3=false,eldp4f=false,eldp4=false', 'step4_syns': True, 'line4_syns': True, 'dot4_text': '5', 'rokkanal_vald': 'befintlig'}

$ ls output/e2e_161/
steg2_efter.png  steg2_fore.png

$ python3 -m pytest tests/test_stegmatare_rokkanal.py -v
tests/test_stegmatare_rokkanal.py::test_befintlig_ger_fem_steg_i_steg2 PASSED [ 50%]
tests/test_stegmatare_rokkanal.py::test_antalet_steg_folger_eldFasadStegAktivt PASSED [100%]
============================== 2 passed in 27.30s ==============================

$ git log --oneline -1
fa79bc0 fix(session161): stegmataren foljer rokkanalvalet
```

## BN — e2e väntar in fasadförhandsvisningen
Status: OK

`scripts/e2e_prod.py:_fyll_fasad_steg4` fick två nya parametrar `steg4_png` och `falt_steg4`. Efter att `#eld-fv-status.done` har satts väntar skriptet in bildladdningen: `wait_for_function(() => { var i = document.getElementById('eld-fv-img'); return !!(i && i.complete && i.naturalWidth > 0); }, timeout=30000)`. Timeout fångas och ger `fv_ok=False`. Efter väntan tas `steg4_png`-skärmbilden; `falt_steg4.txt` innehåller `forhandsvisning: ok` eller `forhandsvisning: saknas`. `_fyll_eldstad` tar inte längre skärmbilden före fillen — den delegerar till `_fyll_fasad_steg4`.

Lokalkörning (`KUNDFLODE=1`) för 0160 och 0162 med `--rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0`: båda `e2e_prod OK`. `falt_steg4.txt` innehåller `forhandsvisning: ok` för båda.

`output/e2e_161/0160/steg4.png` öppnad med Read: stegmätaren visar 5 steg med Fasad aktivt (mörkblå dot), FASADRITNING-kortet med fyra takformkort och Sadeltak markerat, vägghöjdreglage på 2,6 m (0,0 m / 8,0 m), toggle `Jag vet taklutningen` aktiv, taklutning 27° (0° / 60°), `Skorstenens höjd över nock (meter)` numerinput 1,0 (0,3 m / 3,0 m), länk `Jag har en egen fasadritning`. FÖRHANDSVISNING-kortet visar två fasader (`Fasad mot väster (längsida) (A)` med skorsten + nock-mått och längd 12,4 m, `Fasad mot söder (gavel) (B)` med skorsten + mått 8,7 m) samt en situationsplan med skorstensmarkering och norrpil, `Uppdaterad 1,1 s` längst upp till höger, `Förstora`-knapp, grön ruta `Skorstenen står där du placerade eldstaden - Vardagsrum, bottenvåning`. Längst ned knapparna `Tillbaka` och `Handlingar`.

Commit `a37cf73 fix(session161): e2e vantar in fasadforhandsvisningen` + push.

```
$ python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_161/0160 --rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_056f7074

$ python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0162 --ut output/e2e_161/0162 --rokkanal befintlig --takform sadeltak --vagghojd 2,6 --taklutning 27 --skorsten-over-nock 1,0
e2e_prod OK, run_id=eldstad_danderyd_menja_6_0cfdb5ba

$ cat output/e2e_161/0160/falt_steg4.txt output/e2e_161/0162/falt_steg4.txt
forhandsvisning: ok
forhandsvisning: ok

$ git log --oneline -1
a37cf73 fix(session161): e2e vantar in fasadforhandsvisningen
```

## BO — svit och avslut
Status: OK

Standardserver startad (utan `KUNDFLODE`/`MEJL_AKTIV`). Hela sviten: `2181 passed, 1 skipped, 54 warnings in 788.58s (0:13:08)` — tidigare 2179, +2 från `tests/test_stegmatare_rokkanal.py`. STATUS.md (session 161 överst, session 158 → arkiv), docs-commit + push. Pilotklart 5/5 PASS. Inga personnummer. Integritet OK. Docs speglade (29 filer). Server stoppad, port 8000 fri. Granska 161 skriven.

```
$ bash scripts/server.sh start
SERVER OK

$ python3 -m pytest tests/ -q
2181 passed, 1 skipped, 54 warnings in 788.58s (0:13:08)

$ wc -c CLAUDE.md STATUS.md
   29992 CLAUDE.md
   17813 STATUS.md

$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.07s

$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 34fadd5] docs: uppdatera CLAUDE.md och STATUS.md

$ git push
   a37cf73..34fadd5  main -> main

$ python3 scripts/pilotklart.py
Totalt: 5/5 PASS

$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ python3 scripts/kontrollera_integritet.py
RESULTAT: OK

$ python3 scripts/spegla_docs.py
Speglat 29 filer till /Users/max/StartKlart/output/docs

$ bash scripts/server.sh stop && bash scripts/server.sh status
stoppad

$ lsof -i :8000
exit=1 (port fri)

$ python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0

$ python3 scripts/granska.py --session 161 --bas 6d03325
SKREV /Users/max/StartKlart/output/granskning/161.md
```

Fallna kommandon ur `output/granskning/161.md`:

```
2026-10-16T07:25:50Z
2026-10-16T07:27:53Z
2026-10-16T07:31:50Z
2026-10-16T07:33:50Z
2026-10-16T07:58:19Z
```

- `python3 scripts/baslinje.py` — exit=2, saknade `--head`. Rättade direkt och körde med SHA.
- `python3 scripts/snapshot_161.py` — exit=1, första försöket använde `page.wait_for_response` som inte finns i min Playwright-version. Bytt till `page.expect_response`-context.
- `python3 -m pytest tests/test_fasad_steg2.py tests/test_frontend_eldstad_behavior.py` — exit=1, 9 fallna. Orsak: körde av misstag mot server i `KUNDFLODE=1`-läge; omkörning mot standardserver gav alla PASS, hela sviten `2181 passed`.
- `grep -n KUNDFLODE...` — exit=1, inget match i aktuell fil (ingen explicit referens, används som default kundflode:true via konfig). Diagnoskommando, inget bygg-fel.
- `lsof -i :8000` — exit=1, inga träffar = port fri (det är det förväntade utfallet när servern är stoppad).

## HEAD
- HEAD lokalt: 34fadd5c75fb4fc357849823fe8e61abee97042a
- origin/main: 34fadd5c75fb4fc357849823fe8e61abee97042a
- VPS: f4c9d18686edc3990544d9aa25325f4697f3b9f4 (oförändrad — ingen deploy enligt spec)

## Förslag
1. **Dropp `fasad_rokkanal_typer`-fältet ur `/api/actions/kommunkrav/<kod>` på sikt**: fältet är idag fallback (klienten föredrar `fasadritning_niva_per_rokkanal`). Den auktoritativa källan är `startklart/data/byggr/<kod>.json` + `startklart/rules/fasad.py`. Att ta bort fallbacken (och tillhörande `fasad_rokkanal_typer` i `startklart/rules/kommunkrav.py`) tar bort motsägelsen i API-svaret som påpekades i session 159 (BF). Risk: låg; klienten läser redan den auktoritativa kartan först. Kräver bevis-sökning för andra läsare av `fasad_rokkanal_typer`.
2. **Återanvänd `eldStegmatareSynka()` när `_KUNDFLODE` eller `ELD_KOMMUNKRAV` byter värde**: idag anropas den bara vid rökkanal-byte och panel-byte. Om kommunkrav kommer in sent från API:et (`eldFetchKommunkrav`) kallas redan `eldUpdateRokkanal` som nu bygger om stegmätaren — men om `_KUNDFLODE` sätts sent kan stegmätaren hänga kvar på 4 steg tills nästa interaktion. Nytta: eliminerar en tänkbar visningsmiss. Risk: låg.
3. **Separata selectors för `steg4.png` före och efter förhandsvisningen**: idag ersätts `steg4.png` av `_fyll_fasad_steg4`. Att skriva både `steg4_fore.png` (direkt efter inträde i panelen) och `steg4_efter.png` (efter bildladdning) gör det lättare att fånga en regression där förhandsvisningen tar extra lång tid. Nytta: felsökning; risk: fler artefakter per körning.
