# Kort granskning session 383

## COMMITS
2ae5b90 docs: presentationsbilder lokalt (session 383)

## FALLNA KOMMANDON
- 2026-11-04T08:06:33Z exit=1 ls output/e2e_377/ output/e2e_380/
- 2026-11-04T08:10:52Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:13:07Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:14:20Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:15:40Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:16:48Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:18:14Z exit=1 python3 output/pres_383/bilder.py
- 2026-11-04T08:28:22Z exit=1 lsof -ti :8000
- 2026-11-04T08:33:24Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IB — förkontroll (BASLINJE)
Status: OK
## IC — bilder (pres_383)
Status: OK
## ID — avslut (granska)
Status: OK

## FORSLAG
- `output/pres_383/bilder.py` tvingades fylla 150 mm manuellt for Contura i10 eftersom registret har `stos_ytterdiameter_mm=200` men saknar `rokror_diameter_mm`. 48 Contura-modeller har samma "endast_ytterdiameter" (kand rest i STATUS.md). Overvag att automatiskt forifylla en typisk invandig diameter i UI nar bara ytterdiameter finns i registret, eller gora det tydligare i formularet (kravs manuell input). Nytta: lagre friktion for installatorer. Risk: regelverk kraver ratt mätt, forifyllning kan vilseleda.
- Fasad-forhandsvisningen laddar via `/api/eldstad/fasad_forhandsvisning` efter eldFasadStegOppnas. Inga tydliga "laddar"-indikatorer i HTML/CSS medan img.complete=false — var tvungen att wait_for_function i scriptet. Overvag att lagga till en spinner eller skeleton under laddning i UI. Nytta: tydligare for anvandaren. Risk: lag.
- Mejl-kolumnen (`#eld-mejl-sec`) finns kvar i HTML aven i KUNDFLODE=1 trots att det ar permanent dolt via `_eldKundflodeShow`. Efter att pilotkoden ar bekraftad som "kundflode = inget mejl" kan hela denna sektion tas bort fran HTML + motsvarande JS. Nytta: mindre kod/komplexitet. Risk: aterinforande av mejl-flodet kraver aterstalla sektionen.
