# Lantmäteriets API:er, GeoPackage, ortofoto och koordinatsystem

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Overpass borttaget (session 100)

`find_vagar_osm` och Overpass-fallback i `startklart/api/lantmateriet.py` och `startklart/deps.py` \u00e4r borttagna. Situationsplanen ritas enbart med v\u00e4gdata fr\u00e5n Lantm\u00e4teriet; saknas v\u00e4gar lokalt skrivs `[situationsplan] inga vagsegment att rita` och kartan renderas utan v\u00e4gar. NVDB (Trafikverket) \u00e4r framtida alternativ om v\u00e4gar beh\u00f6vs. OpenStreetMap/Overpass f\u00e5r inte anv\u00e4ndas i produkten.

## Lantmäteriet API

**Auth:** OAuth2 client credentials
- Token-endpoint: `POST https://apimanager.lantmateriet.se/oauth2/token`
- Credentials i `.env` som `LM_CLIENT_ID` och `LM_CLIENT_SECRET`

**Token-hantering** (`startklart/api/__init__.py`, session 105): `TokenManager.get_token` cachar tokenet och fornyar nar `time.time() >= expires_at - 60` dar `expires_at = time.time() + expires_in` ur svaret (ingen fast livslangd). `invalidate()` kastar cachen och loggar `[token] invaliderad orsak=<x>`; `get_token()` loggar `[token] fornyad orsak=<x> expires_in=<n>`. Pa 401:
- `_get` (STAC och liknande JSON-anrop) retriar en gang efter `invalidate('http_401')`.
- `_get_bytes` (dl1-nedladdning) hade redan 401-retry sedan tidigare.
- `read_ortofoto` (`startklart/api/lantmateriet.py`) fangar `RasterioIOError` som innehaller `401`, kallar `token_manager.invalidate('gdal_401')` och gor om `rasterio.open` en gang. En andra 401 propageras. `_clear_vsicurl_cache` ar borttaget (session 108).

**Token-aterkallelse** (bekraftat session 106 med `scripts/diagnos_lm_aterkallelse.py` lokalt och i containern): token-tjansten ger en ny token vid varje hamtning. Nar en ny token hamtas blir den forra ogiltig efter en kort grace-period (lokalt ~30 s, i containern ~2 min). Konsekvens: om en annan process (t.ex. en lokal diagnos eller en annan servercontainer) hamtar en ny token med samma `LM_CLIENT_ID`, blir serverprocessens sparade token ogiltig. Ratningen ovan tacker fallet: pa 401 hamtas ny token och anropet gors om en gang. Diagnosen i W2/W4 (session 106) visade: lokal token A gav 206 before token B, 206 direkt efter B, 401 efter 30 s. I prod-containern: 206 direkt, 206 efter 30 s, 401 efter 120 s.

**Scope per process** (session 107, `scripts/diagnos_lm_scope.py` lokalt): `TokenManager` skickar `scope=device_<id>` dar id ar de tolv forsta tecknen i `sha256(gethostname() + ':' + pid)`. Y3 lokalt visade att token A (`scope=device_b6prbw6n`, svar-scope `default device_b6prbw6n`) ger 206/206/200 for flygbild / fastighetsindelning / stac-bild direkt, efter 60 s och efter 180 s, aven nar en token B (annat scope) och en token C (utan scope) hamtats emellan. Loggraden `[token] fornyad` har nu scope med. Y4 lokalt (`scripts/diagnos_flygbild_401.py`): produktens `fetch_ortofoto` hamtade bade LAHALL 12:9 och MARUM 8:32 i samma process efter att en annan process hade hamtat en ny token med samma scope — ingen 401 inom 300 s, 401-vagen i `read_ortofoto` triggades alltsa inte. Session 106 STEG7-paradoxen (rasterio med A OK efter 120 s medan Range gav 401): vsicurl halls uppkopplingen oppen inom samma rasterio-handle och berors inte av Range-401.

**STAC:** Tre separata endpoints (INTE en gemensam `/stac/v1`):
- `https://api.lantmateriet.se/stac-vektor/v1`
- `https://api.lantmateriet.se/stac-bild/v1`
- `https://api.lantmateriet.se/stac-hojd/v1`
- bbox MÅSTE vara WGS84 (EPSG:4326), inte SWEREF

**dl1-nedladdning** (GeoPackages):
- Fastighetsindelning: `https://dl1.lantmateriet.se/fastighet/fastighetsindelning_kn{kod}.zip`
- Byggnader: `https://dl1.lantmateriet.se/byggnadsverk/byggnad_kn{kod}.zip`
- Topografi: `https://dl1.lantmateriet.se/topografi50/topografi50_kn{kod}.zip`
- Auth: Bearer-token i header
- Kommunkod zero-paddad till 4 siffror

**Kända scope-begränsningar (HTTP 403):**
- OGC Features `/items` — använd dl1 istället
- Markhöjd Direkt — använd STAC-hojd COG istället
- FRL-skyddade API:er (Registerbeteckning Direkt, Belägenhetsadress Direkt, Byggnad Direkt) — kräver organisationsprenumeration

## GeoPackage-data

**Fastighetsindelning** — layers:
- `registerenhetsomradesyta` (polygoner med beteckning)
- `granspunkt`
- `registerenhetsomradesgrans`
- `traktyta`

**Byggnad** — layer:
- `byggnad` med kolumner `objekttyp`, `andamal1`–`andamal5`, `geometry`

**Viktigt:**
- Beteckning i separata kolumner: `trakt`, `block`, `enhet` (INGEN kombinerad kolumn)
- Geometrier är `MultiPolygon` — använd `_to_poly()` helper som väljer största polygon via `.geoms`
- Area inte lagrad som attribut — beräkna med `geom.area` vid runtime
- Layers utan `geometry_type` måste skippas (annars parse error)
- Koordinater i EPSG:3006 (SWEREF99TM)
- Svensk tecken-matchning: exakt Unicode först, sedan ASCII-fallback (å/ä/ö → a/a/o)

## Ortofoto-pipeline

Session 108: urvalet av en bildruta ar borta — kartans utsnitt bestams av fastigheten (`kartram_bounds`) och alla rutor som skar utsnittet fogas ihop. `find_ortofoto_tiles(bbox_wgs84)` STAC-soker och deduparar per WGS84-bbox (behaller nyaste `datetime` per bbox). `read_ortofoto_mosaic(tiles, bounds_sweref)` grupperar per ar, oppnar varje ruta via `/vsicurl/`, klipper mot kartram och summerar `shapely`-union; stoppar nar tackningen nar 0,999, fogar ihop med `rasterio.merge.merge(method='first')` sa senaste aret vinner och aldre fyller hal. Loggraden `[ortofoto] rutor=N tackning=X.XX` ersatter tidigare `ortofoto=ja`. Saknas bild for en del av utsnittet fylls pixlarna med vitt (session 109).

**Session 109: sokrutan raknas fran kartans fyra horn.** Tidigare `bounds_sweref_to_wgs84` transformerade bara SW- och NE-hornen, vilket missade SE-hornet nar SWEREF 99 TM-natet lutar mot latitudlinjerna ost om 15 grader. For MARUM 8:32 blev kartrams sydvastra lat 59.83629 men sydostra 59.83612. Rutan `o66375_7250_25_mr25.tif` (bbox 19.01299, 59.81252, 19.06017, 59.83628) foll utanfor sokrutan 59.83629 och togs inte med. `bounds_sweref_to_wgs84_fyra_horn(minx, miny, maxx, maxy, marginal=0.0005)` i `startklart/utils/coordinates.py` transformerar alla fyra horn, tar bbox av dem och lagger pa 0,0005 grader at alla hall. `fetch_ortofoto` anvander den. A2-diagnosen med sokruta over alla fyra horn: `o66375_7250_25_mr25.tif` finns bland traffarna (bbox 19.01299, 59.81252, 19.06017, 59.83628). Z2 efter: LAHALL 12:9 rutor=1 tackning=1.0000, MARUM 8:32 rutor=4 tackning=1.0000, HACKSTA 1:14 rutor=1 tackning=1.0000, MARGRETELUND 13:4 rutor=1 tackning=1.0000.

Fore `rasterio.open` provas token med ett litet `Range: bytes=0-15`-anrop (`_pre_validate_token`) som invaliderar och fornyar vid 401, sa att GDAL inte cachar ett 401-svar. Miljovariabler sattas som forut:
- `GDAL_HTTP_HEADERS = 'Authorization: Bearer {token}'`
- `GDAL_DISABLE_READDIR_ON_OPEN = 'EMPTY_DIR'`
- `CPL_VSIL_CURL_ALLOWED_EXTENSIONS = '.tif'`
- `GDAL_HTTP_UNSAFESSL = 'YES'`
- `CURL_CA_BUNDLE = ''`

**Session 108 prov med ogiltig token** (`scripts/diagnos_flygbild_401.py`): STEG3 lagger in en strang som inte ar en giltig token i `TokenManager` med giltighetstid framat; STEG4 provar LAHALL 12:9 och HACKSTA 1:14. Utan `_pre_validate_token` gav `rasterio.merge` `RasterioIOError: Read failed. See previous exception for details.` (ingen `401` i meddelandet → retry triggades inte). Med forvalidering kom bada bilderna, loggen har `[token] invaliderad orsak=gdal_401` foljd av `[token] fornyad`.

## Koordinatsystem

- **Internt (Lantmäteriet, lagring):** SWEREF 99 TM (EPSG:3006)
- **Kartvisning, STAC-bbox:** WGS84 (EPSG:4326)
- **Transformering:** `pyproj.Transformer` i `startklart/utils/coordinates.py`
- **Princip:** Lagra SWEREF internt, transformera vid visning
