# 746 - Pilotkontrollen omfattar Fas B (0184, 0380, 0183, 0139, 0187, 0191, 0114). Testverktyg, ingen kundtext. Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude (inom gransen: testverktyg). Bakgrund: 742-745 Forslag - scripts/pilotklart.py::profil_kommuner() tar nu med de sju icke-pilot-profilerna som saknas i MATRIS, sa --alla fallerar. Backlog: 'Pilotkontrollens MATRIS saknar fas B-kommunerna'. Rapportera under BMF, BMG, BMH, exakt de.

## Tillatna filandringar
- scripts/pilotklart.py (MATRIS + ev. filtrering), tests som testar pilotklart (t.ex. tests/*pilotklart*), nya tests/test_pilotklart_fasB_746.py.
- Inga andringar i profiler, kundguide, innehall, regler, ritmotor, formular eller config.

## BMF - MATRIS
Lagg in de sju i MATRIS med detaljkrav HAMTADE ur respektive profil (startklart/data/kommuner/<kod>.json) och kartlaggning (output/spec/kartlaggning_<kod>_2026-12-01.md): bilagefaltens exakta rubriker, vilka som kravs, sista knapp (eller null), byggstart, plattform, eldstadsfalt ja/nej. Inga generiska krav (larost 730: krav per kommun ur profilen). profil_kommuner() far behalla alla profiler; MATRIS ska tacka alla som returneras. Om en kommun inte kan kontrolleras for att en ritning inte genereras (0114 sektionsritning/gavelfasad): markera som kand lucka i MATRIS, inte PASS och inte tyst hoppad.
Nyckelord: MATRIS

## BMG - korning
Kor pilotkontrollen for alla profilkommuner (scripts/pilotklart.py --alla, lokalt, mock-mejl, inget mot produktion). Tabell i rapporten: kommun | PASS/FAIL/KAND LUCKA | orsak. FAIL ska forklaras (profil, kundguide eller MATRIS) men inte rattas utanfor tillatna filer - lagg forslag.
Nyckelord: PASS

## BMH - tester, commit
1. tests/test_pilotklart_fasB_746.py: MATRIS tacker alla profil_kommuner(); 0114 har kand lucka.
2. Riktat tests/*pilotklart*, sedan sviten EN gang: bash scripts/svit.sh 746; vanta med grep '^SVIT RESULTAT' /tmp/svit_746.log. Kanda instabila far koras om en gang med SVIT_FILER.
3. Bara gront: commit 'Ko 746: pilotkontrollen omfattar Fas B' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
