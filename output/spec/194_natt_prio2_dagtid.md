# Session 194 — Nattens prio 2 dagtid på grenen natt/2026-10-19b: e2e_prod-skriptet, nedladdningslänken, granska.py

Max beslut 2026-10-19: nattens prio 2 körs dagtid på gren. Allt arbete på grenen natt/2026-10-19b, aldrig commit på main. Ingen deploy, inga riktiga mejl, inga kommandon mot servern (inte heller läsande ssh), ingen körning mot produktionens webbplats, mot Neon bara SELECT. Inga ändrade flöden eller texter i produkten, data/byggr/*.json och kundguide_layout.py orörda. Inget befintligt test ändras, tas bort eller skippas; nya tester i nya filer.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under GY, GZ, HA, HB, HC, exakt de och inga andra.

## GY — baslinje och gren
Baslinje enligt CLAUDE.md (bas cc15d58 = origin/main). Annars STOPP. git switch -c natt/2026-10-19b, git push -u origin natt/2026-10-19b, visa git branch --show-current. Skriv BASLINJE.

## GZ — e2e_prod.py robustare (tre fel från 169, 172, 184/187)
- Nytt försök (en gång) när fasadförhandsvisningen inte syns inom 15 s; båda tiderna skrivs i utdata.
- Klicka Justera innan vägghöjd, taklutning och skorsten fylls (föll i 169).
- Vänta tills bilden i förhandsvisningen har naturalWidth > 0 innan steg4.png tas.
- Prövas ENDAST mot lokal server (bash scripts/k.sh bash scripts/server.sh start, KUNDFLODE=1) för en kommun (0160 LAHÄLL 12:9) via skriptets bas-argument; finns inget bas-argument läggs det till med standardvärdet oförändrat. Ingen körning mot produktion. Ny testfil tests/test_e2e_prod_194.py för logiken (nytt försök, Justera-ordningen, naturalWidth-väntan) utan nätverk.
Nyckelord: naturalWidth.

## HA — nedladdningslänken över 4,8 MB lokalt
- Hitta reservvägen (länk i stället för bilaga när mejlet blir större än 4,8 MB) med grep. Prova den lokalt utan riktigt mejl (befintligt testläge, t.ex. MEJL_AKTIV=0 eller fångad avsändare) med en uppblåst bilaga över gränsen. Visa att mejltexten får länken, att länken laddar ner zip-filen från den lokala servern (HTTP 200, rätt storlek) och att bilagan inte skickas.
- Ny testfil tests/test_nedladdningslank_194.py. Hittas inget testläge som garanterar att inget mejl går iväg: STOPP för HA, rapportera, gör inget.
Nyckelord: 4,8 MB.

## HB — granska.py räknar rätt
- grep/rg utan träffar (exit=1 och ingen stderr) räknas inte som fallet kommando.
- Bara sessionens egna loggar tas med (inte arkivloggar från tidigare sessioner sedan --bas, 158/162).
- Ny testfil tests/test_granska_194.py för båda.
Nyckelord: exit=1.

## HC — svit och avslut
- Hela sviten: 2281 passed + nya, 1 skipped, inga ändrade tester.
- Commit per beteckning på grenen, push av grenen. Ingen commit, merge eller push på main.
- STATUS.md på grenen: '## ⏳ Session 194 (2026-10-19) — ... (gren natt/2026-10-19b, ej ihopslagen)' överst, 'Senast uppdaterad: 2026-10-19 (session 194)'; test_docs_storlek passerar. Commit och push av grenen.
- spegla_docs.py. Servern stoppad. granska.py --session 194 --bas cc15d58 sist, rapporten efter. VPS: ej kontrollerad (inga serverkommandon). Skriv ordet granska.
