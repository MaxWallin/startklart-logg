Uppdatera `tests/test_rivning_avgift_228.py` och
`tests/test_rivning_bedomning_227.py` sa de letar efter avgift-
och classification-texter i `startklart/rules/rivning_klass.py`
i stallet, nu nar JS inte langre ager dem. Behover egen session
(spec 638 forbjod testandringar utanfor 638-filerna).
Overvag om `renderBedomning` fortfarande behover anropa bade
`/api/rivning/klassificera` och `/api/actions/resolve`.
Klassificera ger allt UI:t ritar lokalt; actions/resolve fyller
bara pa den lagrum-rika reason-texten. En route som returnerar
bada hade varit enklare.
Fortsatt Skydd del C med `_rvAvstand` (eldstad.js:1346-1410) och
fasadsteget (eldstad.js:410/2686) i kommande sessioner.
