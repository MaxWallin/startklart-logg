# Session 501d — Fasadritningen: planskiss inom ramen, nivatext fri fran mattlinjer (efter 501c). Pa main. Ingen deploy (deploy 503 efter granskning; Max 'Deploya allt grönt').

Claudes granskning av alla tolv bladbilder i output/korningar/501c/: nyckelplan, hjalplinjer och ±0,00 ar ratt nu. Kvar:
1. BLAD 2 — planskissens pil/bokstav 'B' hamnar UTANFOR ramen: 3_valmat_15x10_blad2.png (B vid x~1980 av 2000 px, ramen vid ~1950) och 6_stor_20x9_blad2.png (B vid ~1993). Hela planskissen (kontur, nordpil, A/B-pilar, bokstaver, 'Eldstad / skorsten', 'Planskiss 1:200') ska ligga inom sin zon med minst 5 mm till ramen; skala ner (min 1:400, texten blir da 'Planskiss 1:<skala>') eller flytta. I 6_stor_20x9_blad2.png nar planskissens nordpil/kontur in mot den lodrata texten 'Skorsten över nock 1,00 m' — minst 3 mm luft till mattzonen.
2. BLAD 1 i 1:100 — nivatexterna (+2,70, ±0,00, +5,04, +2,75) ror den lodrata mattlinjen 'Skorstenens topp' (4_platt_15x10_blad1.png och 6_stor_20x9_blad1.png: texten slutar pa linjen). Minst 1,5 mm luft mellan nivatext och narmaste mattlinje; flytta mattlinjerna ut vid behov.
3. BLAD 1 — i 3_valmat_15x10_blad1.png gar den streckade hjalplinjen fran nocken rakt genom nivatriangeln '+5,25'. Hjalplinjer far inte skara nivatriangel eller nivatext (bryt linjen eller flytta nivamarkeringen).
4. BLAD 2 — i 5_utanpaliggande_gavel_blad2.png ligger markeringen 'Eldstad / skorsten' ovanpa B-pilen. Pilen ska inte overlappa markering eller text; flytta pilen langs fasaden eller placera texten fritt.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZW, ZX, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter eller talvarden andras utom planskissens skaltext enligt punkt 1.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (skarps, inget mildras); ovriga nio filer fran 501 bara om punkt 1-4 flyttar nagot de mater (redovisa varje rad).

## ZW — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (4818d00 eller senare, 40 tecken). Ratta punkt 1-4 i startklart/generators/fasadritning.py. Nya testfall i tests/test_fasadritning_tva_blad_501.py for de sex fallen: (a) bbox for ALLA ritade element och texter pa varje blad ligger inom ramen (pa blad 2 dessutom planskissens bbox minst 5 mm fran ramen och 3 mm fran mattzonen); (b) ingen nivatext eller nivatriangel har mindre an 1,5 mm till en mattlinje eller skars av en hjalplinje; (c) planskissens pilar overlappar inte eldstadsmarkeringen eller dess text. Rendera de sex fallen (blad 1, blad 2, forhandsvisning) till output/korningar/501d/, oppna och beskriv varje bild. Kor testfilen + de nio filerna + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 + test_frontend_kontrakt + test_docs_storlek (+ kundflodesfiler med KUNDFLODE=1). 0 failed, inga nya skipped.
Nyckelord: ramen.

## ZX — avslut
STATUS.md '## Session 501d (2026-11-12) — Planskiss inom ramen och fria nivåtexter' overst, 'Senast uppdaterad: 2026-11-12 (session 501d)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 501d --bas <HEAD fran ZW, 40 tecken> sist; rapporten aven till output/korningar/501d/rapport.md. Skriv ordet granska.
Nyckelord: granska.
