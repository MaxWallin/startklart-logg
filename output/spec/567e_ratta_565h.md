# 567e — Ratta 10 fel som deploy 565h hittade. Bara main, ingen deploy.

Deploy 565h (output/korningar/565h/rapport.md) STOPP i AMP: en svit, passed 3975, failed 12; omkorning 10 failed (+ test_etiketter_overlapp_362 x2). Inget mot servern. Orsak: 567-serien korde inte alla berorda testfiler. Claude har granskat felen 2026-11-19 19:35:

A. Cacheversion: tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit. Bumpa ?v= i static/index.html till 20261119a (eller nasta lediga) enligt hur tidigare sessioner gjort.

B. Gamla hojdreglaget (borttaget i 567b, Max beslut 14:35 'ta bort allt gammalt'): tests/test_hojdreglage_449.py (test_a_ny_skorsten_har_range_med_min_max_step_utan_startvarde, test_a_ny_textfalt_utan_startvarde, test_a_playwright_textfalt_synkar_med_range), tests/test_fasad_siffror_178.py::test_inputmode_bevarat, tests/test_fasad_steg2.py::test_formulret_skickar_de_fem_falten, tests/test_e2e_prod_194.py::test_justera_klickas_fore_falten. Kontrollera att varje fel BARA beror pa det borttagna faltet eld-skorsten-over-nock (redovisa). Da: radera testfall som bara provar det faltet; skriv om testfall som provar flera falt sa att det borttagna faltet inte langre forvantas (t.ex. 'fem falten' -> de kvarvarande). Beror ett fel pa nagot annat: ratta koden.

C. Ritning valmat tak: tests/test_rattning_411.py::test_inga_overlappande_textrutor[valmat_valmning-bas_fx4] ('Takfot 2,75 m' krockar med 'Rökkanal (invändig, schematisk)') -> ratta etikettplaceringen i koden, andra inte testet. tests/test_rattning_411.py::test_valmat_valmning_skorsten_pa_takbel (assert topp 4,27 > nock 4,92): utred forst om NVI-berakningen ar ratt for valmat tak (vilket avstand till nock/valmningslinje anvands, vilket NVI-fall, vad kravet ar) och redovisa siffrorna. Ar NVI-berakningen ratt och testet bara forutsatter gamla regeln (topp over nock): andra forvantningen till NVI-kravet (+-0,05). Ar berakningen fel for valmat tak: ratta koden (i rules/nvi3000.skorsten_hojd) och behall testet.

D. tests/test_etiketter_overlapp_362.py (2 fel i sviten): kor isolerat, redovisa; faller de: ratta koden.

E. Regelsparren tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster (startklart/rules/nvi3000.py:120).
Max 2026-11-19 ca 19:40: 'Godkanns' (Regelandring godkand: _kanda_forekomster). Lagg in startklart/rules/nvi3000.py-forekomsten (och ev. andra NVI-forekomster som 567-serien flyttade, t.ex. rader som forsvann ur fasadritning.py) i data/regler/_sparrar/kanda_forekomster.json pa samma satt som befintliga poster (las filen och test_regelgaranti_434 forst). Poster for rader som inte langre finns far tas bort om testet kraver det. Ingen annan andring i data/regler. Regelns innehall (NVI 3000-varden) andras inte.

## AMY — A, B, E
- Gor A, B och E. Redovisa varje andrad rad (kod, test, json).

## AMZ — C och D
- Gor C (redovisa NVI-siffrorna for valmat-fallet och beslutet) och D.

## ANA — tester
- Kor ALLA dessa filer (lokal server som svit.sh fas A, MEJL_TRANSPORT=mock; Playwright-filerna med servern igang): tests/test_cacheversion_519.py tests/test_hojdreglage_449.py tests/test_fasad_siffror_178.py tests/test_fasad_steg2.py tests/test_e2e_prod_194.py tests/test_rattning_411.py tests/test_etiketter_overlapp_362.py tests/test_regelgaranti_434.py samt grupperna fran 567 AMA (tests/test_fasad*.py tests/test_planritning*.py tests/test_pil*.py tests/test_skorsten*.py tests/test_a_matt_562.py tests/test_nvi3000_407.py tests/test_genomforing_410.py tests/test_pdf_layout_370.py tests/test_innervagg*.py). Dessutom: grep -l i tests/ efter 'eld-skorsten-over-nock', 'skorsten_over_nock', 'hojdreglage', 'cacheversion' och kor varje traffad fil. Krav 0 failed, inga nya skip. HELA SVITEN KORS INTE.

## ANB — avslut
- Commit 'Ratta 10 fel fran deploy 565h (567e)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/567e/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
