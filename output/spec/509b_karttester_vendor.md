# Session 509b — Karttesterna efter Leaflet-bytet (506): blockera /static/vendor/leaflet/ i testerna sa att deras window.L-mock inte skrivs over. Pa main. Ingen deploy. Max 2026-11-12 (Godkänns, teständring).

Fynd i 509 (output/korningar/509/rapport.md): test_byggval_272::test_kartan_har_polygoner_pa_iphone_390 och test_karta_byggnader_255::test_karta_byggnader_antal_och_farger faller 3/3 pa 515aed6 och gar 3/3 grona pa 25be524. Orsak: testerna lagger window.L = mock via add_init_script; fore 506 laddades leaflet.js fran unpkg (blockerad/mockad i testmiljon), nu fran /static/vendor/leaflet/1.9.4/leaflet.js som skriver over mocken. Produkten ar oforandrad och korrekt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAX, AAY, exakt de och inga andra.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash. Ingen kod i static/ eller startklart/ andras.
- Tillatna testandringar: tests/test_byggval_272.py, tests/test_karta_byggnader_255.py, tests/test_etiketter_overlapp_362.py — BARA tillagg av page.route('**/static/vendor/leaflet/**', ...) som abort (eller fulfill med tom js) bredvid befintlig blockering/mock, i de tester som har window.L-mock. Inga forvantningar, timeouts eller asserts andras. test_etiketter_overlapp_362 rors bara om den har window.L-mock (grep, redovisa).

## AAX — andring och test
git switch main, git pull --ff-only, HEAD = origin/main (054063f eller senare, 40 tecken). grep -n "add_init_script\|window.L\|unpkg\|route(" i de tre filerna och redovisa. Gor andringen. Kor var och en av de tre testen 3 ganger (standardserver), tests/test_leaflet_lokal_506.py, test_frontend_kontrakt, test_docs_storlek. Tabell test x utfall. 0 failed for 272 och 255 (3/3). 362: redovisa (instabil aven fore 506).
Nyckelord: vendor.

## AAY — avslut
STATUS.md '## Session 509b (2026-11-12) — Karttester och vendor-Leaflet' overst, 'Senast uppdaterad: 2026-11-12 (session 509b)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 509b --bas <HEAD fran AAX, 40 tecken> sist; rapporten aven till output/korningar/509b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
