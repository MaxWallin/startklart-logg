# Stavfel - session 164

## Rättade

| Fil | Rad | Fel | Rättning |
|-----|-----|-----|----------|
| static/index.html | 54 | "situationsplan for din rivningsansokan" | "situationsplan för din rivningsansökan" |
| static/index.html | 481 | "Fri stående kamin" | "Fristående kamin" |
| static/js/eldstad.js | 948 | "Fyll i vägghojd." | "Fyll i vägghöjd." |
| static/js/eldstad.js | 981 | "overvåning" (saknar ö) | "övervåning" |
| static/js/eldstad.js | 1945, 1958 | "— Välj vrumärke —" | "— Välj varumärke —" |
| static/js/ui.js | 69 | "Forrad, garage" | "Förråd, garage" |
| static/js/ui.js | 71 | "Kraver bygglov" | "Kräver bygglov" |
| static/js/ui.js | 72 | "Bygga till eller andra" | "Bygga till eller ändra" |
| static/js/ui.js | 78 | "Andra fasad" | "Ändra fasad" |
| static/js/ui.js | 101 | "Parkering / hardgora mark" | "Parkering / hårdgöra mark" |
| startklart/generators/fasadritning.py | 81 | "Vägghojd ska vara mellan 2,0 och 8,0 m" | "Vägghöjd ska vara mellan 2,0 och 8,0 m" |
| startklart/generators/fasadritning.py | 88 | "Nockhöjd ska vara större än vägghojd" | "Nockhöjd ska vara större än vägghöjd" |
| startklart/routes/eldstad.py | 175 | "vagghojd_m: vägghojd ska vara 2,0-8,0 m" | "vagghojd_m: vägghöjd ska vara 2,0-8,0 m" |
| startklart/routes/eldstad.py | 190 | "nockhojd_m: måste vara större än vägghojd" | "nockhojd_m: måste vara större än vägghöjd" |
| startklart/generators/teknisk_beskrivning.py | 51 | "Oförbrannbart fasadmaterial" | "Oförbrännbart fasadmaterial" |
| startklart/generators/kontrollplan_rivning.py | 42 | "tillståndspliktig transportor" | "tillståndspliktig transportör" |

## Osäkert

| Fil | Rad | Fel | Kommentar |
|-----|-----|-----|-----------|
| static/js/rivning.js | 27-90 | Många ASCII-strängar utan unicode-escapes ("Soker", "Sok fastighet", "Ingen ansokan kravs", "Rivningslov kravs", "Rivningsanmalan", "Handlaggingstid", m.fl.) | Rivningsflöde — separat kundflöde från eldstad. Lämnas för egen session. |
| static/js/attefall.js | 18-105 | Många ASCII-strängar utan unicode-escapes ("Soker", "Sok fastighet", "Regler overskrids", "Godkand med noteringar", "Fasad soder", "Fasad oster", "Fasad vaster", m.fl.) | Attefall-flöde — separat kundflöde från eldstad. Lämnas för egen session. |
| startklart/generators/rivningsplan.py | 73 | "Bly (målning, rr)" — "rr" otydligt | Troligen förkortning för "rör". Oklart. |
| startklart/generators/rivningsplan.py | 180 | "ursprungligt skälläge" | Ej svenskt ord. Troligen "skick" men osäkert. |
| startklart/generators/kundguide_layout.py | — | Inga uppenbara stavfel hittades vid genomgång | Enligt CLAUDE.md: filen ändras inte av Claude Code — ändringar görs i chatten och kopieras in med cp. |

## Tester som jämför exakt med gammal felstavad text

Inga sådana tester identifierade.
