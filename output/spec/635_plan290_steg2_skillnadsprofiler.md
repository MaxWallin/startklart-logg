# 635 - Plan 290 steg 2: skillnadsprofiler for de 11 pilotkommunerna + datadrivna tester

Bakgrund: output/spec/plan_290_kommuner.md (Max Godkanns 2026-11-23). Steg 1 (620) gav startklart/data/kommuner/_grund.json + profil.py (kommunprofil = _grund + avvikelser) och falt 'niva'. De 11 profilerna (0115 0117 0123 0160 0162 0163 0186 0188 2321 2380 2580) ar fortfarande hela profiler. Gren main, HEAD 3666e6e. Ingen deploy. Utdata for kunden far INTE andras: baslinje 571 byte for byte.

## AZA - kartlagg
Las profil.py, _grund.json och de 11 filerna. Redovisa per kommun: vilka falt ar identiska med _grund (kan strykas), vilka avviker (rubrik, lage, skala, inskicksvag, tillagg, borttag). Redovisa niva per kommun (ska vara: 0160/0188/0115/0117/0162 = 3; 0123/0163/0186/2380/2580/2321 = 2).

## AZB - skriv om
Skriv om varje kommunfil till bara avvikelser mot _grund i det format profil.py redan stodjer (utoka profil.py bara om ett avvikelseslag saknas; redovisa). Varje avvikelse far 'kalla' (url eller session/rapport) dar den finns i dag; saknas kalla: 'kalla': 'saknas' - hitta inte pa.

## AZC - datadrivna tester
Ny testfil tests/test_skillnadsprofiler_635.py: (1) for varje kommunfil: profil.py ger samma sammanslagna profil som fore omskrivningen (jamfor mot en fixture output/korningar/635/fore.json som du skriver FORE AZB med nuvarande profil.py); (2) listan over kommuner och nivaer laddas ur filerna, ingen hardkodad lista; (3) varje avvikelse har 'kalla'.
pytest: tests/test_skillnadsprofiler_635.py tests/test_grundprofil_620.py tests/test_kommunprofil_571.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2380_595.py tests/test_kommunprofil_2580_596.py tests/test_kundguide_j2.py tests/test_skydd_632.py. test_kommunprofil_571 (baslinjen) ska vara gron utan andring. HELA SVITEN KORS INTE.

## AZD - avslut
Commits: en for AZB (data + ev. profil.py), en for testerna. Push. Rapport enligt CLAUDE.md till output/korningar/635/rapport.md: tabell kommun / antal rader fore / efter / antal avvikelser / niva. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
