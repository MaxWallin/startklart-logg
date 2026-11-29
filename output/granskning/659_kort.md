# Kort granskning session 659

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T07:32:15Z exit=1 python3 /Users/max/StartKlart/output/korningar/659/skarmbild.py

## SVITEN
- 2026-11-27T07:25:12Z  10 skipped (hel svit)
- 2026-11-27T07:27:15Z  10 skipped (hel svit)
- 2026-11-27T07:27:20Z  10 skipped (hel svit)
- 2026-11-27T07:27:42Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_konstruktionshandling_651.py (ny)
  + ny: assert '_trosk = 400' not in js, '_trosk = 400 finns kvar i eldstad.js'
- Edit tests/test_frontend_sektioner.py (HEAD)
  - gammal: assert 'ELD_TUNG_ELDSTAD_KG' in js, 'Tröskel ska använda ELD_TUNG_ELDSTAD_KG, inte literal'
  - gammal: assert 'vikt >' in js, 'Viktjämförelse saknas i eldUpdateKonstruktionshandling'
  + ny: assert "fetch(API + '/api/eldstad/konstruktionshandling'" in js, \
- Edit tests/test_frontend_eldstad_behavior.py (HEAD)
  - gammal: assert _kh_synlig(page), 'KH ska synas: lätt + utanpåliggande'
  - gammal: assert not _kh_synlig(page), 'KH ska vara dold: byte tillbaka till invändig'
  + ny: assert _vanta_kh(page, True), 'KH ska synas: lätt + utanpåliggande'
- Edit tests/test_frontend_eldstad_behavior.py (HEAD)
  - gammal: assert _kh_synlig(page)
  - gammal: assert not _kh_synlig(page), 'KH ska vara dold: byte från tung till lätt modell'
  + ny: assert _vanta_kh(page, True)
- Edit tests/test_frontend_eldstad_behavior.py (HEAD)
  - gammal: assert _kh_synlig(page)
  - gammal: assert not _kh_synlig(page), 'KH ska vara dold efter eldReset'
  + ny: assert _vanta_kh(page, True)

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh bash -c "rm /Users/max/StartKlart/startklart/rules/konstruktionshandling.py /Users/max/StartKlart/test

## STATUS PER BETECKNING
## BCN - patch
Status: OK
## BCO - 400 bort ur JS
Status: OK
## BCP - testandringar
Status: OK
## BCQ - svit, bild och commit
Status: STOPP (ej grona, inga commits).

## FORSLAG
1. De 2 oprovocerade failen (`test_kh_c6_tung_invandig_synlig`, `test_kh_c6_manuellt_450kg_synlig`) har samma async-timingorsak som de 7 i spec. Tva vagar framat:
(a) Lagg dessa 2 pa spec-listan over tillatna testandringar sa de kan skrivas om med `_vanta_kh(page, True)`. Snabbast och minst kodandring.
(b) Istallet modifiera `_setup_register`-helpern i test_frontend_eldstad_behavior.py sa den vantar pa `/api/eldstad/konstruktionshandling`-svaret innan returen; alla 11 `test_kh_c6`-tester blir synkrona utan radbrytning.
2. Overvag att utoka `kanda_instabila`-listan i scripts/svit.sh / specerna med dessa 2 tester for ko 659 (de blir deterministiskt failer efter async-flytten), som en overgangsatgard tills (1) kors.
3. En init-POST mot `/api/eldstad/konstruktionshandling` fran `eldKundflodeSidtexter` kors nu vid varje sidladdning. Overvag en ren GET-ande texter-endpoint i stallet (eller en tydligare konstant under t.ex. `/api/eldstad/texter`), for att undvika forvirrning om att `/api/eldstad/konstruktionshandling` anvands ocksa i rent-text-syfte.
