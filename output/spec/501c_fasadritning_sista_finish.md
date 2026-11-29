# Session 501c — Sista layoutrattning av fasadritningen fore deploy (efter 501b). Pa main. Ingen deploy (deploy 503 efter granskning; Max 'Deploya allt grönt').

Claudes granskning av output/korningar/501b/ (lasta: 1_lahall blad 1 och 2, 5_utanpaliggande blad 2, 6_stor blad 1): zonerna, bagen, nivaerna och underrubrikerna ar ratt nu. Kvar:
1. BLAD 1 — nyckelplanen nar ner till namnrutans overkant (1_lahall_sadeltak_blad1.png: konturens nedersta horn ligger pa namnrutans linje; 6_stor_20x9_blad1.png: bokstaven 'A' under pilen ligger pa namnrutans linje). Nyckelplanen med nordpil, pil, bokstav och rubrik ska ligga helt inom sin zon med minst 5 mm luft till namnrutan och ramen; skala ner nyckelplanen vid behov.
2. BLAD 2 — de lodrata mattens andar saknar hjalplinjer: 'Skorsten över nock'/'Skorstenen under nock' och 'Skorstenens topp' (och 'Skorsten över takbeläggning' upptill) svavar fritt i 1_lahall_sadeltak_blad2.png och 5_utanpaliggande_gavel_blad2.png. Hjalplinjer 0,18 mm (streckade som pa blad 1) fran nocken resp. skorstenstoppen ut till varje mattlinje.
3. BLAD 1 — nivatriangeln vid ±0,00 ligger i markskrafferingen; flytta nivamarkeringarna sa att triangel och text ar fria fran skraffering och mattlinjer.

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZU, ZV, exakt de och inga andra.

## Regler
- Som output/spec/501b_fasadritning_layoutrattning.md ## Regler (las den). Inga texter eller talvarden andras.
- Tillatna testandringar: tests/test_fasadritning_tva_blad_501.py (skarps, inget mildras); ovriga nio filer fran 501 bara om punkt 1-3 flyttar nagot de mater (redovisa varje rad).

## ZU — rattning och test
git switch main, git pull --ff-only, HEAD = origin/main (65509f9 eller senare, 40 tecken). Ratta punkt 1-3 i startklart/generators/fasadritning.py. Nya testfall i tests/test_fasadritning_tva_blad_501.py for de sex fallen: (a) nyckelplanens bbox (alla dess ritade element och texter) har minst 5 mm till namnrutan och ramen; (b) varje lodratt mattlinjes bada andpunkter pa blad 1 och 2 har en hjalplinje (segment som slutar inom 1 mm fran andpunkten och gar mot vyn); (c) ingen niva-triangel eller nivatext skar skrafferingen eller en mattlinje. Rendera de sex fallen (blad 1, blad 2, forhandsvisning) till output/korningar/501c/, oppna och beskriv varje bild. Kor testfilen + de nio filerna + test_regelgaranti_434 + test_skorsten_sida_484 + test_not_under_nock_496 + test_frontend_kontrakt + test_docs_storlek (+ kundflodesfiler med KUNDFLODE=1). 0 failed, inga nya skipped.
Nyckelord: hjalplinje.

## ZV — avslut
STATUS.md '## Session 501c (2026-11-12) — Nyckelplan, hjälplinjer och nivåer' overst, 'Senast uppdaterad: 2026-11-12 (session 501c)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 501c --bas <HEAD fran ZU, 40 tecken> sist; rapporten aven till output/korningar/501c/rapport.md. Skriv ordet granska.
Nyckelord: granska.
