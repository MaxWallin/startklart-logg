# Session 505 — Fasadritningen blad 1: nivatrianglarna fria fran utanpaliggande skorsten vid gaveln. Pa main. Ingen deploy (samlad deploy efter granskning, Max 2026-11-12 'Samla ihop grejer till en deploy').

Claudes granskning av 501f (output/korningar/501f/5_utanpaliggande_gavel_blad1.png): nivatrianglarna med texter (+4,74 / +2,70 / ±0,00) ligger pa skorstenens kontur. Ovriga 11 bladbilder ar godkanda och far inte forandras utom dar punkt 1 kraver.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AAC, AAD, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter, talvarden eller skalor andras. Bara placeringen av nivamarkeringarna.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (nya testfall, inget mildras).

## AAC — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (488af25 eller senare, 40 tecken). Kontrollera forst att 504 (bevakaren) ar klar eller inte paborjad: git log; arbeta inte i scripts/ko/.
1. I startklart/generators/fasadritning.py: nar en skorsten (utanpaliggande eller genom tak) eller annan ritad kontur ligger dar nivamarkeringen hamnar, flytta markeringen (triangel + text + hjalplinje) utanfor konturen med minst 3 mm luft pa papperet, pa den sida dar ingen annan text eller matt finns. Samma regel for alla fall, inte specialfall for 5_utanpa.
2. Nytt testfall for de sex fallen fran 501f: varje nivatriangel och nivatext har minst 3 mm till skorstenens kontur och overlappar ingen annan text eller mattlinje (shapely, tolerans 0, ur PDF:en).
Rendera de sex fallen (blad 1, blad 2, forhandsvisning) till output/korningar/505/, oppna och beskriv varje bild. Kor exakt samma filuppsattning som 501f (lista per fil med antal). 0 failed, inga nya skipped, passed inte under 501f per fil.
Nyckelord: nivatriangel.

## AAD — avslut
STATUS.md '## Session 505 (2026-11-12) — Nivaer fria fran skorstenen' overst, 'Senast uppdaterad: 2026-11-12 (session 505)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 505 --bas <HEAD fran AAC, 40 tecken> sist; rapporten aven till output/korningar/505/rapport.md. Skriv ordet granska.
Nyckelord: granska.
