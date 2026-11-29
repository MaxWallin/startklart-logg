# Session 504 — Nattfönster för deploy i kön

## AAA — ändring och test

Status: OK.

`scripts/ko/bevakare.py`:
- `_las_godkand_fil` godtar nu 2 eller 3 rader och returnerar `(sha, tid, nattfonster)`. Rad 3 måste vara exakt `nattfonster: ja`; allt annat (inkl. `nattfonster: nej` eller 4+ rader) ger `DEPLOY_GODKAND har fel format`.
- `_deploy_godkand` använder `nattfonster`-flaggan: när timmen är utanför 07:00-22:59 Stockholm och `nattfonster=True` hoppas kontrollen över och `_logga('<nnn> nattfonster (Max-godkannande)')` skrivs i `bevakare.log`. Alla övriga kontroller (sha256 mot prompt.md, ≤ 3 h, inte mer än 5 min i framtiden, rad 1 'Deploy') är oförändrade.

Nya testfall i `tests/test_ko_deploy_godkand.py` (6 st, totalt 14):

- `test_9_nattfonster_2_rader_kl_03_avvisas` — 2-rads godkännande kl 03 → `'07:00-22:59'` i orsaken.
- `test_10_nattfonster_ja_kl_03_godkanns` — 3 rader med `nattfonster: ja` kl 03 → `None` + loggrad med `'nattfonster (Max-godkannande)'`.
- `test_11_nattfonster_ja_fel_sha256_avvisas` — rätt rad 3 men fel sha → `'sha256'`-fel.
- `test_12_nattfonster_ja_fyra_timmar_gammal_avvisas` — rätt rad 3 men 4 h gammal → `'aldre an 3 h'`.
- `test_13_rad3_nattfonster_nej_ger_fel_format` — rad 3 `nattfonster: nej` → `'DEPLOY_GODKAND har fel format'`.
- `test_14_fyra_rader_ger_fel_format` — 4 rader → `'DEPLOY_GODKAND har fel format'`.

Befintliga tester i filen är orörda.

Rå pytest-utdata (slutraden):

```
============================= test session starts ==============================
platform darwin -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0 -- /usr/local/opt/python@3.14/bin/python3.14
collected 19 items

tests/test_ko_deploy_godkand.py::test_1_utan_godkand_fil_avvisas PASSED  [  5%]
tests/test_ko_deploy_godkand.py::test_2_fel_sha_avvisas PASSED           [ 10%]
tests/test_ko_deploy_godkand.py::test_3_tid_4h_gammal_avvisas PASSED     [ 15%]
tests/test_ko_deploy_godkand.py::test_4_natt_avvisas PASSED              [ 21%]
tests/test_ko_deploy_godkand.py::test_5_forsta_raden_utan_deploy_avvisas PASSED [ 26%]
tests/test_ko_deploy_godkand.py::test_6_allt_ratt_godkanns PASSED        [ 31%]
tests/test_ko_deploy_godkand.py::test_7_utan_forbjudet_ord_godkanns_utan_fil PASSED [ 36%]
tests/test_ko_deploy_godkand.py::test_9_nattfonster_2_rader_kl_03_avvisas PASSED [ 42%]
tests/test_ko_deploy_godkand.py::test_10_nattfonster_ja_kl_03_godkanns PASSED [ 47%]
tests/test_ko_deploy_godkand.py::test_11_nattfonster_ja_fel_sha256_avvisas PASSED [ 52%]
tests/test_ko_deploy_godkand.py::test_12_nattfonster_ja_fyra_timmar_gammal_avvisas PASSED [ 57%]
tests/test_ko_deploy_godkand.py::test_13_rad3_nattfonster_nej_ger_fel_format PASSED [ 63%]
tests/test_ko_deploy_godkand.py::test_14_fyra_rader_ger_fel_format PASSED [ 68%]
tests/test_ko_deploy_godkand.py::test_8_hook_blockerar_write_till_godkand PASSED [ 73%]
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 78%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 84%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 90%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 95%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]

============================== 19 passed in 0.38s ==============================
```

0 failed, inga nya skipped. Bevakarens testfil hade 8 tester före (test_1..test_8) och har 14 nu (test_1..test_7, test_9..test_14, test_8 flyttad till slutet av filen men oförändrad).

`output/ARBETSSATT.md` fick en ny rad under `## Gräns för beslut (Max 2026-10-12)`:

```
- Deploy utanför 07:00-22:59: Claude skriver tredje raden nattfonster: ja i DEPLOY_GODKAND bara när Max i chatten uttryckligen godkänt deploy i natt (beslutsloggen hänvisar till det).
```

Launchd-fråga: Inga `.plist`-filer finns i repot (`find . -name '*.plist'` → tom). `docs/ref/ko.md:5` säger att kön "kör launchd `ai.startklart.ko` var minut". Varje minut startar launchd en ny Python-process som läser `scripts/ko/bevakare.py` från disk — ingen omstart krävs, ändringen slår igenom nästa jobb. Jag startade inte om något.

Nyckelord: nattfonster.

## AAB — avslut

Status: OK.

STATUS.md: `## Session 504 (2026-11-12) — Nattfönster för deploy` överst, `Senast uppdaterad: 2026-11-12 (session 504)`, äldsta sessionen (501c) flyttad till `docs/status_arkiv.md` överst. Storlek 16662 B (< 20000 B). `test_docs_storlek.py`: 5 passed.

Commit + push:

```
[main d5d9e12] 504: nattfonster for deploy i kon (valfri rad 3)
 2 files changed, 77 insertions(+), 7 deletions(-)
[main 0df2571] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 15 insertions(+), 8 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   488af25..0df2571  main -> main
```

`scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`scripts/granska.py --session 504 --bas 488af25acca8b8945b8a2383ca11f1eda3f09172`:

```
SKREV /Users/max/StartKlart/output/granskning/504.md
```

Nyckelord: granska.

## Förslag

- `_deploy_godkand` loggar nu via `os.path.basename(mapp)` när nattfönstret används. När mapp är en riktig kö-mapp (`output/ko/504/`) blir detta rätt NNN; för tester där `mapp=tmp_path` blir basename en slumpad sträng. Testerna monkeypatcha redan `_logga`, så det är inget problem, men om du vill ha identisk loggrad i prod kan `_deploy_godkand` alternativt ta `nnn` som argument.
- `AAB`-sektionen i spec:en säger "Skriv ordet granska" — det räknas som nyckelordet och står redan i den här sektionen och i STATUS.md.

## HEAD

- HEAD lokalt:  `0df25719764c77a40914f16a97e54f0c8b87fe11`
- origin/main: `0df25719764c77a40914f16a97e54f0c8b87fe11`
- VPS: ej kontrollerad.
