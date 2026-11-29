# Session 528 — Planritning: exakt avstand till innervagg i stallet for fast '< 1 m'. Max B-innervagg Godkanns 2026-11-14 ('t.ex. 0,80 m'). Pa main. Ingen deploy (deploy = Max separat).

Underlag: output/korningar/525/rapport.md (generatorn marker innervaggen med fast placering_zoner.INNERVAGG_PIL_LABEL). Las om den har filen efter varje kontextsammanfattning. Rapportera under ADP, ADQ, ADR, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash. data/regler (inkl. _sparrar), docs/regler, data/byggr, hooken och .claude/ rors inte. Brandavstandsregeln (1 m, markerat omrade, vad som ar godkant) andras INTE — bara texten/maattet pa ritningen.
- OBS: main innehaller 526 (skorstensbredd fast 0,50 m) som Max inte godkant for deploy (B-527). Ror inte 526; deploy-fragan hanteras av Claude i chatten.
- Tillatna andringar: startklart/generators/ (planritning + placering_zoner), static/js/ bara om avstandet inte redan skickas till servern (da hojs ?v= i index.html enligt test_cacheversion_519), nya testfiler tests/test_innervagg_matt_528.py. Inga befintliga tester andras, tas bort eller skippas. Faller ett befintligt test som kontrollerar '< 1 m'-texten: STOPP, redovisa test och rad (Max beslutar teständring).
- HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna).

## ADP — kartlaggning och andring
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Kartlagg kort: hur innervaggen kommer in (steg 3, falt i payload, koordinater), om avstandet eldstad->innervagg redan beraknas (funktion, rad) och fran vilken punkt (eldstadens ytterkant enligt brandavstandsmattet — samma referens som avstanden till yttervaggar pa ritningen).
Andring: pilen/etiketten till innervaggen visar det beraknade avstandet med samma format som ovriga avstand pa ritningen (m, tva decimaler, komma, t.ex. '0,80 m'). Om avstandet inte kan beraknas (saknade koordinater): behall '< 1 m' och logga det. Inga andra texter andras.
Ny tests/test_innervagg_matt_528.py: (a) innervagg 0,8 m -> etiketten '0,80 m', inte '< 1 m'; (b) 0,35 m -> '0,35 m'; (c) koordinater saknas -> '< 1 m', inget fel; (d) ingen text-overlapp med ovriga etiketter (befintlig overlappskontroll om den finns); (e) innervagg >= 1 m -> som i dag (ingen pil, eller dagens beteende — redovisa).
Kor test_innervagg_matt_528 + tests/test_plan*.py + tests/test_placering*.py + tests/test_innervagg*.py som inte kraver Playwright-server, test_cacheversion_519 och test_docs_storlek. 0 failed, inga nya skipped.
Bild: generera exempelplanritningen for Taby LAHALL 12:9 med innervagg 0,8 m (samma indata som exempel_525) till output/e2e_528/ (PDF + PNG). Oppna och beskriv: etiketten '0,80 m', markerat omrade, cirkeln.
Nyckelord: 0,80 m.

## ADQ — dokument
STATUS.md '## Session 528 (2026-11-14) — Planritning: exakt avstand till innervagg' overst, 'Senast uppdaterad: 2026-11-14 (session 528)', under 20000 byte; test_docs_storlek.
Nyckelord: STATUS.

## ADR — avslut
Commit + push main. spegla_docs.py. granska.py --session 528 --bas <HEAD fran ADP, 40 tecken> sist; rapporten aven till output/korningar/528/rapport.md. Skriv ordet granska.
Nyckelord: granska.
