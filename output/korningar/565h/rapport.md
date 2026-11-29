# Session 565h — Deploy av 562-567c (STOPP i AMP, deploy EJ KORD)

Spec: `output/spec/565h_deploy_a_matt.md` (5211 B). Max 'Godkanns' 2026-11-19 (DEPLOY_GODKAND).
V (VPS-HEAD ur `output/korningar/561c/rapport.md`, raden "VPS") = `c850042`.

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## AMP — forkontroll (STOPP)

### Ko-statusar

```
562: KLAR
562b: AVBRUTEN  (SAMLAT: OK)
562c: AVBRUTEN  (SAMLAT: OK)
565: KLAR  (SAMLAT: OK)
565b: KLAR  (SAMLAT: OK)
565c: AVBRUTEN  (SAMLAT: OK)
565d: KLAR  (SAMLAT: OK)
565g: AVBRUTEN  (SAMLAT: OK)
565i: AVBRUTEN  (SAMLAT: OK)
567: AVBRUTEN  (SAMLAT: OK)
567b: AVBRUTEN  (SAMLAT: STOPP — slutfordes i 567d, godkant per spec)
567c: AVBRUTEN  (SAMLAT: OK)
567d: AVBRUTEN  (SAMLAT: OK)
```

Not: 562 har KLAR (uppfyller villkoret 'KLAR eller AVBRUTEN med SAMLAT: OK'); rapporten slutar med fem 'Status: OK'-rader (ingen samlat-rad). Godkant som KLAR.

### git log V..HEAD

```
f097197 Fasad: eldstad och rokkanal ritas alltid (567c)
9b1df51 Skorstenshojd: sista resterna av gamla regeln bort (567b+567d)
95f151c Skorstenshojd: bara NVI 3000, gamla regeln borttagen (567)
9e07e9d Planritning: pil_resultat ater korrekt, 531 yttervagg utanfor (565i)
4483b83 Ritningar: ratta regressioner fran 565-serien (565g)
f99f236 Planritning: skorstensetikett fri fran pilar (565d)
1945b09 Fasad: vinkel vid takfot, rokkanal schematisk (565c)
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)
ee99d4e A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)
cfa28be A-matt sista rattningar (562c): taklutning i Not 1, teckenforklaring utanfor byggnad
dbba671 A-matt rattningar (562b): NVI-hojd med genomforing, snyggare F-02, zip-planritning, forval Ja
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
```

Alla 12 commits tillhor sessioner i specen. OK.

### git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/

```
(tom utdata — inga andringar i spparrade kataloger)
```

### Svit

Fore start: `pgrep -fl svit.sh` returnerade exit 1 (tomt — ingen svit igang). OK.

Startad EN gang med nohup + disown. Loggen har EN 'FAS A START'.

```
SVIT MEJL_TRANSPORT=mock
NEON VAKEN 1.1
NEON VAKEN 0.3
SERVER OK
=== FAS A START ===
```

SVIT-slutraderna:
```
FAS A RESULTAT: passed=3899 failed=12 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=3975 failed=12 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=12 errors=0
```

Fas A `-rs`:
```
SKIPPED [4] tests/test_pdf_layout_370.py:284: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

passed=3975. Forvantat `>= 3930`, fick `3975` (uppfyllt). MEN failed=12. STOPP-regel 554 (4) traffas.

### Omkorning av fallna testfiler (lokal server, MEJL_TRANSPORT=mock, samma lage som svit fas A)

Testfiler med failures i fas A: `tests/test_rattning_411.py`, `tests/test_regelgaranti_434.py`, `tests/test_fasad_steg2.py`, `tests/test_hojdreglage_449.py`, `tests/test_fasad_siffror_178.py`, `tests/test_e2e_prod_194.py`, `tests/test_cacheversion_519.py`, `tests/test_etiketter_overlapp_362.py` (undantag: max 2 omkorningar).

Omkorning (endast en gang, enligt 554-regel 4; 362 inte kord igen):
```
10 failed, 45 passed, 5 warnings in 137.64s (0:02:17)
```

FAILED (10, exkl. 362):
```
tests/test_rattning_411.py::test_inga_overlappande_textrutor[valmat_valmning-bas_fx4]
tests/test_rattning_411.py::test_valmat_valmning_skorsten_pa_takbel
tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster
tests/test_fasad_steg2.py::test_formulret_skickar_de_fem_falten
tests/test_hojdreglage_449.py::test_a_ny_skorsten_har_range_med_min_max_step_utan_startvarde
tests/test_hojdreglage_449.py::test_a_ny_textfalt_utan_startvarde
tests/test_hojdreglage_449.py::test_a_playwright_textfalt_synkar_med_range
tests/test_fasad_siffror_178.py::test_inputmode_bevarat
tests/test_e2e_prod_194.py::test_justera_klickas_fore_falten
tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit
```

Utdrag ur felen:
```
# rattning_411::valmat_valmning-bas_fx4
AssertionError: ('valmat_valmning', 'Takfot 2,75 m', 'Rökkanal (invändig, schematisk)')
assert not _overlappar(...)  # textrutor krockar

# rattning_411::test_valmat_valmning_skorsten_pa_takbel
assert sk_topp > meta['nockhojd_m']
assert 4.27 > 4.92  # skorsten_topp < nockhojd

# regelgaranti_434::test_sparr1_inga_okanda_regelforekomster
AssertionError: Nya regelforekomster som inte finns i _kanda_forekomster.json:
  startklart/rules/nvi3000.py:120 (NVI) '''enda stallet som raknar skorstens-toppen fran nvi 3000.

# cacheversion_519::test_v_nyare_an_senaste_js_css_commit
AssertionError: cacheversion 20261118 ar aldre an senaste js/css-commit 20261119
assert '20261118' >= '20261119'
```

STATUS: STOPP per 554 STOPP-regel (4) — flera testfiler faller aven pa omkorningen. Inget mot servern. Fortsatter bara med AMT. (Spec: 'Fel: redovisa, ratta inte.')

Nyckelord: passed.

## AMQ — deploy (EJ KORD)

EJ KORD. STOPP i AMP (omkord svit har failed > 0, ingen kod andras).

Nyckelord: migrations — ej tillampligt.

## AMR — kontroll efter deploy (EJ KORD)

EJ KORD. STOPP i AMP.

Nyckelord: e2e_prod_565h — ej tillampligt.

## AMS — dokumenten (EJ KORD)

EJ KORD. STOPP i AMP. Ingen docs-commit och ingen push.

Nyckelord: COMMITS — ej tillampligt.

## AMT — avslut (OK)

`python3 scripts/pilotklart.py`:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`python3 scripts/sok_personnummer.py`:
```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py` (AVVIKELSE — kand sedan 554/561c, 7 pre-existing Schiedel-rader plus 6 kandidat-rader PERMETER SMOOTH AIR + 2 NVI NVI 3000 med registerformat DOPSE-T450-CPR-265403 utan parser):
```
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     ...
RESULTAT: 3 FEL
```

`bash scripts/server.sh status`:
```
stoppad
```

`python3 scripts/granska.py --session 565h --bas c850042`:
```
SKREV /Users/max/StartKlart/output/granskning/565h.md
```

Nyckelord: granska.

## Forslag

1. **STOPP: svit fas A gav 12 failed; omkorning gav 10 failed.** Deploy av 562-567c maste senarelaggas tills felen ar atgardade i kod. Felen faller i tre grupper:
   - **Regression i fasadritning (valmat, 565c-serien)**: `test_rattning_411.py::test_valmat_valmning_skorsten_pa_takbel` — `sk_topp=4.27 < nockhojd=4.92` (skorstenens topp hamnar nu under nock vid valmat tak). Troligen effekt av 567/567b/567d (NVI-bara skorstenshojd) i kombination med valmat-takbelaggning.
   - **Textruta krockar i fasadritning (valmat)**: `test_rattning_411.py::test_inga_overlappande_textrutor[valmat_valmning-bas_fx4]` — 'Takfot 2,75 m' och 'Rokkanal (invandig, schematisk)' overlappar.
   - **Regelgaranti 434 brott**: `test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster` — `startklart/rules/nvi3000.py:120` har ny regelforekomst 'enda stallet som raknar skorstens-toppen fran nvi 3000.' som saknas i `data/regler/_sparrar/kanda_forekomster.json`. Introducerad i 567/567b/567d — bryter mot CLAUDE.md "Regelgaranti (434)"-reglen.
   - **Cacheversion efter 2026-11-19-commit**: `test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit` — index.html har `?v=20261118*`, senaste js/css-commit ar 2026-11-19 (f097197 "Fasad: eldstad och rokkanal ritas alltid (567c)"). Cacheversionen maste bumpas till 20261119x.
   - **Playwright-tester (ev. flaky, hittade i omkorningen)**: `test_fasad_steg2.py`, `test_hojdreglage_449.py` (3 st), `test_fasad_siffror_178.py`, `test_e2e_prod_194.py`, `test_etiketter_overlapp_362.py` (2 st). Kan vara regressioner i HTML/JS fran 565-serien eller miljoberoende; behover granskas enskilt.

2. **Rekommendation**: en kort rattningssession (f.ex. 568) som (a) bumpar cacheversionen till 20261119x, (b) atgardar valmat-skorstenshojd under NVI 3000 med genomforing nara nock, (c) uppdaterar `_sparrar/kanda_forekomster.json` for nvi3000.py:120 enligt CLAUDE.md "Regelandring godkand"-processen, (d) retar fasadritningens textplacering i valmat-fallet, och (e) utreder Playwright-testerna enskilt. Darefter en 565h'-korning.

3. Pre-existing 561c-forslag kvarstar: output-volym saknas i docker-compose, modeller-API saknar `dop_sha256`/`dop_url`, arende.json saknas i zip, Schiedel PERMETER 25 DoP-nummerformat.

## HEAD

- HEAD lokalt (main): `f097197`
- origin/main: `f097197`
- VPS: `c850042` (ej uppdaterad — deploy EJ KORD, VPS forblir pa 561c-niva)
