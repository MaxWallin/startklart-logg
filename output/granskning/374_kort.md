# Kort granskning session 374

## COMMITS
7adba7c docs: kontroll av produktion (session 374)

## FALLNA KOMMANDON
- 2026-11-03T14:48:01Z exit=2 bash scripts/baslinje.py
- 2026-11-03T15:18:43Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## GX — forkontroll
Status: OK (BASLINJE).
## GY — kontroll i produktion
Status: OK (e2e_prod_374).
## GZ — avslut
Status: OK (granska).

## FORSLAG
1. `kor_bilder.py` kunde falla till `--no-proxy-server`-wrappen fran `kor.py` sa att UI-bild-sessionerna inte behover duplicera `args=['--no-proxy-server']` i varje `launch`. Nytta: fardigt skydd mot sysproxy. Risk: lagger ett dependency pa wrappen.
2. "Samma matning" mellan pil-etikett (m, 1 decimal) och raden "Yttervagg inom 1 m: X cm" (cm, heltal) ser inkonsistent ut nar eldstaden snappas med 4-5 cm marginal (pil "0,0 m", rad "5 cm"). Overvag en bevisad regel: visa pilen i cm nar d < 10 cm, eller visa raden i m nar d < 0,1 m, sa att bagge formaten alltid ar jamforbara. Nytta: tydligare slut-anvandar-vy. Risk: andrar bevisade utseenden i session 367.
3. Spec-punkt 2 "Mat i sidan: flammans mitt mot eldstadens mitt (<= 2 px)" kunde formaliseras som en test (test_flamma_centrerad_374.py) som laser `document.querySelector('.eld-eldbl')`-position och `eldToCanvas(eldPlacement.x, eldPlacement.y)` fran JS i Playwright-sessionen. Nytta: regressions-skydd (sessionen 336 hade liknande fel). Risk: ytterligare Playwright-test i sviten (+2-5 s).
