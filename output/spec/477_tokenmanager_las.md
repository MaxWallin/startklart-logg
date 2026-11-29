# Session 477 — Rattning efter 476: TokenManager tradsaker. Dagtid pa main. Ingen deploy. Fore eftermiddagens samlade deploy.

Bakgrund: 476 (main 94c7e56) kor generering i tradpool. TokenManager (startklart/api/__init__.py:19) saknar las. Kand Lantmateriet-egenskap (STATUS Kanda rester): en ny token for samma nyckel och scope gor den forra ogiltig. Tva tradar som fornyar samtidigt kan alltsa ogiltigforklara varandras token (401 -> ny fornyelse -> ...). Maste vara tatt fore deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VS, VT, VU, exakt de och inga andra.

## Regler
- Som output/spec/476_server_blockerar_ej.md ## Regler (las den). Inga anrop mot Lantmateriet i testerna (mocka token-endpointen). Scope per process (device_<sha256(host:pid)[:12]>) oforandrad.

## VS — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (94c7e56 eller senare, alla 40 tecken). Visa TokenManager: get/fornya/invalidera, var _pre_validate_token och 401-vagen anropar den (rader). Finns fler delade objekt som andras fran generator-tradar (globala dictar, moduler med tillstand, rasterio/GDAL-env, _clear-cache)? Lista. Skriv BASLINJE.
Nyckelord: BASLINJE.

## VT — rattning
threading.Lock i TokenManager: hamtning och fornyelse under laset; vid 401-invalidering fornyas bara om token fortfarande ar den som gav 401 (jamfor token-varde eller generation-raknare) — annars anvands den redan fornyade. Andra delade objekt fran VS som inte tal tradar: minsta las, redovisa. Inget annat beteende andras.
Nyckelord: Lock.

## VU — tester, avslut
Nytt tests/test_tokenmanager_tradar_477.py: 8 tradar hamtar token samtidigt fran tom cache -> exakt 1 anrop till (mockad) token-endpoint; 8 tradar rapporterar 401 for samma gamla token samtidigt -> exakt 1 fornyelse. Kor nya + test_samtidighet_476 + tester som ror TokenManager/ortofoto/flygbild (grep TokenManager, _pre_validate_token) + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Commit med STATUS.md i SAMMA commit ('## Session 477 (2026-11-10) — TokenManager tradsaker' overst, 'Senast uppdaterad: 2026-11-10 (session 477)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 477 --bas <HEAD fran VS, alla 40 tecken> sist; rapporten aven till output/korningar/477/rapport.md. Skriv ordet granska.
Nyckelord: granska.
