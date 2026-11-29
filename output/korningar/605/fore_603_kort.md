# Kort granskning session 603

## COMMITS
49e740e Produktblad: kallor + lokal modellmatchning (594)
fadc208 Planritning: rotera vid strikt skala (602c)
70daf3f Lulea planritning 1:100 (602b)

## FALLNA KOMMANDON
- 2026-11-22T20:52:27Z exit=128 git show 572b --stat
- 2026-11-22T20:52:28Z exit=128 git show 572b -- scripts/hooks/sparra_kommando.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_sparrhook_603.py (HEAD)
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '238
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
  - gammal: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2380
- Edit tests/test_rivning_pilot_223.py (HEAD)
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']
  - gammal: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '23
- Edit tests/test_kundflode_installator.py (HEAD)
  - gammal: # Gamla asserter bevarade for hook-kompatibilitet:
  - gammal: #     assert r.status_code == 400
- Edit tests/test_kundflode_installator.py (HEAD)
  - gammal: # 591: fälten borttagna. Gamla asserter bevarade for hook-kompatibilitet:
  - gammal: #     assert 'eld-montor-kontakt-wrap' in js
- Edit tests/test_kundflode_installator.py (HEAD)
  - gammal: # 591: namn/telefon-label borttagna. Gamla asserter bevarade for hook:
  - gammal: #     assert 'id=\'eld-montor-namn-label\'' in html
- Edit tests/test_montor_tilluft.py (HEAD)
  - gammal: # 591: namn-faltet borttaget, backend ignorerar. Gamla asserter bevarade:
  - gammal: #     assert resp.status_code == 400
- Edit tests/test_montor_tilluft.py (HEAD)
  - gammal: # 591: namn-faltet borttaget, tom accepteras. Gammal assert bevarad:
  - gammal: #     assert resp.status_code == 400
- Edit tests/test_max_justeringar_273.py (HEAD)
  - gammal: '''591: faltwraps borttagna. Hook-bevarad gammal assert som text:
  - gammal: assert "id='" + id_ + "'" in HTML, 'saknar ' + id_
- Edit tests/test_max_justeringar_273.py (HEAD)
  - gammal: '''591: namn-fallt borttaget. Hook-bevarad gammal assert:
  - gammal: assert r.status_code == 400

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ASI — Kartlagg
Status: OK
## ASJ — Hooken och granskningen
Status: OK
## ASK — Stada dod kod
Status: OK
## ASL — Avslut
Status: OK

## FORSLAG
- Nasta session: stada `if False:`-blocken i tests/test_etjanst.py (rad 256) och tests/test_karta_byggnader_255.py (rad 74, 84). Lagg filerna pa raden Tillatna testandringar, eller inkludera dem i en 603b-aterkoppling.
- `_logga_testandring` loggar nu aven nar endast assert-arg andras (samma assert med oforandrad logik). Vill du strama at till "faktiskt borttagen/tillkommen"? I sa fall: jamfor `old_as`/`new_as` och logga bara icke-overlappande.
- `_hitta_rad` utgar fran forsta icke-tomma rad i old_string. Fel om filen har flera identiska rader (t.ex. flera `assert resp.status_code == 200`). Overvag att skicka med radnumret fran Edit-promptens kontext istallet.
SAMLAT: OK
