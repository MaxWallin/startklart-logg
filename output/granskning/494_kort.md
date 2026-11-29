# Kort granskning session 494

## COMMITS
1b24eae docs: klicktest i produktion (session 494)

## FALLNA KOMMANDON
- 2026-11-11T14:22:45Z exit=2 grep -n -E eld-steg\|eld-varumarke\|eld-modell\|eld-skorsten\|Premodul\|NVI 3000\|PERMETER\|ur registret\|Ur registret s

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YK (forkontroll) - Status: OK
## YL (klick i produktion) - Status: OK
## YM (avslut) - Status: OK

## FORSLAG
1. Snabbare framtida klicktester om `scripts/e2e_prod.py` far ett `--viewport iphone` och exponerar skorstens-val som ett eget steg - nytta: aterbrukbar helper; risk: mer kod att underhalla.
2. `las_stegmatare`-logiken ar duplicerad i flera helpers; en liten modul `scripts/ui_detekt.py` med `aktiv_wizard_panel(page)` som kanner till eldstadsflodets eldp1/eldp2/eldp3/eldp4f och rivningens egna panels - nytta: slut pa `wp1`-AVVIKELSEN; risk: ingen (lasande).
3. Spararkod som ar producerad av Claude men bara fungerar i kundflodet (`#eld-barande-konstruktion`, `#eld-forbranningsluft`) ar sarbara for id-byten. Om de enterprise-fasta falten laggs i en namngiven konstant i `docs/ref/frontend.md` sparar det tid vid framtida klicktester.
