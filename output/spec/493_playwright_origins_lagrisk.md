# Session 493 — Verktyg: Playwright MCP-origins for de adresser StartKlarts egna sidor laddar (unpkg.com m.fl.). Dagtid pa main. Ingen deploy, inget mot produktionen utover GET.

Max 2026-11-11 14:45: 'ja. lägg liknande lågrisk-adresser inom ditt beslutsmandat' (B-492). Bakgrund: 492 foll i steg 1 med 'Fel: L is not defined' — config/playwright_mcp.json saknar https://unpkg.com (Leaflet). Mandat (nu i output/ARBETSSATT.md): Claude far lagga till origins som StartKlarts egna sidor (startklart.ai, static/, templates) laddar resurser fran — CDN for bibliotek, typsnitt, kartplattor/flygbild, Lantmateriets publika API:er — bara for lasning i testwebblasaren. INTE: inloggning/BankID/IdP, kommunala e-tjanster, betalning, tredjepartssajter som sidorna inte laddar, wildcard-subdomaner, OpenStreetMap (far inte anvandas i produkten — hittas det: redovisa som fel, lagg inte till).

Las om den har filen efter varje kontextsammanfattning. Rapportera under YH, YI, YJ, exakt de och inga andra.

## Regler
- Las .claude/skills/playwright/SKILL.md och CLAUDE.md. All korning via bash scripts/k.sh. Bara config/playwright_origins_bas.txt, config/playwright_mcp.json (genererad av scripts/bygg_playwright_config.py), STATUS.md och docs. Ingen produktionskod, inga tester andras. Ingen testsvit. Inga mejl.
- Hemligheter skrivs aldrig ut (API-nycklar i URL:er maskas: visa bara origin).

## YH — inventering
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Lista alla externa origins som StartKlarts sidor laddar i webblasaren: grep i static/ (html, js, css) och startklart/ (templates, HTML-strangar, CSP-headers om sadana finns) efter 'https://' och '//' i src/href/url()/fetch/tile-mallar. Plus GET https://startklart.ai/ och https://startklart.ai/static/... (de html/js som laddas) och lista externa origins i svaren. Tabell: origin | var den laddas (fil:rad) | vad (bibliotek/typsnitt/karta/API) | redan i allowedOrigins (ja/nej) | lagrisk enligt mandatet (ja/nej + skal). OpenStreetMap-traffar: redovisa separat som fel i produkten (ratta inte).
Nyckelord: BASLINJE.

## YI — lagga till
Lagg till varje origin med lagrisk = ja som saknas, i config/playwright_origins_bas.txt under en ny rubrik '# StartKlarts egna sidors resurser (session 493, mandat Max 2026-11-11)' med en kallrad per origin (fil:rad). Aldrig wildcard. Kor python3 scripts/bygg_playwright_config.py; visa att config/playwright_mcp.json nu innehaller dem (grep). Lokal kontroll: python3 med playwright (Chromium, headless) oppnar https://startklart.ai/ med route-blockering av alla origins som INTE ar i allowedOrigins (simulerar MCP-listan) och kontrollerar att window.L ar definierat efter laddning (Leaflet) — inget klick forbi pilotrutan, ingen kod skrivs ut. Visa resultatet.
Nyckelord: unpkg.

## YJ — avslut
STATUS.md '## Session 493 (2026-11-11) — Playwright-origins for egna sidors resurser' overst, 'Senast uppdaterad: 2026-11-11 (session 493)', under 20000 byte; test_docs_storlek passerar. Commit + push main. spegla_docs.py. granska.py --session 493 --bas <HEAD fran YH, 40 tecken> sist; rapporten aven till output/korningar/493/rapport.md. Skriv ordet granska.
Nyckelord: granska.
