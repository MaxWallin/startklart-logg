# AVSLUTSRAPPORT — Session 166

## CN — Baslinje

Status: OK

`bash scripts/k.sh python3 scripts/baslinje.py --head 7c8a191`:

```
BASLINJE OK
```

Baslinjen fore andringar ar session 165:s svit `2203 passed, 1 skipped` (ur STATUS.md session 165 CM). Hela sviten koptes efter andringarna i CR, inte som separat forsvit.

## CO — Skorstenen framfor taket i langsidevyn

Status: OK

`startklart/generators/fasadritning.py:_rita_vy_langsida` fick en zorder-fyllning nar sk_bot ligger under nocken (icke-utanpa). `bash scripts/k.sh sed -n '483,497p' startklart/generators/fasadritning.py` visar fixen:

```
    if flip:
        sx_vy = langd - sx_vy
    if utanpa or sk_bot >= nock - 1e-9:
        ax.plot([sx_vy - _SKORSTEN_BREDD_M / 2.0, sx_vy - _SKORSTEN_BREDD_M / 2.0,
                 sx_vy + _SKORSTEN_BREDD_M / 2.0, sx_vy + _SKORSTEN_BREDD_M / 2.0],
                [sk_bot, sk_topp, sk_topp, sk_bot], 'k-', linewidth=1.6)
    else:
        xl = sx_vy - _SKORSTEN_BREDD_M / 2.0
        xr = sx_vy + _SKORSTEN_BREDD_M / 2.0
        ax.fill([xl, xr, xr, xl], [sk_bot, sk_bot, sk_topp, sk_topp],
                color='white', edgecolor='none', zorder=5)
        ax.plot([xl, xl], [sk_bot, sk_topp], 'k-', linewidth=1.6, zorder=6)
        ax.plot([xr, xr], [sk_bot, sk_topp], 'k-', linewidth=1.6, zorder=6)
        ax.plot([xl, xr], [sk_topp, sk_topp], 'k-', linewidth=1.6, zorder=6)
    _rita_skorsten_text(ax, sx_vy, sk_topp, beskr)
```

Vit `ax.fill` zorder=5 doljer taklinjen; sidor+topp zorder=6. Ingen vagrat bottenlinje. Vid utanpa eller skorsten i nocken anvands den gamla ritningen.

Nya enhetstester i `tests/test_fasadritning_skorsten_langsida.py` kordes med `bash scripts/k.sh python3 -m pytest tests/test_fasadritning_skorsten_langsida.py --tb=short -q`:

```
.....                                                                    [100%]
5 passed in 0.74s
```

`startklart/generators/kundguide_layout.py` orord. `_rita_vy_gavel` orord.

## CP — Bannertext och fasadritningen i listan

Status: OK

Bannertexten i produktion har redan ratt text, bevisat med `bash scripts/k.sh grep -n "utanp" static/js/eldstad.js | head -5`:

```
259:  var utanpa = document.getElementById('eld-utanpa-falt');
264:  if (val === 'utanpaliggande') {
265:    utanpa.style.display = '';
268:    utanpa.style.display = 'none';
277:    var fasadTyper = (ELD_KOMMUNKRAV && ELD_KOMMUNKRAV.fasad_rokkanal_typer) || ['invandig', 'utanpaliggande'];
```

Visningstexter med \u00e5 (utanp\u00e5liggande): `bash scripts/k.sh grep -rn "utanp\\\\u00e5liggande skorsten\\|Utanp\\\\u00e5liggande skorsten\\|utanp..liggande skorsten" static startklart | head -8`:

```
/Users/max/StartKlart/static/js/eldstad.js:910:          _kText = 'Konstruktionshandling tillkommer \u2014 utanp\u00e5liggande skorsten.';
/Users/max/StartKlart/static/js/eldstad.js:1875:        if (khHint) khHint.textContent = 'Kr\u00e4vs vid utanp\u00e5liggande skorsten eller n\u00e4r eldstaden v\u00e4ger mer \u00e4n ' + data.tung_eldstad_kg + '\u00a0kg';
/Users/max/StartKlart/startklart/actions/resolver.py:107:                'Utanp\u00e5liggande skorsten inom detaljplan kr\u00e4ver bygglov '
/Users/max/StartKlart/startklart/generators/kontrollplan_eldstad.py:87:    'utanpaliggande': 'Utanp\u00e5liggande skorsten',
/Users/max/StartKlart/startklart/routes/eldstad.py:818:            msg = 'Konstruktionshandling saknas \u2014 bifoga konstruktionshandling f\u00f6r tung eldstad / utanp\u00e5liggande skorsten'
```

Alla kundtexter har \u00e5. Ingen rattning behovdes.

Punkt 6 — fasadritningen i docs-listan. Flodet som styr genereringen (ur grep efter `fasadritning_niva` i `startklart/routes/eldstad.py`):

```
763:        from startklart.rules.fasad import fasadritning_niva as _fasad_niva
764:        _fasad_krav = _fasad_niva(kommun_kod, rokkanal_typ) == 'kravs'
765:        if _fasad_krav and _fasad_entries:
```

`fasadritning_niva(0160, *)` returnerar `kravs` for alla tre rokkanal-typer. Resolvern tar bort `fasadritning` ur `documents` for `befintlig`, men det styr bara `legal_type` — inte zipens innehall.

`scripts/e2e_166.py` koptes med `KUNDFLODE=1` for Taby LAHALL 12:9 med Contura i1 (vikt=None). `bash scripts/k.sh cat output/e2e_166/zip_ny.txt`:

```
kundguide.pdf
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
```

`bash scripts/k.sh cat output/e2e_166/zip_befintlig.txt`:

```
kundguide.pdf
1_Situationsplan.pdf
2_Planritning.pdf
3_Fasadritning.pdf
4_Prestandadeklaration_eldstad.pdf
5_Kontrollplan.pdf
```

Fasadritning (nr 3) finns i bada fall. Kommunkrav och data/byggr orord.

## CQ — Bevis pa riktig fastighet

Status: OK

Lokal server med `KUNDFLODE=1`. `bash scripts/k.sh curl -s http://localhost:8000/api/mejl/status`:

```
{"aktiv":false,"meddelande_mall":"Hej {fornamn},\n\nHär kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i {kommunnamn} kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.\n\nHör av dig om du undrar över något.\n{montor}, {firma}","kundflode":true}
```

Playwright hamtade polygon for Taby LAHALL 12:9 (byggnad 1, 13 horn, 101 kvm, langd 12,4 m, bredd 8,7 m, vinkel 101,3°). Standardvarden fran fasadsteget: vagghojd 2,7 m, taklutning 27°, skorsten 1,0 m over nock.

`bash scripts/k.sh cat output/e2e_166/placering.txt`:

```
sadeltak_a: avstand_till_nock=0.18 m (sy=4.17, bredd=8.70)
sadeltak_b: avstand_till_nock=2.44 m (sy=6.79, bredd=8.70)
valmat_b: avstand_till_nock=2.44 m (sy=6.79, bredd=8.70)
pulpettak_b: avstand_till_nock=2.45 m (sy=6.25, bredd=8.70)
platt_b: avstand_till_nock=0.00 m (sy=6.79, bredd=8.70)
utanpa: skorsten pa fasad
```

6 PNG + 5 zoom-utsnitt (4x) beraknade fran skorstenens paper-mm-position. `bash scripts/k.sh cat output/e2e_166/zoom_cmp.txt`:

```
sadeltak_b_gavel_zoom.png vs sadeltak_b_lang_zoom.png: olika
sadeltak_b_gavel_zoom.png vs pulpettak_b_gavel_zoom.png: olika
sadeltak_b_gavel_zoom.png vs pulpettak_b_lang_zoom.png: olika
sadeltak_b_gavel_zoom.png vs sadeltak_a_gavel_zoom.png: olika
sadeltak_b_lang_zoom.png vs pulpettak_b_gavel_zoom.png: olika
sadeltak_b_lang_zoom.png vs pulpettak_b_lang_zoom.png: olika
sadeltak_b_lang_zoom.png vs sadeltak_a_gavel_zoom.png: olika
pulpettak_b_gavel_zoom.png vs pulpettak_b_lang_zoom.png: olika
pulpettak_b_gavel_zoom.png vs sadeltak_a_gavel_zoom.png: olika
pulpettak_b_lang_zoom.png vs sadeltak_a_gavel_zoom.png: olika
```

Visuell kontroll (Read): `sadeltak_b_lang_zoom.png` visar skorstenen framfor nocken — ingen linje genom skorstenen (session 166-fixen). `pulpettak_b_lang_zoom.png` visar samma for pulpettak. `sadeltak_b_gavel_zoom.png` och `sadeltak_a_gavel_zoom.png` visar skorstenen pa taksluttning respektive vid apex (session 165-fixen).

`bash scripts/k.sh cat output/e2e_166/kh_fall.txt`:

```
vikt<400: har_kh=False
  banner: (dold)
  docs: situationsplan,planritning,kontrollplan,prestandadeklaration
ingen vikt: har_kh=False
  banner: (dold)
  docs: situationsplan,planritning,kontrollplan,prestandadeklaration
utanpaliggande: har_kh=True
  banner: Konstruktionshandling tillkommer — utanpåliggande skorsten.
  docs: situationsplan,planritning,kontrollplan,prestandadeklaration,fasadritning,konstruktionshandling
```

`/api/eldstad/fasad_forhandsvisning` returnerar nu `vy_langsida_flip`, `vy_gavel_flip`, `sidformat`, `skorsten_x_m_i_langsida_vy`, `skorsten_x_m_i_gavel_vy` i meta sa att zoom-berakning kan ske utifran korrekt flippad position. Frontenden berors inte. Montorsflodet (`KUNDFLODE=0`) oforandrat — hela sviten koptes i standardmiljo (CR).

## CR — Svit och avslut

Status: OK

Server i standardmiljo (ingen KUNDFLODE). Hela sviten:

```
2208 passed, 1 skipped, 54 warnings in 877.10s (0:14:37)
```

+5 nya tester (2203 → 2208). Inga nya fel. Inget befintligt test andrat, skippat eller borttaget.

Commit kod: `0cc2b9f feat(session166): skorstenen framfor taket aven i langsidevyn + bevis for Taeby LAHALL 12:9` (pushad).

Commit docs: `2cabafc docs: uppdatera CLAUDE.md och STATUS.md` (pushad). STATUS.md session 166 overst, session 163 flyttad till `docs/status_arkiv.md`.

STATUS.md och CLAUDE.md speglade till `output/docs/` (`spegla_docs.py`: `Speglat 29 filer till /Users/max/StartKlart/output/docs`). `scripts/gallra_lokalt.py --radera`: `Antal: 0, Raderade: 0`.

`python3 scripts/granska.py --session 166 --bas 7c8a191`:

```
SKREV /Users/max/StartKlart/output/granskning/166.md
```

Fallna kommandon ur `output/granskning/166.md` (`bash scripts/k.sh grep "exit=1" output/granskning/166.md`):

```
- 2026-10-16T21:23:24Z  exit=1
- 2026-10-16T21:53:37Z  exit=1
```

- 2026-10-16T21:23:24Z: `python3 scripts/e2e_166.py --bara-cq` foll pa `RuntimeError: kan inte hitta placering sadeltak_b`. Rotorsak: fy-grid i `_hitta_placering` taeckte inte 1,5 m fran nocken i den roterade polygonen. Lost med 2D-grid (fx+fy) + delat kriterium (naraste vs minst 1,5 m).
- 2026-10-16T21:53:37Z: `git add STATUS.md docs/status_arkiv.md output/docs/STATUS.md output/docs/CLAUDE.md` foll pa `.gitignore` eftersom `output/` ar ignorerad. Lost genom att utelamna `output/docs/` ur `git add`; `spegla_docs.py` i slutet speglar dokumenten utanfor git.

Server stoppad, port 8000 fri:

```
stoppad
```

## HEAD lokalt / origin/main / VPS

`bash scripts/k.sh git rev-parse HEAD origin/main`:

```
2cabafcb8637f97d9e8d34ebe6c746dd1ee0e660
2cabafcb8637f97d9e8d34ebe6c746dd1ee0e660
```

- HEAD lokalt: `2cabafc`
- origin/main: `2cabafc`
- VPS: `34fadd5` (session 162, enligt CLAUDE.md — ej uppdaterad i session 166, ingen deploy)

## Forslag

- `_hitta_placering` iterar `fasad_forhandsvisning` upp till 49 ganger per takform. Direkt anrop till `skorsten_lage` fran skriptet skulle spara nagra sekunder per bild. Nytta: snabbare bevisgenerering. Risk: liten.
- Zoom-utsnittet antar A4-landskap och default-margin (15 mm). Fungerar for LAHALL 12:9 men bryter om framtida fastigheter kraver A3. Ritmotorn kunde exponera `x1_mm`, `x2_mm`, `y_bot_mm`, `axes_h_mm` i meta sa att berakningen inte spekulerar. Nytta: robustare bevis. Risk: liten.
- `scripts/e2e_165.py:99` har kvar hardkodad ASCII `utanpaliggande` fallback-text, som felaktigt loggades i session 165:s kh_fall.txt (webbsidan visade \u00e5). Overvag att hamta banner-text direkt fran DOM. Nytta: fardre falska granskningsavvikelser. Risk: liten.
