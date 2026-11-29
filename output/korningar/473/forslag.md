Nar skorsten-registret far auto-attach av DoP (specs `dop_file_url`),
komplettera `startklart/routes/eldstad.py` med samma `_storage.get`-logik
som eldstaden; UI-sidan ar redan foreberedd via `mod.dop_file_url`-testet
i `_skToggleDop(!mod.dop_file_url)`.
I 'Min modell finns inte'-laget visas idag DoP + manuella falten, men
CE-markt + Material + Ytter + Max-temp ar fortfarande dolda via
`_eldKundflodeDoljSkorstenExtra`. Overvag en liten hint 'Vi fragar bara
om det vi maste ha' sa kunden inte oroar sig for att nagot saknas.
