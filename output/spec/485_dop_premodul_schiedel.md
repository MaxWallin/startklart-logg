# Session 485 — Data: Premodul och Schiedel Permeter — hamta och spara skorstenarnas prestandadeklarationer (DoP) och gor en dry-run-lista mot skorstensregistret. Dagtid. INGEN skrivning till Neon (bara SELECT), ingen R2-uppladdning, ingen deploy. Max 2026-11-10 19:50: 'läs in och spara prestandadeklarationerna för premoduls skorstenar' (https://www.premodul.com/se/ladda-ner) och 'samma för scheidel' (https://www.schiedel.com/se/produkter/skorstenar/stalskorstenar/permeter?snippet-id=3608).

Las om den har filen efter varje kontextsammanfattning. Rapportera under WW, WX, WY, exakt de och inga andra.

## Regler
- All korning via bash scripts/k.sh. Hamtning bara fran de tva tillverkarnas egna sidor (och lankar dar till deras PDF:er). Respektera robots.txt; hogst 1 anrop/s; User-Agent som i befintliga hamtskript. Stang aldrig av TLS-verifiering. Ingen inloggning, inga formular.
- Spara PDF:er under output/dop/premodul/ och output/dop/schiedel/ med filnamn <tillverkare>_<modell>_<dop-nr>.pdf + sha256 i en manifest.csv. Inget committas av PDF:erna (output/ ar utanfor git); skript som skrivs committas under scripts/data/ eller laggs i output/.
- Neon: bara SELECT. data/regler rors inte. Bara nyaste DoP-utgavan per produkt (aldre utgavor listas men markeras 'ersatt').
- Uppgifter tas BARA ur DoP-PDF:en (inte ur produktsidor eller minne). Varje varde har kalla: fil + sida.

## WW — kartlaggning
Visa skorstensregistrets schema och nuvarande rader (SELECT: tillverkare, modell, innerdiameter, temperaturklass, en_standard, dop_nummer, material, ytterdiameter, status, kalla) och hur DoP-filer for eldstader lagras i dag (dop_file_url, R2-nyckel, admin_dop-flodet) — las docs/ref om produktregistret och migrations/. Kartlagg de tva sidorna: vilka skorstensprodukter/DoP finns (lista namn + PDF-lank), hur manga.
Nyckelord: kartlaggning.

## WX — hamtning och utlasning
Hamta alla skorstens-DoP fran bada sidorna. Las ut per produkt/variant: tillverkare, modell/benamning, DoP-nummer, utgava/datum, EN-standard, temperaturklass(er) (T-klass, tryckklass, kondens W/D, korrosion V, sotbrand G + avstand till brännbart), innerdiameter(er), ytterdiameter, material (inner/ytter), isolering, CE/notified body. Flera diametrar i en DoP -> en rad per diameter. Osaker utlasning -> 'osaker' + orsak (ingen gissning). Skanna PDF:er utan textlager med OCR bara om verktyget redan finns; annars 'kraver OCR'.
Nyckelord: hamtning.

## WY — dry-run-lista, avslut
output/dop/dryrun_485.csv + .md: en rad per foreslagen registerrad: atgard (ny / uppdatera falt X / oforandrad / konflikt), alla falt, kalla (fil+sida), sha256. Jamfor mot befintliga rader (premodul 150 m.fl.): skillnader listas falt for falt. Sammanfattning: antal nya, uppdaterade, konflikter, osakra. Inget skrivs till Neon — det kraver Max Godkanns pa listan (nasta session).
Commit av ev. skript + STATUS.md i SAMMA commit ('## Session 485 (2026-11-10) — DoP Premodul och Schiedel (dry-run)' overst, 'Senast uppdaterad: 2026-11-10 (session 485)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 485 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/485/rapport.md. Skriv ordet granska.
Nyckelord: granska.
