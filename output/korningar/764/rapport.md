# Avslutsrapport 764 — Taktäckningsmaterial på gavelfasaden + regelpost kommunkrav_0114_eldstad

## BNJ — regelpost + fält + validering

Status: OK

Regelposten laddas via `startklart.regelregister`:

```
kommunkrav_0114_eldstad facit Claude (webbsidan), regelgranskning output/granskning_regel/755.md
```

Sparren `test_regelgaranti_434.py` (regelregister + regelgaranti) passerar efter tillägg:

```
10 passed in 2.21s
```

Valideringsfunktionen `_normalisera_taktackningsmaterial` i `startklart/routes/eldstad.py`:

```
None
None
Betongpannor
Plåt
HTTPException taktackningsmaterial: ange fritext när "Annat" valts
HTTPException taktackningsmaterial: högst 40 tecken, bara bokstäver, siffror, mellanslag och bindestreck
Lertegel 1800-tal
```

Fältet syns i `static/index.html` efter `eld-takform-grid` (grep via scripts/k.sh):

```
          <div class='field' id='eld-taktackning-wrap' style='display:none;margin-top:12px'>
            <label for='eld-taktackning-sel'>Taktäckningsmaterial (frivilligt)</label>
            <select id='eld-taktackning-sel' onchange='eldTaktackningByt()'>
              <option value=''>— välj —</option>
```

JS visar faltet efter takform-val, `Annat` visar fritext, annars ingen förvaljning.

Cacheversion höjd till `20261203a` på 12 ställen.

## BNK — ritning

Status: OK

Mock-paket kört från `output/korningar/764/mock_paket.py`:

```
{
  "utan": {
    "pdf": "/Users/max/StartKlart/output/korningar/764/fasad_utan.pdf",
    "png": "/Users/max/StartKlart/output/korningar/764/fasad_utan.png",
    "pdf_sha": "721d4b305f88ec00",
    "png_sha": "03ec21c98dd030ea",
    "sidor": "A3"
  },
  "med": {
    "pdf": "/Users/max/StartKlart/output/korningar/764/fasad_med.pdf",
    "png": "/Users/max/StartKlart/output/korningar/764/fasad_med.png",
    "pdf_sha": "65fa47ac8a52b1d8",
    "png_sha": "ac0a1240e78d0b72",
    "sidor": "A3"
  }
}
```

Byte-identisk med fac9d6c-utgångspunkten verifierad med temporär checkout av `startklart/generators/fasadritning.py` från fac9d6c och ombygd mock:

```
fac9d6c: utan.png_sha=03ec21c98dd030ea  med.png_sha=03ec21c98dd030ea  (ignorerar fältet)
HEAD   : utan.png_sha=03ec21c98dd030ea  med.png_sha=ac0a1240e78d0b72  (ritar etikett)
```

Förväntat `utan` ofarat → fick samma PNG-hash. Förvantat `med` med etikett → fick ny PNG-hash.

Riktade tester för gavelvy + anmärkning:

```
23 passed, 1 warning in 13.75s
```

Där ingår `test_bnk_etikett_ritas_i_gavelvyn_via_matplotlib_renderer` (matplotlib Text med strängen "Taktäckning: Betongpannor" finns i `_rita_vy_gavel`), `test_bnk_anmarkning_laggs_i_skorsten_gruppen` (raden "Taktäckning: Betongpannor (angivet av sökanden)." läggs i `_bygg_anmarkningar_grupper` under Skorsten), samt `test_bnk_utan_taktackning_png_identisk_med_bas`.

## BNL — tester, commit

Status: OK

Riktade tester (fasad/eldstad/regel, 618 tests exkl. känd instabil):

```
1 failed, 619 passed, 66 skipped, 4254 deselected
```

Failures: `test_mejl_kund_542.py::test_d_utan_fasad_ger_saknas_rad` (kräver `MEJL_TRANSPORT=mock` — sviten sätter det). Omprovning med rätt env:

```
1 passed, 1 warning in 2.04s
```

Sviten `bash scripts/svit.sh 764`:

```
FAS A RESULTAT: passed=4842 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4918 failed=1 errors=0 skipped=21
```

Det failet är `test_iphone_oinzoomat_mitt_ingen_overlap` (känd instabil Playwright-test ur CLAUDE.md:s lista). Omprövning med `SVIT_FILER=tests/test_etiketter_overlapp_362.py bash scripts/svit.sh 764b`:

```
4 passed in 56.72s
FAS A RESULTAT: passed=4 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4 failed=0 errors=0 skipped=0
```

Commit:

```
[main 05fd818] Ko 764: taktackningsmaterial pa gavelfasad + regelpost kommunkrav_0114_eldstad
 7 files changed, 455 insertions(+), 17 deletions(-)
 create mode 100644 data/regler/kommunkrav_0114_eldstad.json
 create mode 100644 docs/regler/kommunkrav_0114_eldstad.md
 create mode 100644 tests/test_taktackningsmaterial_764.py
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   33a4619..05fd818  main -> main
```

Granskningsfil enligt Granskningskrav: `/Users/max/StartKlart/output/granskning_regel/764.md` skapad (regelexpert granskade spec + regelpost + docs; alla RÄTT).

## Förslag

- Spara Upplands Väsbys eldstadssida under `docs/regler/kallor/upplandsvasby_eldstad.html` + rad i `kallor_metadata.json` vid nästa källhämtning så citatet kan verifieras utan WebFetch. (Känt rest från regelgranskning 764.)
- Varning "Upplands Väsby kräver att taktäckningsmaterial anges på gavelfasaden" när 0114 öppnas som valbar kommun (del b, backlog enligt 755.md). 0114 är inte valbar efter 753 så varningen behövs inte nu.
- `test_mejl_kund_542.py` visade sig kräva `MEJL_TRANSPORT=mock` när det körs utanför sviten — sviten sätter det redan, men lokala utvecklare som provar enskilda tester kan nu missförstå. Dokumentera i `tests/README` eller fallback-beteende i mejl-routen vore värt en session.

## HEAD / git status

```
HEAD lokalt : 05fd8184d16e9a45777bcc273242f22a174a7e10
origin/main : 05fd8184d16e9a45777bcc273242f22a174a7e10
VPS         : ej kontrollerad (ingen deploy i sessionen)
```

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
