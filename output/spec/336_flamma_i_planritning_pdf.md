# Session 336 — Planritningens PDF/PNG: flamma i eldstadssymbolen i stallet for 'E'. Dagtid pa main. Ingen deploy.

Max 2026-10-30 17:20 i chatten: 'Flamman' (fraga: ska aven planritningens PDF fa flamman i stallet for 'E', som kundflodet fick i 329). Kalla: startklart/generators/planritning_inomhus.py ca rad 107: ax.text(cx, cy, 'E', ...).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BY, BZ, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och startklart/generators/planritning_inomhus.py forst. All korning via bash scripts/k.sh. Ren ASCII i Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Inget befintligt test andras, tas bort eller skippas; kravs det (t.ex. ett test som letar efter 'E' i PDF-texten): STOPP efter BY, lista testet och raden. HELA SVITEN KORS INTE. Anvand aldrig ScheduleWakeup eller Monitor. Dod aldrig processer utanfor Playwrights egen Chromium. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## BY — andring
git switch main, git pull --ff-only, HEAD = origin/main (visa). Krav output/ko/335/KLAR (annars STOPP, bara BZ). Baslinje enligt CLAUDE.md. Lista forst med grep alla tester som laser planritningens text eller 'E' (tests/test_planritning*.py, test_placering_zoner_319.py, test_stavning_322.py m.fl.).
Ersatt texten 'E' med en flamma ritad som vektor (matplotlib Path/PathPatch) av samma tva SVG-paths som Eldstad-kortet (static/js/ui.js; strangarna finns i tests/test_eldstad_flamma_274.py), viewBox 24x24, skalad till ca 70 % av eldstadsrektangelns mindre sida, centrerad, vit fyllning pa den orange rektangeln (yttre path vit, inre path orange eller tvartom sa flamman syns), ingen text. Rotationen foljer inte flamman (den star alltid upprätt). PDF-texten far inte langre innehalla ett ensamt 'E' fran symbolen. Ovrigt pa ritningen oforandrat.
Nytt test tests/test_flamma_planritning_336.py: PDF-text (PyMuPDF) for 0117-likt fall saknar raden 'E'; axeln har minst en PathPatch med flammans antal hornpunkter; rendera PNG till output/e2e_336/planritning_flamma.png och en 4x-utsnitt runt eldstaden (planritning_flamma_zoom.png); oppna bada med Read och beskriv flamman. Berorda tester: test_flamma_planritning_336.py, test_planritning_rum_316.py, test_placering_zoner_319.py, test_stavning_322.py, test_ingen_fraga_vid_yttervagg_332.py, test_docs_storlek.py och ovriga tests/test_planritning*.py -q -rs. Mal 0 failed. Skriv BASLINJE.
Nyckelord: BASLINJE.

## BZ — avslut
STATUS.md: '## Session 336 (2026-10-30) — Flamma i planritningen' overst, 'Senast uppdaterad: 2026-10-30 (session 336)', under 20000 byte. Commit 'feat(session336): flamma i planritningens eldstadssymbol' + push main. spegla_docs.py. granska.py --session 336 --bas <HEAD vid start> sist; rapporten aven till output/korningar/336/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
