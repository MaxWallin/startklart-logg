# Session 147 — Radbrytning i fastighetstypens kort på mobil. Rättning inom godkänd riktning (Max godkände 145 + rättningen 2026-10-14 22:30).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under AM1–AM3, exakt de.

## Regler
- Läs CLAUDE.md och STATUS.md först. All körning via bash scripts/k.sh. Högst 60 rader per Write/Edit.
- Bara static/css/main.css och/eller static/index.html (korten under #eld-bygg-grid). Ingen fil under startklart/. Texterna i korten ändras inte (exakt 'Villa/småhus', 'Fritidshus', 'Flerbostadshus').
- Inget befintligt test ändras, tas bort eller skippas. Ingen deploy, inga mejl. Status OK bara när det prövats, exakt 'Status: OK'. En skärmbild är bevis först när du öppnat den med Read och beskrivit den. Commit och push utan fråga, avsluta utan frågor.

## Bakgrund
Session 145 gjorde fastighetstypen till tre kort. På 390 px bredd bryts 'Flerbostadshus' mitt i ordet ('Flerbostadsh' / 'us'), se output/e2e_145/steg2_390.png.

## AM1 — baslinje
Baslinje enligt CLAUDE.md. git log --oneline -3.

## AM2 — rättning
Inget ord i korten får brytas mitt i. Välj den enklaste lösningen som håller på 360 och 390 px: t.ex. mindre teckenstorlek i korten under 420 px, mindre inre marginal, word-break: normal och overflow-wrap: normal, eller hyphens: manual med mjukt bindestreck (&shy;) i 'Flerbostads&shy;hus'. Dator (1280 px) ska se ut som i output/e2e_145/steg2_1280.png.

## AM3 — prov, svit, dokument, avslut
Starta servern lokalt (KUNDFLODE=1). Skärmbilder av steg 2 för 0160 LAHÄLL 12:9 till output/e2e_147/: steg2_360.png, steg2_390.png, steg2_1280.png. Öppna alla tre med Read och beskriv korten. Skriv kortens textrader ur sidan (innerText per kort, mätt med Playwright) till output/e2e_147/kort_text.txt; varje kort ska ha sitt ord på en rad. Hela sviten. STATUS.md och CLAUDE.md enligt Dokumentregler. Commit 1 'fix(session147): radbrytning i fastighetstypens kort', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 147 --bas <HEAD före sessionen>. Skriv därefter rapporten.
