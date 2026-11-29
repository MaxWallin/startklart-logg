# Session 536 — rapport

## AEZ — förkontroll — STOPP (23 failed i sviten, 23 failed vid omkörning per STOPP-regel 4)

Baslinje, main, origin/main:
```
BASLINJE anvander HEAD f381d46fbebdb1caaaa55f042675763533893877
BASLINJE OK
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
f381d46fbebdb1caaaa55f042675763533893877   (HEAD)
f381d46fbebdb1caaaa55f042675763533893877   (origin/main)
```

Kö-status för 526, 528, 528b, 529b, 529d, 531, 532, 533, 534, 537, 538:
```
KLAR KOR PAGAR fortsatt.md prompt.md <-526
KLAR KOR PAGAR fortsatt.md prompt.md <-528
AVBRUTEN KOR PAGAR fortsatt.md prompt.md <-528b
AVBRUTEN DEPLOY_GODKAND.anvand KOR PAGAR fortsatt.md prompt.md <-529b
DEPLOY_GODKAND.anvand KLAR KOR PAGAR fortsatt.md prompt.md <-529d
KLAR KOR PAGAR fortsatt.md prompt.md <-531
KLAR KOR PAGAR fortsatt.md prompt.md <-532
KLAR KOR PAGAR fortsatt.md prompt.md <-533
KLAR KOR PAGAR fortsatt.md prompt.md <-534
KLAR KOR PAGAR fortsatt.md prompt.md <-537
KLAR KOR PAGAR fortsatt.md prompt.md <-538
```
Förväntat: KLAR eller AVBRUTEN för alla — OK (526/528/529d/531-534/537/538 KLAR; 528b/529b AVBRUTEN).

Beslutsloggen — en 'granskad'-rad per session (rad som börjar med tid och 'Claude'):
```
- 2026-11-14 07:25 — Claude: 526 granskad, godkänd med AVVIKELSE...
- 2026-11-14 09:05 — Claude: 528 granskad, UNDERKÄND för deploy...
- 2026-11-14 10:40 — Claude: 528b granskad, kod godkänd...
- 2026-11-14 09:50 — Claude: 529b granskad, kod godkänd med AVVIKELSER...
- 2026-11-14 11:55 — Claude: 529d granskad, godkänd...
- 2026-11-14 12:40 — Claude: 531 granskad, godkänd med AVVIKELSE...
- 2026-11-14 13:30 — Claude: 532 granskad, kod godkänd med AVVIKELSE...
- 2026-11-14 14:05 — Claude: 533 granskad, godkänd...
- 2026-11-14 14:30 — Claude: 534 granskad, godkänd...
- 2026-11-14 15:25 — Claude: 537 granskad, UNDERKÄND som bilaga...
- 2026-11-14 16:05 — Claude: 538 granskad, godkänd...
```
OK — 11 'granskad'-rader (en per session).

git log --oneline 424ee8f..HEAD:
```
f381d46 docs: uppdatera CLAUDE.md och STATUS.md
a2bd716 538: namnruta visar em-dash nar kommun saknas (ingen Stockholm-default)
e3518de docs: uppdatera CLAUDE.md och STATUS.md
d8c6514 537: planritning far namnruta, norrpil och skalstock (A-01, blad 1/1)
23577ea docs: uppdatera CLAUDE.md och STATUS.md
b4f9d82 534: anpassa tre tester till Max B-sidnamn (sett framifran)
75d2dc8 533: exempeltrakt t.ex. BRYGGAN i stallet for STOCKHOLM
7e5f0b2 532: innervagg sidnamn sett framifran + vaderstreck i planritning
5af7b58 docs: uppdatera CLAUDE.md och STATUS.md
259c9d3 531: etiketter vid egen pil (planritning_inomhus)
e78c6f4 529d: yttermatt_529 tar --session och godtar .anvand-flaggan
661d711 docs: uppdatera CLAUDE.md och STATUS.md
80d8c7a 528b: innervagg-avstand med -/+ (5 cm) i steg 3
ae20323 docs: uppdatera CLAUDE.md och STATUS.md
c35c31c 529: skorstensbredd ur yttermatt, justerbar i fasadsteget, Justera-rubriker
18c094a docs: uppdatera CLAUDE.md och STATUS.md
7407f34 528: exakt avstand till innervagg i planritningen
72d2618 docs: uppdatera CLAUDE.md och STATUS.md
0e66158 526: mattsatt skorstenens bredd i fasadritningen (badda vyerna)
```
OK — varje commit tillhör 526/528/528b/529b/529d/531/532/533/534/537/538 eller är 'docs:'.

git diff --stat 424ee8f..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:
```
(tomt)
```
OK — inga ändringar i spärrade paths.

Svit (bash scripts/svit.sh 536) slutrader:
```
FAS A RESULTAT: passed=3811 failed=23 errors=0 skipped=9
FAS B1 RESULTAT: passed=32 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=34 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3845 failed=23 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=23 errors=0
```
Förväntat: passed ≥ 3803 (3845 OK), skipped ≤ 10 (9 OK), errors=0 (OK), failed=0 (**23 — AVVIKELSE**).

-rs-raderna (fas A):
```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

Fallna testfiler (unika, 8 st):
```
tests/test_genomforing_410.py
tests/test_ingen_fraga_vid_yttervagg_332.py
tests/test_innervagg_etikett_361.py
tests/test_innervagg_klipp_480.py
tests/test_innervagg_server_356.py
tests/test_pdf_layout_370.py
tests/test_pil_innervagg_369.py
tests/test_rad_som_pil_367.py
```
Ingen av dessa är i spec-undantaget (362/355/463).

Omkörning av alla 8 fallna filer en gång med lokal server (samma läge som sviten):
```
=========================== short test summary info ============================
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
23 failed, 106 passed, 4 skipped, 21 warnings in 122.67s (0:02:02)
```
Förväntat: 0 failed vid omkörning. Fick 23 failed igen → **STOPP** per STOPP-regel (4): "faller nagon igen: STOPP — inget mot servern, bara AFD".

Nyckelord passed: finns (3811/3845 passed-rader ovan, 106 passed vid omkörning).

**STOPP i AEZ. Inga kommandon mot servern kördes.**

## AFA — deploy — EJ KÖRD (STOPP i AEZ)

AFA kommandona mot server kördes inte (STOPP-regel 4 i AEZ: "inget mot servern, bara AFD").

## AFB — kontroll efter deploy — EJ KÖRD (STOPP i AEZ)

Ingen requests-e2e kördes mot produktionen eftersom AFA inte kördes.

## AFC — dokumenten — EJ KÖRD (STOPP i AEZ)

STATUS.md/CLAUDE.md uppdateras inte med 'deployade' eftersom deploy inte skedde. Ingen ny docs-commit.

## AFD — avslut

pilotklart.py:
```
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14

Totalt: 5/5 PASS
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

kontrollera_integritet.py:
```
OK : Ingen rad har rokror_diameter_mm harroer fran ytterdiameter
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py)
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
VARNING: 7 rader har registret ett varde utan giltigt format
RESULTAT: 3 FEL
```
AVVIKELSE: samma FEL/VARNING som i tidigare sessioner (kandidat-rader PERMETER SMOOTH AIR; parser-tappat format NVI 3000); inte nya rester.

spegla_docs.py:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

output/docs/git_log.txt:
```
f381d46 docs: uppdatera CLAUDE.md och STATUS.md
a2bd716 538: namnruta visar em-dash nar kommun saknas (ingen Stockholm-default)
e3518de docs: uppdatera CLAUDE.md och STATUS.md
d8c6514 537: planritning far namnruta, norrpil och skalstock (A-01, blad 1/1)
23577ea docs: uppdatera CLAUDE.md och STATUS.md
...
```

server.sh status:
```
stoppad
```

granska.py --session 536 --bas 424ee8f:
```
SKREV /Users/max/StartKlart/output/granskning/536.md
```

Nyckelord granska: finns (granska.py körd, 536.md skriven).

## Förslag

- De 23 fallna testerna i Fas A rör innervägg-labelsystemet (etikett/pil/avstånd) på main. Noteras att 528b/532/534 rört just innerväggsvisning (sidnamn 'sett framifrån', nya avstånd '0,60 m'). Felet "AssertionError: 'höger 61 cm' in 'Yttervägg inom 1 m: vänster 61 cm'" i test_rad_som_pil_367 tyder på att vänster/höger-bytet i 532 inte uppdaterat dessa äldre tester.
- Felet i test_pil_innervagg_369 ("`['< 1 m', '< 1 m']` vs `['< 1 m', '< 1 m', '< 1 m', '< 1 m']`") visar att PDF nu har fler '< 1 m'-etiketter än UI; troligen biverkan av 537 (namnruta/extra text i PDF) eller 531 (etikettval).
- Felet i test_innervagg_server_356 ("'Innervägg inom 1 m' in text") visar att PDF-strängen numera börjar med "Innervägg < 1 m" i stället för "Innervägg inom 1 m" (ändrad text 528/532).
- Felet i test_ingen_fraga_vid_yttervagg_332 ("12.799... < 1e-06") visar att `tre_avstand_m` nu returnerar hela rummets längd i stället för 0 vid ytterväggen — möjlig regression från 528/534 (placering_zoner.py).
- Rekommendation: ny session 539 för att anpassa dessa 8 testfiler till Max B-beteckningarna och Max B-texterna (exakt som 534 gjorde för 3 filer) innan ny deploy-session 536b. Deploy 536 pausas tills alla 8 går gröna i sviten.

## Rev

HEAD lokalt: f381d46fbebdb1caaaa55f042675763533893877
origin/main: f381d46fbebdb1caaaa55f042675763533893877
VPS: EJ KÖRD (STOPP i AEZ, inga ssh-kommandon mot servern)
