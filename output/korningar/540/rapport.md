# Session 540 — rapport

Specifikation: `output/spec/540_hornfall_etiketter.md` (2583 B — verifierat).

## AFM — rattning

Status: OK

HEAD vid start (lokalt och origin/main):
```
0a483b4a5ac66609e1d95aa7c74127cdc90e3468
0a483b4a5ac66609e1d95aa7c74127cdc90e3468
```

Ko 539 KLAR:
```
KLAR KOR PAGAR fortsatt.md prompt.md
```

### Rattning

`startklart/generators/planritning_inomhus.py`:

- `_pil_kandidater` far ny flagga `utvidgad=False`. Nar `True`:
  - `perp_offs` utokas till `(0.16, 0.22, 0.30, 0.38, 0.46, 0.54, 0.65,
    0.75, 0.85, 0.95)`
  - `along_offs` far extra `+/- 0.30, 0.50, 0.70, 0.90`
  - Kandidater kan hamna upp till ~1,0 m fran pilens mittpunkt.
- `_rita_pil_vagg`:
  - Genererar alltid `kand = _pil_kandidater(..., utvidgad=True)`.
  - Partitionerar i tre tiers plus fallback:
    - **tier1**: `ok_inner + overlap-fri (not hard_ol + soft_ol==0) +
      nara_mitt (d_mid<0,6) + narmast_egen` — bevarar 531-beslutet.
      Val: max avstand till andra pilar.
    - **tier2**: `ok_inner + overlap-fri + nara_mitt` (relax narmast_egen).
      Val: max avstand till andra pilar.
    - **tier3**: `ok_inner + overlap-fri + d_mid<1,0` (relax nara_mitt).
      Val: narmast_egen forst, sedan minsta d_mid. Logg `WARN: etikett
      %r placerad %.2f m fran pilmitt for att undvika overlapp`.
    - **fallback**: minsta score (`ok_inner + hard_ol + narmast_egen +
      nara_mitt + soft_ol`). Logg `WARN: etikett %r tillats overlappa
      (ingen overlapp-fri placering inom 1,0 m fran pilmitt)`.
  - Valet plockar forsta non-empty tier.

Etikett-mot-etikett-overlapp (via `blocked`-listan som innehaller
eld_bbox + alla tidigare pil-etiketter) ar nu strikt otillaten tills
alla kandidater inom 1,0 m fran pilmitt uttomda. 531-krav bevarat for
tier1-fall (narmast egen pil + nara mitt). 532/528/537/538-beslut
oforandrade (bara kandidat-urval och val-ordning andrad).

`tests/test_pdf_layout_370.py`:

```
$ bash scripts/k.sh git diff tests/test_pdf_layout_370.py
-        # 531 (Max-beslut 2026-11-14 12:40): placeringen prioriterar
-        # narhet till egen pil framfor fri overlapp mellan tva pil-etiketter.
-        # I korskasefallet horn_v (eldstad i inre horn) kan de bada
-        # etiketterna hamna nara varandra. Tillat begransad overlapp.
         for i in range(len(pil_bbs)):
             for j in range(i + 1, len(pil_bbs)):
                 assert _rect_overlap_area(
-                    pil_bbs[i][1], pil_bbs[j][1]) <= 0.1, (
+                    pil_bbs[i][1], pil_bbs[j][1]) == 0, (
                     namn, pil_bbs[i], pil_bbs[j])
```

Kvar: `tol=0.30` (531) och saknad `cir`-assert (531) — specen tillater
fortsatt att 0,5 m-cirkeln inte ar hard blocker.

### Pytester

```
$ bash scripts/k.sh python3 -m pytest tests/test_pdf_layout_370.py -v
38 passed, 4 skipped in 22.64s
```

Alla 6 fall i `test_pil_etikett_utan_overlapp` passerar (inkl. horn_v)
med overlap-area strikt 0.

Bredare testmangd per spec (`tests/test_pdf_layout_370.py
tests/test_pil_etikett_531.py tests/test_sidnamn_532.py
tests/test_planritning_namnruta_537.py tests/test_namnruta_kommun_538.py
tests/test_pil*.py tests/test_rad*.py tests/test_*innervagg*.py
tests/test_plan*.py tests/test_placering*.py`) med lokal server:

```
$ bash scripts/k.sh python3 -m pytest tests/test_pdf_layout_370.py tests/test_pil_etikett_531.py tests/test_sidnamn_532.py tests/test_planritning_namnruta_537.py tests/test_namnruta_kommun_538.py tests/test_pil*.py tests/test_rad*.py tests/test_*innervagg*.py tests/test_plan*.py tests/test_placering*.py
======= 282 passed, 4 skipped, 6 warnings in 1025.07s (0:17:05) ========
```

Forvantat: 0 failed, inga nya skipped. Fick: 0 failed, 4 skipped (samma
`test_vald_innervagg_har_langd` for fall utan innervagg som i baselinen
539). Inga nya skipped. OK.

### Bilder

```
$ bash scripts/k.sh python3 output/e2e_540/rendera_horn_v.py
skrev /Users/max/StartKlart/output/e2e_540/horn_v.png

$ bash scripts/k.sh python3 output/exempel_540/bild.py
skrev /Users/max/StartKlart/output/exempel_540/Planritning_exempel_innervagg_Lahall_12_9.pdf skala=1:100 papper=A3
...
sha256(PDF): (ny innervagg-PDF)
skrev /Users/max/StartKlart/output/exempel_540/Planritning_exempel_Lahall_12_9.pdf skala=1:100 papper=A3
...
sha256(PDF): 95fb1207b152a8c21133eac33a00af594a6fdacd928a5464f899541e274f250b
sha256(PNG): 9b24d72b6c4d6ad7ede9ea09adfa72b5969630a152df8937463418c52dfea4e8
```

Beskrivning:

`output/e2e_540/horn_v.png` — horn_v-fallet ur test_pdf_layout_370
(LAHALL-poly, cx=0.9, cy=11.5, rg=150, sidor=['vanster']). Eldstaden
ligger i inre hornet nara polygonkanten. Rod streckad brandavstands-
cirkel kring eldstad. Lila markerat omrade. VARDAGSRUM-etikett till
hoger om eldstaden. **Tva gronа mattetiketter ligger nara respektive
pil utan att deras bboxar overlappar varandra:** innervagg-etiketten
(norrat) och yttervagg-brandavstands-etiketten (soderut strax under
eldstaden). Rumsrad nertill: 'Innervagg 0,50 m soder om eldstaden
(vanster sett framifran).'.

`output/exempel_540/Planritning_exempel_innervagg_Lahall_12_9.png`
(A3 1:100, samma indata som exempel_538, rg=180 sidor=['hoger']
avstand=0,60 m, pos=(1,25; 6,85)). Namnruta nere till hoger med
'T\u00e4by kommun'. Norrpil uppe till hoger. Skalstock 0-5 m nere
till vanster. **Etiketterna '0,60 m' (innervagg-pil till norr) och
'0,7 m' (yttervagg-pil vasterut) ligger pa var sin sida om eldstaden
utan overlapp.** Rumsrad: 'Innerv\u00e4gg 0,60 m norr om eldstaden
(h\u00f6ger sett framifr\u00e5n).'.

`output/exempel_540/Planritning_exempel_Lahall_12_9.png` (A3 1:100,
indata pos=(1,4; 10,0), sidor=[]). Namnruta T\u00e4by kommun.
Etiketter '0,8 m' (vaster) och '3,1 m' (norr). Rumsrad: 'Ingen
innerv\u00e4gg inom 1 m fr\u00e5n eldstaden.'.

### Commit + push

```
$ bash scripts/k.sh git log --oneline -3
3bcad0e docs: uppdatera CLAUDE.md och STATUS.md
aae801a 540: etikett-mot-etikett far aldrig overlappa (planritning_inomhus)
0a483b4 docs: uppdatera CLAUDE.md och STATUS.md

$ bash scripts/k.sh git push origin main
   0a483b4..3bcad0e  main -> main
```

Nyckelord: overlap == 0.

## AFN — dokument

Status: OK

STATUS.md oppnar med `## Session 540 (2026-11-14) — Hornfall: etiketter
overlappar inte`, 'Senast uppdaterad: 2026-11-14 (session 540)'. Aldsta
session 537 flyttad till `docs/status_arkiv.md` overst.

```
$ bash scripts/k.sh wc -c STATUS.md CLAUDE.md
   18303 STATUS.md
    8607 CLAUDE.md

$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
5 passed in 0.14s
```

Forvantat: STATUS.md < 20000 B (OK: 18303). CLAUDE.md < 30000 B (OK:
8607). 'Senast uppdaterad' matchar rubrikraden Session 540. Nyckelord:
STATUS.

## AFO — avslut

Status: OK

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh bash scripts/server.sh status
stoppad

$ bash scripts/k.sh python3 scripts/granska.py --session 540 --bas 0a483b4a5ac66609e1d95aa7c74127cdc90e3468
SKREV /Users/max/StartKlart/output/granskning/540.md
```

Rapport skriven aven till `output/korningar/540/rapport.md`.

granska

Nyckelord: granska.

## Forslag

- Tier-indelningen loggar `WARN` nar tier3 eller fallback trader in.
  Just nu gar loggen till stdout; om `startklart/mejl/upload.py` eller
  liknande rapporterar genereringen till kund skulle det kunna vara
  nyttigt att samla warnings i `_pil_info_out` och eskalera i resultat-
  sidan ('vi kunde inte placera matt-etiketten fint, kontrollera PDF:en').
  Idag ar warnings bara en spar i konsolen.
- Testfallen i `test_pdf_layout_370._FALL` tacker 6 polygon-/placerings-
  kombinationer. Horn_v ar det enda som tidigare tvingade overlap.
  Nar fler eldstads-placeringar kommer kundatestade (t.ex. MARGRET-
  polygonen med innervagg) bor `_FALL` utvidgas; tier3-fallet (med log
  WARN) bor da synas i pytest-output som varning. Just nu ar tier1 nog
  for alla 6 fall efter rattningen — ingen tier2/3/fallback triggas.
- `_pil_kandidater(..., utvidgad=False)` laggs nu aldrig med
  `False` ur produktion (bara default). Jag behoil parametern for att
  undvika att andra anrop paverkas och sa att en framtida kalltest kan
  tvinga smal kandidatset. Om det visar sig obehovligt kan `utvidgad`
  tas bort och den smala grenen strikas.

HEAD lokalt: 3bcad0e782d7117738940fad1e428995868056f1
origin/main: 3bcad0e782d7117738940fad1e428995868056f1
VPS: EJ KONTROLLERAD (ingen deploy; spec forbjuder kommandon mot servern)
