# 559b — Skorstenshojd: rester efter 559 (inga nock + 1,0 kvar). Ingen deploy.

Bakgrund: 559 KLAR main 4419cd9 (granskad av Claude 2026-11-18 13:05): forval i HTML/JS borttaget, sparrtest tests/test_skorsten_hojd_559.py, Lahall-bilden visar topp 4,32 m (1,20 over taktackning, fall 2) — ratt. Max 2026-11-18: 'Se till att det inte hander igen.' Restpunkter ur output/korningar/559/forslag.md:

## AIU — utanpaliggande-grenen
- startklart/generators/fasadritning.py:1694-1695 satter skorsten_over_nock_m = 1.0 nar vardet saknas for utanpaliggande rokkanal. Byt till samma NVI-berakning som invandig (_berakna_nvi_info / beslutstradet, ingen egen kopia av regeln). Gar NVI inte att berakna (data saknas): ValueError med tydligt meddelande i stallet for tyst 1,0.
- Utoka sparrtestet: kallkodssparr i startklart/generators/ och startklart/rules/ efter tilldelning skorsten_over_nock_m = 1.0 (och 1) ger 0 traffar; utanpaliggande-fall utan varde ger NVI-hojd.

## AIV — frontend-fallback
- static/js/eldstad.js ca rad 2459 (eldFasadVisaJustera): nar so.value ar tom anvands _eldFasadNvi.hojd (= nvi_min_over_taktackning_m) som over_nock — fel enhet. Anvand senaste meta.skorsten_over_nock_m fran forhandsvisningen; finns inget, visa reglaget utan varde och skicka inget skorsten_over_nock_m.
- Om ?v= i index.html anvands for cache: hoj till 20261118a.

## AIW — testrader
- tests/test_hojdreglage_449.py:98-99: assert start['ny_t'] == '1,0' -> == ''; raden float(start['ny_r']) == 1.0 tas bort (range utan value ger webblasarens mittvarde).
- tests/test_tak_fyllning_556.py _lahall_d/_simple_d (rad 36-50): skorsten_over_nock_m=1.0 -> None, sa testbilderna ritas med NVI-hojd. Justera bara forvantningar som foljer av det.
- Ovriga testfiler: grep tests/ efter skorsten_over_nock_m=1.0 / '1,0' som forval; lista alla traffar i rapporten men andra bara dem dar 1,0 star for forval (inte dar testet medvetet provar ett anvandarval).

## AIX — tester och avslut
- Kor test_skorsten_hojd_559 + samma 36 filer som 559 (lista i output/korningar/559/rapport.md AIS) + test_hojdreglage_449 med server (KUNDFLODE=1, MEJL_TRANSPORT=mock, vack_neon.py forst). HELA SVITEN KORS INTE.
- Commit och push pa main. Rapport output/korningar/559b/rapport.md med andrade rader fore/efter.
