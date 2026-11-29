# Session 496b — Layoutrattning av 496 (fasadritningen, skorsten under nock). Dagtid pa main. Ingen deploy (deploy 497 efter granskning; Max har forhandsgodkant).

Claudes granskning av output/korningar/496/fall2.png (120 dpi): (1) den lodrata etiketten 'Skorstenen under nock 0,54 m (se not 1)' i gavelvyn (B) ar sa lang att den streckade hjalplinjen fran skorstenens fot korsar texten (linje genom bokstaverna 'Skorstenen'); (2) Not 1-texten bryts mellan tal och enhet ('3,66' / 'm'). Kant sedan tidigare: den streckade linjen korsar ocksa 'Skorstenens topp 4,38 m' i gavelvyn.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YS, YT, exakt de och inga andra.

## Regler
- Som output/spec/496_cc_klamp_not_under_nock.md ## Regler (las den). Texternas ordalydelse andras INTE (godkand av Max och regelexpert 496); bara placering, radbrytning och linjer.
- Tillatna testandringar: tests/test_not_under_nock_496.py (bara nya testfall). Ny testfil far laggas till: tests/test_not_layout_496b.py.

## YS — rattning
git switch main, git pull --ff-only, HEAD = origin/main (ab22cc1 eller senare, 40 tecken). startklart/generators/fasadritning.py: (1) ingen text i fasadritningen far korsas av en linje (streckad hjalplinje, mattlinje, takkontur) — flytta etiketten 'Skorstenen under nock ... (se not 1)' (och 'Skorstenens topp ...') sa att hela textens bbox ligger fri fran alla linjesegment, eller kapa den streckade linjen fore texten; samma i langsidesvyn (A). (2) Not 1: radbrytning aldrig mellan tal och enhet eller inne i 'NVI 3000' (hart mellanslag eller bryt pa ordgrupp). Nytt test tests/test_not_layout_496b.py: for fall 1, 2 och 3 (som 496) — ingen textspan i fasadritningens PDF skars av nagot ritat linjesegment (page.get_drawings() mot span-bbox, tolerans 0), ingen rad i textblocket borjar med 'm ' eller 'm)' eller slutar med ett tal foljt av radslut dar nasta rad borjar med enhet. Kor nya + tests/test_not_under_nock_496.py + tests/test_cc_samma_ui_pdf_496.py + test_skorsten_sida_484 + test_steg4_rader_414 + test_docs_storlek + ovriga testfiler som grep traffar pa 'Skorstenens topp' eller 'Skorsten över' i tests/. Rendera fall 2 och fall 3 till PNG (120 dpi) i output/korningar/496b/ och beskriv.
Nyckelord: get_drawings.

## YT — avslut
STATUS.md '## Session 496b (2026-11-11) — Etiketter och not utan linjer genom texten' overst, 'Senast uppdaterad: 2026-11-11 (session 496b)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 496b --bas <HEAD fran YS, 40 tecken> sist; rapporten aven till output/korningar/496b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
