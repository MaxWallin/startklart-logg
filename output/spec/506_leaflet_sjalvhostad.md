# Session 506 — Leaflet sjalvhostad i static/ i stallet for unpkg.com. Pa main. Ingen deploy (samlad deploy efter granskning, Max 2026-11-12 'Fasad + Leaflet' och 'Samla ihop grejer till en deploy').

Skal: sajten ska inte bero av unpkg.com (klicktest 492 foll pa det; backlog Max 2026-11-11). Kartplattorna och Lantmateriets flygbild berors inte. OpenStreetMap-bakgrunden (static/js/map.js) andras inte i denna session (Max: avvakta).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAE, AAF, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. Inga beteendeandringar i kartan; samma Leaflet-version som idag (exakt), inga plugins byts.
- Hamtning: bara GET fran unpkg.com av exakt de filer sidorna laddar idag (js, css, bilder som css:en refererar till, t.ex. images/marker-icon.png, layers.png). Kontrollera SRI/integrity om sidorna har det; sha256 per fil i rapporten. Licensfilen (LICENSE) med.
- Tillatna testandringar: inga befintliga; ny fil tests/test_leaflet_lokal_506.py. Befintliga tester som mockar unpkg via page.route far ligga kvar oforandrade.
- Nya kataloger som produktionen laser ska med i Docker-bilden (test_dockerbild_422 ska omfatta dem).

## AAE — andring och test
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). grep -rn 'unpkg' i static/, templates/, startklart/ — lista alla traffar (fil:rad). Ladda ner filerna till static/vendor/leaflet/<version>/. Byt alla referenser i HTML/JS till /static/vendor/leaflet/<version>/... . Ta bort integrity/crossorigin bara om de inte langre behovs for samma origin (redovisa). CSP- eller CORS-regler som namner unpkg: redovisa, andra inte (Max beslutar).
Nytt test: (a) ingen fil i static/ eller templates/ innehaller 'unpkg.com'; (b) filerna finns och sha256 stammer med en manifestfil static/vendor/leaflet/<version>/SHA256SUMS; (c) Playwright: eldstadsflodets steg 1 laddar kartan med alla anrop till unpkg.com blockerade (page.route -> abort) och utan konsolfel om L saknas. Kor test_frontend_kontrakt, test_dockerbild_422, alla tester som klickar #eld-btn-sok (grep), rivningsflodets karttester och test_docs_storlek. 0 failed, inga nya skipped.
Nyckelord: vendor.

## AAF — avslut
STATUS.md '## Session 506 (2026-11-12) — Leaflet sjalvhostad' overst, 'Senast uppdaterad: 2026-11-12 (session 506)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 506 --bas <HEAD fran AAE, 40 tecken> sist; rapporten aven till output/korningar/506/rapport.md. Skriv ordet granska.
Nyckelord: granska.
