# 635c - Alla som laser kommunprofilerna gar via las_profil + hel svit

Bakgrund: 635b (output/korningar/635b/rapport.md) gjorde kommunfilerna till avvikelser mot _grund. test_plan_skala_602b foll forst for att nagot laste kommunfilen RAATT (utan merge) och missade grundens 'skalor'; 635b lagade det i datan i stallet for i koden. Risk: annan produktionskod laser kommunfilerna raatt och far ofullstandiga profiler. Gren main, HEAD ab830d8. Ingen deploy.

## AZH - hitta raa lasare
grep i startklart/ och scripts/ (inte tests/) efter allt som oppnar startklart/data/kommuner/*.json eller anropar las_rad/slaihop direkt (open, json.load, Path(...'kommuner'), glob). Redovisa fil:rad och om det gar via las_profil (merge) eller raatt.

## AZI - ratta
Varje produktionslasare som behover hela profilen ska anropa las_profil(kod). Ta sedan bort 0160-patchens extra 'skalor: [100]' om den bara lades in for att kompensera (redovisa); behovs den for att utdata ska vara oforandrad, behall och forklara.

## AZJ - prova
pytest: tests/test_skillnadsprofiler_635.py tests/test_grundprofil_620.py tests/test_kommunprofil_571.py tests/test_plan_skala_602b.py tests/test_kommunprofil_572.py tests/test_kundguide_j2.py. Sedan EN gang bash scripts/svit.sh 635c och redovisa SVIT RESULTAT-raden (stoppa aldrig servern medan den kor). Mal: failed 0 (362/475 far falla och redovisas).

## AZK - avslut
En commit 'Profillasare via las_profil (635c)' om nagot andrats, push. Rapport till output/korningar/635c/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
