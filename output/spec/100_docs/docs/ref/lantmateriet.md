# Lantmäteriets API:er, GeoPackage, ortofoto och koordinatsystem

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Lantmäteriet API

**Auth:** OAuth2 client credentials
- Token-endpoint: `POST https://apimanager.lantmateriet.se/oauth2/token`
- Credentials i `.env` som `LM_CLIENT_ID` och `LM_CLIENT_SECRET`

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

1. STAC-bild-sökning, filtrera på bbox (WGS84)
2. Välj senaste året med `.tif` asset
3. Prefixa COG-URL med `/vsicurl/`
4. Sätt miljövariabler FÖRE rasterio.open():
   - `GDAL_HTTP_HEADERS = 'Authorization: Bearer {token}'`
   - `GDAL_DISABLE_READDIR_ON_OPEN = 'EMPTY_DIR'`
   - `CPL_VSIL_CURL_ALLOWED_EXTENSIONS = '.tif'`
   - `GDAL_HTTP_UNSAFESSL = 'YES'`
   - `CURL_CA_BUNDLE = ''`
5. Läs med `rasterio.windows.from_bounds()` för relevant område

## Koordinatsystem

- **Internt (Lantmäteriet, lagring):** SWEREF 99 TM (EPSG:3006)
- **Kartvisning, STAC-bbox:** WGS84 (EPSG:4326)
- **Transformering:** `pyproj.Transformer` i `startklart/utils/coordinates.py`
- **Princip:** Lagra SWEREF internt, transformera vid visning
