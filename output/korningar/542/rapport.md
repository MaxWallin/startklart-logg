# Session 542 — Kundmejlet: BILAGOR-listan matchar bilagorna + amnesrad

Spec: `output/spec/542_mejl_bilagor.md` (3568 B).

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja. Ingen deploy, inga riktiga mejl (klient fixtyr monkeypatchar `skicka_mejl` till mock).

HEAD vid start lokalt = origin/main = `a3755024032fedf2db52fddd6cdbcd12a9e00cd3`.

## AGB — rattning

Status: OK. Nyckelord: BILAGOR.

Spec-krav 1 (rotorsak med fil:rad):
Rotorsaken ar `startklart/mejl/byggare.py:_bilagor_rader` som byggde listan ur `upload_rader` genom `dokument` + `arcname_map`. `routes/mejl.py:_las_dokument` plockar varje fil i run_dir med `'fasadritning' in fname.lower()` och lagger till `dokument['fasad']` — om run_dir innehaller en extra `fasadritning_meta.json` (eller fler fasadritnings-filer an zip:en) utvidgas `dokument['fasad']` + `arcname_map` till arcnames som inte finns i zip:en (`3_Fasadritning_1.pdf`, `4_Fasadritning_2.json`). Zip:en byggdes tidigare med en annan dokument-plan, sa namnen divergerar. Mejltexten namngav da `_1.pdf`/`_2.json` medan de faktiska bilagorna var `3_Fasadritning.pdf` + `4-6`.

Spec-krav 2 (BILAGOR = zip-filer):
```
$ cat startklart/mejl/byggare.py | sed -n '58,130p'
def _bilagor_rader(kommun_kod, dokument, arcname_map, rokkanal_typ=None,
                   bilagor_meta=None):
    ...
    uppladd = []
    if bilagor_meta:
        for b in bilagor_meta:
            arc = b.get('arcname') if isinstance(b, dict) else b
            if not arc or arc == 'kundguide.pdf':
                continue
            if arc in arcname_to_entry:
                status, etikett = arcname_to_entry[arc]
            else:
                namn = _parse_arcname_namn(arc)
                nyckel = _NAMN_TO_NYCKEL.get(namn or '')
                etikett = nyckel_to_etikett.get(nyckel, _OVRIGA_ETIKETT) \
                    if nyckel else _OVRIGA_ETIKETT
                status = 'uppladd'
            uppladd.append((arc, etikett, status))
```

Spec-krav 3 (amnet):
```
$ sed -n '446,452p' startklart/routes/mejl.py
    avsandarnamn = 'StartKlart <%s>' % MEJL_FRAN
    if fastighet:
        amne = 'Handlingar f\u00f6r anm\u00e4lan \u2014 %s' % fastighet
    else:
        amne = 'Handlingar f\u00f6r anm\u00e4lan'
```

Spec-krav 4 (`_OUTPUT_DIR` ersatt med `config.OUTPUT_DIR`):
```
$ grep -nE '_OUTPUT_DIR|OUTPUT_DIR' startklart/routes/mejl.py
22:    OUTPUT_DIR,
339:def _kund_lank_dir():
340:    return os.path.join(OUTPUT_DIR, 'kund_lankar')
443:            'zip': os.path.relpath(zip_path, OUTPUT_DIR),
641:    for root, dirs, _ in os.walk(OUTPUT_DIR):
```
Produktionen laser nu `config.OUTPUT_DIR` overallt: `kund_lankar/` i `_kund_lank_dir()` (makedirs/open i spara/las), `_hittа_run_dir` via `os.walk(OUTPUT_DIR)`, zip-relpath i mock/`_kund_spara_lank`. Fallback i `_kund_hitta_run_dir` fran 541b borttagen; funktionen inlinead till `_hittа_run_dir`.

Spec-krav 5 (svit_kundflode.txt):
```
$ cat scripts/svit_kundflode.txt
tests/test_skorsten_ren_473.py
tests/test_skorsten_nock_475.py
tests/test_samtidighet_476.py
tests/test_skorsten_sida_484.py
tests/test_skorstenar_ofiltrerade_500.py
tests/test_mejl_kund_541.py
tests/test_mejl_kund_541_playwright.py
tests/test_mejl_kund_542.py
```

Spec-krav 6 (nytt test + mejl.txt ordagrant):
```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_542.py -q
.....                                                                    [100%]
5 passed, 1 warning in 2.36s
```

Mejltexten ordagrant ur `output/e2e_542/mejl.txt`:
```
From: StartKlart <handlingar@startklart.ai>
To: kund@example.se
Reply-To: info@startklart.ai
Subject: Handlingar för anmälan — LAHÄLL 12:9
Bilagor: 7 st
  - kundguide.pdf (86 bytes)
  - 1_Situationsplan.pdf (86 bytes)
  - 2_Planritning.pdf (86 bytes)
  - 3_Fasadritning.pdf (86 bytes)
  - 4_Prestandadeklaration_eldstad.pdf (86 bytes)
  - 5_Prestandadeklaration_skorsten.pdf (86 bytes)
  - 6_Kontrollplan.pdf (86 bytes)

--- Text (plain) ---
Hej ,

Här kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i Täby kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.

Hör av dig om du undrar över något.
, StartKlart

Öppna kundguide.pdf först och följ stegen där.

Öppna e-tjänsten: https://service.taby.se/TAB-BYGG-PBL

BILAGOR
1_Situationsplan.pdf: laddas upp i fältet Situationsplan
2_Planritning.pdf: laddas upp i fältet Planritning
3_Fasadritning.pdf: laddas upp i fältet Fasadritning
4_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Övriga filtyper
5_Prestandadeklaration_skorsten.pdf: laddas upp i fältet Övriga filtyper
6_Kontrollplan.pdf: laddas upp i fältet Övriga filtyper
kundguide.pdf: steg-för-steg-guiden, laddas inte upp

FRÅGOR?
StartKlart
info@startklart.ai

Skickat via StartKlart.
Så hanterar vi dina uppgifter: https://startklart.ai/integritet
```

Testkorning (spec: 541 + 542 + 541_playwright + alla befintliga mejltester + test_cacheversion_519):
```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_d1.py tests/test_mejl_d2.py tests/test_mejl_d5.py tests/test_mejl_facit.py tests/test_mejl_h4.py tests/test_mejl_h5.py tests/test_mejl_vs_guide_x2.py tests/test_zip_i_guide_och_mejl.py tests/test_bilagor_rakn_k4.py tests/test_mejl_v2v3.py tests/test_handlingspaket_bort.py tests/test_mejl_text_plain.py tests/test_mejl_ui.py tests/test_mejl_d3.py tests/test_mejl_d4.py tests/test_mejl_g4.py tests/test_mejl_h8.py tests/test_mejl_j3.py tests/test_mejl_l6.py tests/test_observera_vs_mejl.py tests/test_cacheversion_519.py
================== 320 passed, 17 skipped, 1 warning in 7.91s ==================
```
0 failed. De 17 skipped = baslinjen (Playwright-tester som kraver localhost:8000: test_mejl_ui, test_mejl_h8, test_mejl_kund_541_playwright).

Commit + push:
```
$ git log --oneline -3
b6b1879 docs: uppdatera CLAUDE.md och STATUS.md
dfafb32 542: kundmejlets BILAGOR matchar bilagorna + amne med fastighet
a375502 docs: uppdatera CLAUDE.md och STATUS.md
```

## AGC — dokument

Status: OK. Nyckelord: STATUS.

```
$ head -6 STATUS.md
# STATUS.md — StartKlart

> **Syfte:** Aktuellt projektläge: de tre senaste sessionerna, Nästa och Kända rester. Alltid senast överst.
> För arbetsregler, se CLAUDE.md. För teknisk referens, se `docs/ref/`.
> Senast uppdaterad: 2026-11-15 (session 542)
```

- `## Session 542 (2026-11-15) — Kundmejlet: bilagelistan och amnet` ligger overst.
- Session 540 flyttad till `docs/status_arkiv.md` (overst dar).
- Kanda rester: BILAGOR-raden (`Kundmejlets BILAGOR-lista kan namnge andra filer...`) + `_OUTPUT_DIR`-raden (`routes/mejl.py: _OUTPUT_DIR vs config.OUTPUT_DIR dubbla sokvagar...`) borttagna.
- STATUS.md storlek:
```
$ bash scripts/k.sh wc -c STATUS.md
19680 STATUS.md
```
Under 20000 B.
- `test_docs_storlek`:
```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.11s
```

## AGD — avslut

Status: OK. Nyckelord: granska.

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

`scripts/granska.py --session 542 --bas a3755024032fedf2db52fddd6cdbcd12a9e00cd3` kors sist (efter denna fil skrivs).

granska

## Forslag

- 1) `_las_dokument` i `routes/mejl.py:701` matchar `'fasadritning' in fname.lower()` som fangar `fasadritning_meta.json` (eller alla filer som bara har 'fasadritning' i namnet). Spar att strama till till PDF/PNG/JPG — fallet i prod skulle da aldrig ha natt mejlet oavsett fixen i byggare.
- 2) Kunden kan vilja veta hur stor zip-filen ar (3,9 MB) i mejlet, sa att val mellan 'bifogat' och 'lank' blir begripligt om lanken behovs senare. Ingen akut, men latt att lagga pa en rad under BILAGOR.
- 3) Kontrollplanen/DoP ligger alla under 'Ovriga filtyper'. Overvag att fortydliga for kunden att det ar e-tjanstens falt, inte en gemensam katalog — t.ex. 'laddas upp i e-tjanstens falt Ovriga filtyper'. Behover specas, inte en session.

## HEAD

HEAD lokalt = origin/main = `b6b187946d325965ab8270dc570304f09765e717`. VPS ej kontrollerad.
