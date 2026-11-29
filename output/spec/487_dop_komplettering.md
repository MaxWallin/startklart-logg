# Session 487 — Data: komplettera dry-run 485 med produktbeteckningens delar (avstand till brannbart G, materialkod L, Max skorstenslangd). INGEN skrivning till Neon, ingen deploy.

Granskning av 485 (Claude, stickprov premodul_..._150_150_TL.pdf sida 1): produktbeteckningen 'T450-N1-D-Vm-L50080-G50/100' och 'T600-N1-D-Vm-L50080-G100' anger avstand till brannbart material (G50/100 = 50 mm resp. 100 mm, G100 = 100 mm) och materialkod L50080 — dessa saknas i output/dop/dryrun_485.csv (inner_material tom, ingen G-kolumn). Avstand till brannbart ar avgorande for kontrollplanen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under XC, XD, exakt de och inga andra.

## Regler
- Som output/spec/485_dop_premodul_schiedel.md ## Regler (las den). Bara de redan hamtade PDF:erna i output/dop/ (ingen ny hamtning). Tolkning av beteckningen (L-kod -> material/godstjocklek, G -> avstand) BARA enligt text som star i PDF:en sjalv eller i EN 1856-1-kalla som redan finns i docs/regler/kallor; finns ingen kalla: lagra koden ordagrant och markera 'tolkning saknar kalla'. Ingen gissning.

## XC — utlasning
For varje rad i dryrun_485.csv (utom utanfor_scope): las ut hela produktbeteckningen per temperaturklass, G-varde(n) i mm (och vad '50/100' betyder enligt PDF:en), L-kod, max skorstenslangd, tryckklass, isolering/ytterdiameter om angivet, med kalla fil+sida. Visa ett textutdrag per PDF.
Nyckelord: produktbeteckning.

## XD — ny dry-run, avslut
Skriv output/dop/dryrun_487.csv/.md = 485:s rader + nya kolumner (produktbeteckning, g_avstand_mm, l_kod, material_tolkning, max_langd_m, kalla). Lista vilka registerkolumner som finns for dessa i Neon (SELECT pa schemat) och vilka som saknas (ev. migration = Max beslut, bara forslag). Commit STATUS.md ('## Session 487 (2026-11-11) — DoP: produktbeteckning och avstand' overst, 'Senast uppdaterad: 2026-11-11 (session 487)', under 20000 byte) + ev. skript. Push main. spegla_docs.py. granska.py --session 487 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/487/rapport.md. Skriv ordet granska.
Nyckelord: granska.
