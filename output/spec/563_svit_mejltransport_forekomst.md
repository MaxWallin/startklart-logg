# 563 — Svit gron igen efter 555/559b: MEJL_TRANSPORT=mock i hela sviten + kand regelforekomst. Ingen deploy.

Bakgrund: deploy 561b STOPP i AJC (output/korningar/561b/rapport.md): (1) 26 aldre mejltester far 503 'Mejlutskick ar inte konfigurerat' eftersom 555-vakten (startklart/routes/mejl.py:174) kraver MEJL_TRANSPORT och svit.sh fas A inte satter den; (2) test_regelgaranti_434::test_sparr1_inga_okanda_regelforekomster: startklart/generators/fasadritning.py:1704 'NVI-hojd kan inte beraknas for utanpaliggande ...' (559b) saknas i data/regler/_sparrar/kanda_forekomster.json. Max 2026-11-18 ca 20:05: 'Godkanns' (Regelandring godkand: _kanda_forekomster).

## AJM — svit.sh
- scripts/svit.sh: exportera MEJL_TRANSPORT=mock for HELA sviten (fas A pytest-processen och fas B-servern), om den inte redan ar satt till mock. Ar MEJL_TRANSPORT satt till rest eller smtp i miljon: SVIT STOPP med tydlig rad (sviten far aldrig kora med riktig transport). Skriv 'SVIT MEJL_TRANSPORT=mock' i svitloggen.
- Inga testfiler andras.

## AJN — kand forekomst
- Lagg in fasadritning.py:1704-forekomsten i data/regler/_sparrar/kanda_forekomster.json pa samma satt som befintliga poster (samma falt/format; las filen och test_regelgaranti_434 forst). Ingen annan andring i data/regler.

## AJO — kontroll
- Kor med samma miljo som svit.sh fas A satter (MEJL_TRANSPORT=mock, lokal server som fas A): tests/test_mejl_g4.py tests/test_mejl_d4.py tests/test_regelgaranti_434.py tests/test_sparr_saknad_m2m3.py tests/test_mejl_h5.py tests/test_nedladdningslank_194.py tests/test_mejl_text_plain.py tests/test_mejl_vakt_555.py: 0 failed.
- Med server KUNDFLODE=1 MEJL_TRANSPORT=mock (vack_neon.py forst): tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_skorsten_nock_475.py: 0 failed (475 far ga gron pa andra forsoket, redovisa).
- HELA SVITEN KORS INTE (den kors i deploy 561c).
- Commit och push pa main. Rapport output/korningar/563/rapport.md. Sista raden i rapporten exakt 'SAMLAT: OK' om AJM-AJO ar OK, annars 'SAMLAT: STOPP'.
