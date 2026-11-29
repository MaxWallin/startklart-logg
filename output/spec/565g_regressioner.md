# 565g — Ritningar: ratta 6 regressioner fran 565b-565d som deploy 565f hittade. Bara main, ingen deploy.

Deploy 565f (output/korningar/565f/rapport.md) STOPP i ALH: en enda svitkorning, passed 3969, failed 6, samma 6 pa omkorningen. Inget mot servern. 565-565d korde bara utvalda testfiler, sa dessa befintliga tester fangades inte:
- tests/test_fasadritning_tva_blad_501.py::test_501f_inga_textspans_korsas_av_linjer (lahall_sadeltak sida 2: linje korsar '27°')
- tests/test_fasadritning_tva_blad_501.py::test_501l_taklutningsbagen_vid_takfoten
- tests/test_fasadritning_tva_blad_501.py::test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad
- tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060
- tests/test_pil_etikett_531.py::test_528b_rg0_framfor_065
- tests/test_pil_etikett_531.py::test_528b_rg0_framfor_080

Max beslut som galler (2026-11-19): vinkeln vid en takfot med referenslinje utanfor byggnaden (565c, fallback langs takfallet), eldstad pa golvet med A-matt i mattkedja under mark (565), planritningens lagespilar raka med mattexter utanfor byggnaden (565b/565c), skorstensetiketten fri (565d). Dessa far INTE tas tillbaka.

## ALM — orsak per test
- For vart och ett av de 6: kor det isolerat, las testets krav (fil:rad) och redovisa i en rad: vilken 565-commit som orsakade felet och om testets krav ar en allman kvalitetsregel (t.ex. ingen linje korsar text) eller en gammal placering som Max beslut ovan ersatter.

## ALN — ratta i koden
- Allmanna kvalitetsregler (ingen linje korsar text, etikett narmast sin egen pil osv.): ratta generatorn (fasadritning.py / planritning_inomhus.py), andra INTE testet. Exempel: vinkeltexten '27°' och referenslinjen/bagen far inte korsa nagon text eller mattlinje; valj annan takfot eller fallback enligt 565c-regeln om de krockar.
- Endast om ett test kraver en gammal placering som Max beslut ovan ersatter (troligen test_501l: bagen inne i takfaltet vid takfoten): far DET testets forvantning andras till den nya regeln (bage vid takfot, utanfor byggnaden eller fallback langs takfallet). Redovisa varje andrad rad och skalet. Inga andra testandringar.

## ALO — tester, bilder, avslut
- Kor ALLA testfiler som ror ritningarna (en pytest-korning per grupp, inte hela sviten): tests/test_fasad*.py tests/test_planritning*.py tests/test_pil*.py tests/test_a_matt_562.py tests/test_skorsten*.py tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py tests/test_innervagg*.py tests/test_genomforing_410.py tests/test_nvi3000_407.py. Krav: 0 failed. Redovisa antal per grupp. HELA SVITEN KORS INTE (scripts/svit.sh forbjuden).
- Bilder ur riktiga generate-flodets zip, 150 dpi, till output/korningar/565g/bilder/: samma tre Lahall-fall som 565d (F-01, F-02, planritning) + lahall_sadeltak utan genomforing; sammanfattning.json.
- Commit 'Ritningar: ratta regressioner fran 565-serien (565g)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565g/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
