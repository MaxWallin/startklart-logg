# Kort granskning session 493

## COMMITS
46a94a3 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YH — inventering
Status: OK. Nyckelord: BASLINJE.
## YI — lagga till
Status: OK. Nyckelord: unpkg.
## YJ — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- OpenStreetMap-traffen i `static/js/map.js:336` ar redan kand rest i `STATUS.md` 'Kommande utveckling' (ska bytas mot Lantmateriets flygbild/webbkarta). Ingen atgard i denna session, men rapporteras formellt enligt YH som fel i produkten (mandatet forbjuder att lagga till den).
- Leaflet tappas bakom `unpkg.com` for `leaflet.css` + `leaflet.js`. Om MCP-listan nagon gang andras till en strangare whitelist kan versionsspecifika paths (`/leaflet@1.9.4/...`) inte lasas — om sadan lista infors behover en annan CDN eller lokal kopia av Leaflet overvagas. Ingen atgard nu, rapporteras bara.
