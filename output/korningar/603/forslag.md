Nasta session: stada `if False:`-blocken i tests/test_etjanst.py (rad 256) och tests/test_karta_byggnader_255.py (rad 74, 84). Lagg filerna pa raden Tillatna testandringar, eller inkludera dem i en 603b-aterkoppling.
`_logga_testandring` loggar nu aven nar endast assert-arg andras (samma assert med oforandrad logik). Vill du strama at till "faktiskt borttagen/tillkommen"? I sa fall: jamfor `old_as`/`new_as` och logga bara icke-overlappande.
`_hitta_rad` utgar fran forsta icke-tomma rad i old_string. Fel om filen har flera identiska rader (t.ex. flera `assert resp.status_code == 200`). Overvag att skicka med radnumret fran Edit-promptens kontext istallet.
SAMLAT: OK
