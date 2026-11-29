# AVSLUTSRAPPORT — Session 419

## NF — baslinje och nulage

Status: OK

```
$ bash scripts/k.sh ls -la /Users/max/StartKlart/output/ko/418/KLAR
-rw-r--r--  1 max  staff  149 Nov  6 10:12 /Users/max/StartKlart/output/ko/418/KLAR

$ bash scripts/k.sh git -C /Users/max/StartKlart switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

$ bash scripts/k.sh git -C /Users/max/StartKlart pull --ff-only
Already up to date.

$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d

$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d

$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/419_kartlagg_befintlig_skorsten_nvi.md
    3619 /Users/max/StartKlart/output/spec/419_kartlagg_befintlig_skorsten_nvi.md
```

BASLINJE klar. Lokal server igang (`SERVER OK`). Genererade fasadritning for Lahall 12,4x8,7 m sadeltak vagghojd 2,50 m nockhojd 5,00 m rokkanal_typ='befintlig' pa tva placeringar:

```
$ bash scripts/k.sh curl -s -o /Users/max/StartKlart/output/e2e_419/forhand_mitt.json -w 'HTTP %{http_code}\n' -X POST 'http://127.0.0.1:8000/api/eldstad/fasad_forhandsvisning' -F 'kommun_kod=0188' -F 'beteckning=LAHALL 1:1' -F 'rokkanal_typ=befintlig' -F 'polygon_json=[[0,0],[12.4,0],[12.4,8.7],[0,8.7]]' -F 'placement_x=6.2' -F 'placement_y=4.35' -F 'takform=sadeltak' -F 'vagghojd_m=2.5' -F 'nockhojd_m=5.0'
HTTP 200

$ bash scripts/k.sh curl ... placement_y=1.0 ...
HTTP 200

mitt nock= 5.0 topp= 5.94 over_nock= 0.94 over_tb= 1.0 nvi_fall= 1 uppfyllt= False a_punkt= 0.35 orsak= nock
takfot nock= 5.0 topp= 4.62 over_nock= -0.38 over_tb= 1.4 nvi_fall= 2 uppfyllt= True a_punkt= 0.0 orsak= None
```

Observation: for 'befintlig' ritas skorstenens topp enligt NVI 3000 (mitt 5,94 m, over_tb=1,0 m) och sneddras i nockzonen (A-punkt 0,35 m) — kravet, inte den verkliga hojden. Bilder under `output/e2e_419/forhand_mitt.png` och `forhand_takfot.png`. Fullstandig kartlaggning (rokkanal_typ-flode genom routes/eldstad.py och fasadritning.py, data/byggr/*.json for 0160/0188/0115/0117/0162) finns i `output/spec/419_kartlaggning_resultat.md`.

Fallet kommando under NF:

```
$ bash scripts/k.sh ls /Users/max/StartKlart/data/byggr/
ls: /Users/max/StartKlart/data/byggr/: No such file or directory
exit=1
```

Orsak: byggr-filerna ligger under `startklart/data/byggr/` (spara i git), inte `data/byggr/`. Utforskade om det fanns en topnivA-mapp.

## NG — tester som laser beteendet

Status: OK

Grep efter 'befintlig' + nvi/over_nock/takbel/genomforing/A-punkt/sneddras/'Skorsten over' + PDF-ord/HTML-rubriktexter. Lista:

```
tests/test_fasad_nvi3000_408.py:99-113 test_route_utan_skorsten_over_nock_ger_nvi_meta — rokkanal_typ='befintlig', nvi_fall=1, over_tb=1.0, uppfyllt=True
tests/test_fasad_nvi3000_408.py:116-129 test_route_mitt_ger_fall_1_hojd_1_2 — rokkanal_typ='befintlig'
tests/test_fasad_nvi3000_408.py:132-145 test_route_takfot_ger_fall_2_hojd_1_2 — rokkanal_typ='befintlig'
tests/test_fasad_nvi3000_408.py:148-161 test_route_med_override_1_0
tests/test_fasad_nvi3000_408.py:164-177 test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false
tests/test_fasad_nvi3000_408.py:82-87 test_pdf_text_innehaller_krav_enligt_nvi_3000 ("Krav enligt NVI 3000")
tests/test_fasad_nvi3000_408.py:90-96 test_pdf_fall_1_har_0_4_m_over_nock ("0,4 m", "over nock")
tests/test_fasad_nvi3000_408.py:180-182 test_html_rad_text_default_ar_beraknas ("Beraknas nar eldstaden ar placerad.")
tests/test_fasad_nvi3000_408.py:185-198 test_js_* (NVI 3000, Under kravet)
tests/test_steg4_rader_414.py:227-238 test_stavning_a_punkt_och_cc_i_js ("Skorstenen sneddras ", "(A-punkt)", "Avstand cc skorsten-nock ")
tests/test_steg4_rader_414.py:241-246 test_html_har_rader_under_nvi
tests/test_steg4_rader_414.py:249-267 test_route_meta_har_apunkt_och_cc_falt (rokkanal_typ='befintlig')
tests/test_rattning_416.py:227 — rokkanal_typ='befintlig'
tests/test_rattning_411.py:32 — skorsten_over_nock_m=1.0
tests/test_fasad_forhandsvisning.py:60/80/94/108 — rokkanal_typ='befintlig'
tests/test_fasad_steg2.py:39,54,82,195,201 — skorsten_over_nock_m-faltvalidering
tests/test_genomforing_410.py:31+ — sneddring, skorsten_over_nock_m=1.0
tests/test_fasad_takbelaggning_326.py:28 test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks
tests/test_frontend_eldstad_behavior.py:381-492 — befintlig + fasad-synlighet per kommun
tests/test_kommunkrav.py:9,14,19,96,180,218,264,325,332 — fasad_rokkanal_typer innehall
tests/test_pilotklart.py:70 — befintlig i MATRIS fasad_rokkanal_typer
tests/test_eldstad_bristlista.py:387-430 + 615-623 — befintlig + fasad-warning/ingen skorsten-DoP
tests/test_resolver.py:32,37,57 — resolve_legal_type rokkanal_typ='befintlig'
tests/test_uppladdning.py:223 — rokkanal_typ='befintlig'
tests/test_kundflode_installator.py:55 — rokkanal_typ='befintlig'
tests/test_etjanst.py:94,300,326 — rokkanal_typ='befintlig'
tests/test_kh_en15250_201.py:17 — rokkanal_typ='befintlig' defaultarg
tests/test_konstruktionshandling_regel.py:14 — rokkanal_typ='befintlig' defaultarg
tests/test_w4_danderyd_notis.py:41 — rokkanal_typ='befintlig'
tests/test_saknade_per_handling.py:81 — rokkanal_typ='befintlig'
tests/test_resolve_vikt.py:12 — rokkanal_typ='befintlig' bas
tests/test_frontend_klick.py:95 — Playwright befintlig
```

Enda testet som kordes (tillAtet):

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

Nyckelord: befintlig.

## NH — forslag och avslut

Status: OK

Tre alternativ for inmatning av verklig hojd pa befintlig skorsten (fullstandig text med falt, var det visas, varningstext, Tillatna-tester och tid finns i `output/spec/419_kartlaggning_resultat.md`):

- A: `befintlig_skorsten_hojd_over_tak_m` 0,3-3,0 m. Text: "Skorstenens hojd over taket vid skorstenen (m)". Rits: `takbelaggning_hojd(...)+hojd`. Gul varning "Skorstenen uppfyller inte NVI 3000..." nar under kravet. Sneddring av for befintlig. Tid 1,5-2 d.
- B: `skorsten_over_nock_m` (befintligt faltnamn), -5,0 till +3,0 m for befintlig. Text: "Skorstenens hojd over nock (m) — negativ om skorstenen sticker upp lagre an nock". Tid 1 d.
- C: Ingen inmatning. Text i fasadsteget + PDF: "Ritningen visar NVI 3000-kravet. Skorstenens verkliga hojd kontrolleras pa plats infor anmalan." Tid 2-3 h.

Sneddringen for befintlig: foreslas stangas av oavsett alternativ (en befintlig skorsten kan inte flyttas).

Kontrollplanen: foreslagen rad "Skorstenens hojd over tak kontrollerad pa plats mot NVI 3000" (kontrollant: sotaren, metod: besiktning). Kundguiden: rad "Sotaren kontrollerar vid besiktning att den befintliga skorstenen uppfyller NVI 3000." Inget byggt.

Rekommendation: alternativ A. Motivering i resultatfilen.

Dokumentkommando + push:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart add STATUS.md docs/status_arkiv.md
$ bash scripts/k.sh git -C /Users/max/StartKlart commit -m "docs: kartlaggning befintlig skorsten mot NVI (session 419)"
[main 94ba94d] docs: kartlaggning befintlig skorsten mot NVI (session 419)
 2 files changed, 19 insertions(+), 11 deletions(-)
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   2fc5423..94ba94d  main -> main
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Fallet kommando under NH:

```
$ bash scripts/k.sh lsof -i :8000
(ingen utdata)
exit=1
```

Orsak: `lsof -i :8000` returnerar exit=1 nar ingen process lyssnar — port 8000 ar fri.

Granskning:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/granska.py --session 419 --bas 2fc5423aba78e154eb5bd0079d0ed7c7f7219f9d
SKREV /Users/max/StartKlart/output/granskning/419.md
```

STATUS.md 19 694 B (< 20 000), CLAUDE.md 29 661 B (< 30 000). `test_docs_storlek` 5 passed.

VPS: ej kontrollerad.

## Forslag

1. Lagg rokkanal_typ='befintlig'-explicit gren i `fasadritning.py` sa att `skorsten_genomforing.genomforing()` och `_berakna_nvi_info()` inte kallas for befintlig — nytta: korrekt ritning, risk: trasiga regressionstester tills de vantas.
2. Lagg varningstext 'Den befintliga skorstenen uppfyller inte NVI 3000' i steg 4 — nytta: tydlig signal till anvandaren, risk: mojlig false negative om verklig hojd ar okand.
3. Fora in pre-selektorbaserat test for 'skorsten_topp_m == takbelaggning_hojd + hojd_over_tak' nar A byggs — nytta: forhindrar att NVI-berakning atergar for befintlig, risk: ingen.

HEAD lokalt: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
origin/main: 94ba94d77d92a3a12a24a1a0bc658c7246551c67
VPS: ej kontrollerad.

granska.
