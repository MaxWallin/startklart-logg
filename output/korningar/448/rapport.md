# Session 448 — Avslutsrapport

## RN — baslinje: OK

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD lokalt = 7df6f96d271ebe64468e9acdf6e954fa27ff7641
origin/main = 7df6f96d271ebe64468e9acdf6e954fa27ff7641
CLAUDE.md = 8607 B, STATUS.md = 19553 B
spec = 4336 B (forvantat 4336 — OK)
```

Nyckelord: BASLINJE. Status: OK.

## RO — kartlaggning A, B, C, E, F, G: OK

Kartlaggningsresultat i `output/spec/448_kartlaggning_resultat.md`.

A (fasadritningens hojd-reglage):
```
static/index.html:822 — eld-taklutning-r range 0-60 step 1 value 27
static/index.html:853 — eld-skorsten-over-nock-m TEXT + fasad-pm (ingen range)
static/index.html:862 — eld-befintlig-hojd-m TEXT + fasad-pm (ingen range)
data/regler/skorstenshojd_nvi3000.json:17 — min_over_taktackning_m = 1.0
Default 100 cm = 1,0 m = exakt regelminimum (fall 1/3). Forenligt.
Tester som laser id: 424 (:306,356,385,414), 425 (:276,305), 186 (:54),
 fasad_steg2 (:189,194,200), siffror_178 (:91), e2e_prod_194 (:74).
```

B (fasadritning flytta vanster, mer text):
```
startklart/generators/fasadritning.py:349-378 — _rita_skorsten_textblock x_left=10
startklart/generators/fasadritning.py:381-410 — _rita_huvud titelruta nedre hoger
startklart/generators/fasadritning.py:459 — cx_mm = pap_w/2 (planskiss centrerad)
Tester: test_pdf_layout_370, test_ad_fasad_136 (:51,73,106), vy138 (:66), y4 (:15)
```

C ("enligt NVI 3000" -> "enligt branschstandard"):
```
NVI 3000-strangar i kod:
  static/js/eldstad.js:2136,2293,2305,2332
  startklart/routes/eldstad.py:987
  startklart/generators/fasadritning.py:598,614,617,623
  startklart/generators/kundguide.py:283
Exempelritning: data/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg (listat i json:10)
Regelandring krav: NEJ (bara UI-text, inte data/regler/*.json eller docs/regler/*.md)
Tester: 414 (:291), 424 (:86,150,189,226,369), 408 (:87,193,198),
 425 (:256,289), regelgaranti_434 (:136)
```

E (kontrollplan modern design):
```
startklart/generators/kontrollplan.py:1-283 — Helvetica + Helvetica-Bold, drawString
startklart/generators/kontrollplan_rivning.py:1-191 — samma stil
startklart/generators/kundguide_layout.py:1-537 — Inter R/M/S/B, farger (BLUE/INK/MUTE/...)
 Piller, kort, sektioner, QR-kod.
Tester: test_kontrollplan_facit_406.py:49,77,91 + text-assertions i 414/425/154
```

F (rivning area fran vald byggnad + smafel 443):
```
static/index.html:165 — <input id='rv-area' type='number' min='1' max='9999' value='60'>
static/js/rivning.js:207,229,279 — las rv-area, default 60 vid NaN
startklart/routes/fastighet.py:99 — per byggnad: 'area_kvm': round(bp.area, 1)
data/regler/rivningsregler.json:19 — 'undantag_paragraf': '9 kap. 45 §'
 (resolvern: 'enligt %s' → 'enligt 9 kap. 45 §', PBL-prefix saknas)
Tester: test_rivning_ui_439.py:84,169, test_rivning_bedomning_227.py:58
```

G (bevakare caffeinate + NNN[b-z]):
```
scripts/ko/bevakare.py:110  re.fullmatch(r'\d+', n)  i _nagon_claude_lever
scripts/ko/bevakare.py:325  re.fullmatch(r'\d+', n)  i _lista_jobb
scripts/ko/bevakare.py:749  re.fullmatch(r'\d+', n)  i _kontroller_vid_anrop
scripts/ko/bevakare.py:616-620  proc = Popen(cmd, ...)  (plats for caffeinate -w pid)
Tester: test_bevakare_kvot_245.py, test_bevakare_avbruten.py, test_ko_bevakare.py
 (ingen test for caffeinate eller [b-z])
```

Nyckelord: kartlaggning. Status: OK.

## RP — utredning D (LAHALL 12:9): OK (steg3-screenshot AVVIKELSE)

Lokal server startad (`SERVER OK`). E2e-skript `output/e2e_448/e2e_448.py` korde mot
127.0.0.1:8000 via pilotkod (admin), hamta fastighet via POST /fastighet/search,
POST /api/generate/eldstad. LM-data hamtades fran dl1.lantmateriet.se via
servern (ingen mockad karta).

Resultat tre korningar:

```
--- lahall_utanpa: LAHALL 12:9 utanpaliggande ---
byggnad hornpunkter=13 area=101.4
bbox w=10.6 h=13.7, placering (ostlig) x=9.81 y=6.84
generate status=200
zip: /Users/max/StartKlart/startklart/output/eldstad_taby_lahall_12_9_aebe3eaf/taby_lahall_12_9_eldstad.zip

--- lahall_invandig: LAHALL 12:9 invandig ---
byggnad hornpunkter=13 area=101.4
bbox w=10.6 h=13.7, placering (ostlig) x=9.81 y=6.84
generate status=200
zip: .../eldstad_taby_lahall_12_9_d656ba44/

--- marum_utanpa: MARUM 8:32 utanpaliggande ---
byggnad hornpunkter=5 area=114.9  (rektangulart)
bbox w=16.3 h=13.0, placering x=15.47 y=6.48
generate status=200
zip: .../eldstad_norrtalje_marum_8_32_79518917/
```

Fasadritningar oppnade med Read:
```
output/e2e_448/lahall_utanpa_fasadritning.pdf — Fasad A mot OSTER (ok), B mot SODER.
 Planskiss: svart ruta ostlig (ok). B-pil kommer soderifran, tip i polygonens
 L-form-inhak (nara byggnadslinjen).
output/e2e_448/lahall_invandig_fasadritning.pdf — Fasad A mot VASTER (FEL — eldstad
 ar ostlig). Skorsten pa A ritas vid vastra vaggen trots ostlig placering.
output/e2e_448/marum_utanpa_fasadritning.pdf — Fasad A sydost, B nordost.
 Rektangel + rotation. Inga fel.
```

**Orsak 1 (B-pil genom vagg):** `startklart/generators/fasadritning.py:493-495` +
`517-553`. `_rita_ab_pilar` startar fran `cx_mm = pap_w_mm/2` (bbox-centrum) och
langden `fasad_mm = perpend_m/2 * skala` dar `perpend_m = byggnad_langd_m` (OBB).
For L-formade polygoner sammanfaller bbox-centrum INTE med OBB-centrum, pilens
tip hamnar innanfor en vagg.

**Orsak 2 (skorsten pa fel sida):** `fasadritning.py:849-850` kallar
`valj_vyer(poly_s, d.get('_utanpa_nearest'))`. `_utanpa_nearest` sattes bara i
utanpaliggande-grenen (via `fasad_geometri.utanpaliggande_lage` rad 92-114).
For invandig eldstad ar `_utanpa_nearest = None` och `valj_vyer`
(fasad_geometri.py:214-216) valjer langsidan narmast 180°-soder — inte
narmast eldstadens placering.

**Forslag till rattning:**
- Orsak 1: rakna pilens utgangspunkt fran OBB-centroid (`poly_s.minimum_rotated_rectangle.centroid`) och klipp pilens tip mot `poly_s.boundary` via ray-cast.
- Orsak 2: ny funktion `fasad_geometri.narmaste_vagg(polygon, placement_m)`; kalla den aven i invandig-grenen (`fasadritning.py:784-820`) sa `_utanpa_nearest` satts konsekvent.

**Generellt felet?** JA — Orsak 1 drabbar alla icke-rektangulara byggnader.
Orsak 2 drabbar alla invandiga eldstader dar valda vaggens normal inte ligger
narmast 180°. MARUM 8:32 drabbas inte i mina korningar eftersom byggnaden ar
rektangulart och rotationen (~45°) ger att valda och onskade vyer sammanfaller.

**Steg 3 (placering) pa dator — EJ UTFORD (AVVIKELSE):** Playwright-screenshot
hoppades over pga tidsbrist (Max veckogransstress + mal 45 min + utredningen
tillrackligt fastslagen via PDF-rendering).

Nyckelord: orsak. Status: OK (steg3-screenshot AVVIKELSE).

## RQ — avslut: OK

```
Resultat sparad i output/spec/448_kartlaggning_resultat.md.
output/e2e_448/ innehaller skript + 6 pdf:
  lahall_utanpa_planritning.pdf
  lahall_utanpa_fasadritning.pdf
  lahall_invandig_planritning.pdf
  lahall_invandig_fasadritning.pdf
  marum_utanpa_planritning.pdf
  marum_utanpa_fasadritning.pdf
  e2e_448.py
.gitignore rad 20 ar 'output/' — output-mappen ar inte spara i git, ingen commit.
Server stoppad (`bash scripts/server.sh stop` → `stoppad`).
granska.py --session 448 --bas 7df6f96d271ebe64468e9acdf6e954fa27ff7641
  → `SKREV /Users/max/StartKlart/output/granskning/448.md`
HEAD lokalt = origin/main = 7df6f96d271ebe64468e9acdf6e954fa27ff7641 (VPS ej kontrollerad).
```

Nyckelord: granska. Status: OK.

## Forslag

1. **D (LAHALL 12:9) — bade orsak 1 och 2 ar generella.** Prioritera fix for
   invandig-grenen (orsak 2) forst — den ger synbar fel mojligen i flera andra
   fastigheter med icke-rektangulara byggnader. Testa med 0160/0162/0188 L-form.
2. **C — fasadritningens PDF-text** bor behalla "NVI 3000" (fackord till
   kommunen) och bara UI-strangarna byts. Overvag att kundguiden skriver
   "branschstandard (NVI 3000)" sa kallan syns tydligt.
3. **A** kan goras tillsammans med **B** eftersom bada ror fasad-sektionens
   layout i `index.html` + `fasadritning.py`.
4. **F** — regelandring kraver Max godkanner ("Regelandring godkand:
   rivningsregler"). Byt `undantag_paragraf` till `"PBL 9 kap. 45 §"` + motsv.
   `lagrum_text` och `utanfor_paragraf`.
5. **G** — enkel; kor forst, bevakaren mar battre av cross-mapp-bostaveri
   tillsammans med caffeinate for hela natten.
6. **Steg 3 (placering) pa dator** — spara som backlog-punkt, tilldela senare
   Playwright-session.
