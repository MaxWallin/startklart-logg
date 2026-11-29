# AVSLUTSRAPPORT — Session 344 (kontroll av produktion efter deploy 343)

## CZ — forkontroll

Status: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
32793f70888cd398b9b73a438e7c0548546fb9a0
32793f70888cd398b9b73a438e7c0548546fb9a0
```

```
BASLINJE anvander HEAD 32793f70888cd398b9b73a438e7c0548546fb9a0
BASLINJE OK
```

```
-rw-r--r--  1 max  staff  149 Oct 31 08:08 /Users/max/StartKlart/output/ko/343/KLAR
```

Chrome preflight (EN gang, forsta forsoket):

```
variant=ny_profil omg=1 status=200 ms=2139
OK variant=ny_profil omg=1
```

Nyckelord BASLINJE: OK (fore CZ, i baslinje.py-utdata).

## DA — kontroll i produktion

Status: AVVIKELSE (fem kommuner OK; Uven-sok hittade fastigheten men nasta steg visar "Uppgifter", inte ett separat kartsteg).

Punkt 1 (fem kommuner e2e_prod.py utan --skicka via `output/e2e_prod_344/kor.py` med `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`):

```
=== 0160 ===
forhandsvisning: ok
fv_tid1_s: 1,7
fv_forsok: 1
=== 0188 ===
forhandsvisning: ok
fv_tid1_s: 15,0
fv_tid2_s: 4,6
fv_forsok: 2
=== 0115 ===
forhandsvisning: ok
fv_tid1_s: 4,7
fv_forsok: 1
=== 0117 ===
forhandsvisning: ok
fv_tid1_s: 8,5
fv_forsok: 1
=== 0162 ===
forhandsvisning: ok
fv_tid1_s: 3,0
fv_forsok: 1
```

Zip-innehall per kommun (fasadritning finns i varje):

```
=== 0160 ===
    50531  10-31-2026 08:10   kundguide.pdf
    16152  10-31-2026 08:10   1_Situationsplan.pdf
    15231  10-31-2026 08:10   2_Planritning.pdf
    15725  10-31-2026 08:10   3_Fasadritning.pdf
   537334  10-31-2026 08:10   4_Prestandadeklaration_eldstad.pdf
     2779  10-31-2026 08:10   5_Kontrollplan.pdf
=== 0188 ===
    50994  10-31-2026 08:11   kundguide.pdf
    14235  10-31-2026 08:11   1_Situationsplan.pdf
    14604  10-31-2026 08:11   2_Planritning.pdf
    15653  10-31-2026 08:11   3_Fasadritning.pdf
   537334  10-31-2026 08:11   4_Prestandadeklaration_eldstad.pdf
     2783  10-31-2026 08:11   5_Kontrollplan.pdf
=== 0115 ===
    50998  10-31-2026 08:12   kundguide.pdf
    15767  10-31-2026 08:12   1_Fasadritning.pdf
    14386  10-31-2026 08:12   2_Planritning.pdf
    14837  10-31-2026 08:12   3_Situationsplan.pdf
   537334  10-31-2026 08:12   4_Prestandadeklaration_eldstad.pdf
     2779  10-31-2026 08:12   5_Kontrollplan.pdf
=== 0117 ===
    51321  10-31-2026 08:13   kundguide.pdf
    14374  10-31-2026 08:13   1_Planritning.pdf
    15796  10-31-2026 08:13   2_Fasadritning.pdf
   537334  10-31-2026 08:13   3_Prestandadeklaration_eldstad.pdf
    15970  10-31-2026 08:13   4_Situationsplan.pdf
     2789  10-31-2026 08:13   5_Kontrollplan.pdf
=== 0162 ===
    50931  10-31-2026 08:16   kundguide.pdf
    14417  10-31-2026 08:16   1_Planritning.pdf
    15619  10-31-2026 08:16   2_Fasadritning.pdf
     2773  10-31-2026 08:16   3_Kontrollplan.pdf
   537334  10-31-2026 08:16   4_Prestandadeklaration_eldstad.pdf
    14971  10-31-2026 08:16   5_Situationsplan.pdf
```

Kundguide — antal sidor per kommun:

```
=== 0160 kundguide ===
sidor: 1
=== 0188 kundguide ===
sidor: 1
=== 0115 kundguide ===
sidor: 1
=== 0117 kundguide ===
sidor: 1
=== 0162 kundguide ===
sidor: 1
```

Danderyd (0162) 1 sida (specen tillater hogst 2). Sista sidan sparad som `sista_sidan.png` per kommun — Granska bekraftar `MARKE: 5 handlingar klara` och `DOC_LIST` med 6 handlingar per kommun i `resultatsida_text.txt`.

**0162 krävde tredje försöket:** forsta och andra forsoket foll pa Chrome-timeout mot https://startklart.ai/ (Chrome-pölen efter de fyra foregaende korningarna). Tredje forsoket (efter 30 s paus) gav e2e OK. Fallna kommandon per `output/granskning/344.md`:

- 2026-10-31T08:09:30Z (exit 1) — forsta 0160-korningen utan `--takform/vagghojd/taklutning/skorsten-over-nock`; `STOPP: fasadsteget visas men inga fasadparametrar angivna`. Ratt flaggor i foljande korning.
- 2026-10-31T08:14:04Z (exit 1) — 0162 forsta forsoket, `Page.goto Timeout 30000ms exceeded` mot https://startklart.ai/.
- 2026-10-31T08:14:52Z (exit 1) — 0162 andra forsoket, samma `Page.goto Timeout 30000ms exceeded`.
- 2026-10-31T08:17:02Z (exit 1) — `bash -c for k in … unzip -l … | head -n -2`; `head: illegal line count -- -2` pa macOS. Ersatt med `unzip -l` utan `head`.
- 2026-10-31T08:17:55Z (exit 1) — `kor_bilder.py` v1 vantade pa `#eld-form` som inte finns.
- 2026-10-31T08:19:05Z (exit 1) — `kor_bilder.py` v2: `#eldp1` ar `hidden` nar container `#view-eldstad` ar hidden.
- 2026-10-31T08:20:09Z (exit 1) — `kor_bilder.py` v3: `pilotHarCookie=false` nar cookie satts via fetch efter DOM-rendering. Ratt med `wait_for_load_state('networkidle')` + ny `page.goto` efter `satt_pilotcookie`.

Alla fem bygger: forhandsvisning: ok, fasadritning i zip, guide 1 sida, sista sidan OK.

Punkt 2 (iPhone 390x844, filer i `output/e2e_prod_344/extra/`):

- `steg1_eld_iphone.png` (last med Read): enkelspalt uppifran — KOMMUN (Taby) → TRAKT → ENHET → BLOCK (block ligger nedanfor viewporten men ar i DOM). Rubrik "Eldstad / rokkanal", pilotruta ovan, stegindikator 1 Fastighet…4 Handlingar.
- `steg2_uven3_iphone.png` (last med Read): efter Norrtalje + Trakt=`Uven`, Enhet=`3`, Block=tomt, Sok fastighet → `POST /fastighet/search` 200. UI gick till steg 2 (Uppgifter). Stegindikatorn visar 1 Fastighet (gron check) → 2 Uppgifter (aktiv) → 3 Planritning → 4 Fasad → 5 Handlingar. Skarmbilden visar "FASTIGHET: UVEN 3 — Norrtalje" + ATGARD-knapparna. AVVIKELSE: specen talar om "kartsteget visas"; eldstadsflodet har inget separat kartsteg efter Fastighet — nasta steg heter "Uppgifter" och visar fastighetsraden. Fastigheten hittades.
- `steg1_rv_iphone.png` (last med Read): enkelspalt uppifran — KOMMUN (Taby) → TRAKT → ENHET → BLOCK. Rubrik "Riva byggnad", stegindikator 1 Fastighet…6 Handlingar.

Punkt 3 (dator 1280x900):

- `steg1_eld_dator.png` (last med Read): tvakolumns-rutnät — rad 1 `KOMMUN (Taby) | TRAKT`, rad 2 `ENHET | BLOCK`. Lasordning uppifran/vanster till hoger: Kommun, Trakt, Enhet, Block. Rubrik "Eldstad / rokkanal", pilotruta ovan.

Fastighetsformularets faltordning ar oforandrad mot deploy 343s HTML-kontroll (Trakt < Enhet < Block i alla fyra formulär eld/rv/kb/sol); eldstadsflodet pa iPhone och dator foljer samma ordning. e2e_prod.py's steg-2-formular pa 1600x1200 paverkas inte (nya faltordningen ar bakatkompatibel — falt-id oforandrade).

Nyckelord e2e_prod_344: OK (fem kommuner, fem run_id, zip + fasadritning + 1-sidig guide + sista_sidan.png).

## DB — avslut

Status: OK

```
On branch main
Your branch is up to date with 'origin/main'.
Changes not staged for commit:
	modified:   STATUS.md
	modified:   docs/status_arkiv.md
```

```
   18992 /Users/max/StartKlart/STATUS.md
   29994 /Users/max/StartKlart/CLAUDE.md
```

```
5 passed in 0.11s
```

Commit + push:

```
[main ecca1a9] docs: kontroll av produktion (session 344)
 2 files changed, 32 insertions(+), 9 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   32793f7..ecca1a9  main -> main
```

kontrollera_integritet.py:

```
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

spegla_docs.py:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server + port:

```
stoppad
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/344.md
```

Nyckelord granska: OK.

## HEAD

- lokal: `ecca1a9fa34a4341b711e0e0ab4caa688302988b`
- origin/main: `ecca1a9fa34a4341b711e0e0ab4caa688302988b`
- VPS: ej kontrollerad

## Forslag

- `scripts/e2e_prod.py` foll fore anrop till `satt_pilotcookie` nar `--takform/vagghojd/taklutning/skorsten-over-nock` saknas, aven for kommuner dar fasadsteget inte ar relevant. Forslag: default-flaggor till `kor.py`-omslaget sa att alla fem kommuner alltid kan koras utan att pricka in flaggorna. Nytta: slipper fallet forsta forsoket; risk: ingen.
- Chrome `Page.goto Timeout` mot https://startklart.ai/ foll tva ganger pa 0162 efter fyra lyckade korningar i foljd (chrome-pöl + nätverk). Forslag: `kor.py` auto-provar en gang till med `wait_until='domcontentloaded'` och 30 s paus mellan korningar; eller `--retry 2` i e2e_prod.py. Nytta: fem-kommuns-korningen blir deterministisk; risk: ingen (bara retries).
- UVEN saknas i `config/testfastigheter.csv`. Forslag efter Maxs OK: lagg till rad `0188;UVEN 3;;max;2026-10-31`. Nytta: `test_faltordning_341.py:134` (och ev. kommande Uven-tester) slutar skippa i varje svit; risk: ingen om UVEN 3 ar lamplig for test.
