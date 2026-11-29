# Session 438 — CLAUDE.md under 12 000 byte + procedurer som skills: kartlaggning och UTKAST (ingen andring i CLAUDE.md eller .claude/). Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-06 (ny arbetsstruktur, steg 4) och 2026-11-07 08:20 (prio 1B): CLAUDE.md bantas, fasta procedurer (deploy, specmall/kon, granskning, kartlaggning, Playwright, hooks) flyttas till skills i .claude/skills/<namn>/SKILL.md, regler utan undantag till hooks. I dag 221 rader men 29 961 byte (granssnitt 30 000 i test_docs_storlek). Mal: CLAUDE.md under 200 rader OCH under 12 000 byte, inget innehall forlorat. Claude Codes skydd nekar Write i .claude/ (433) — darfor gor denna session bara UTKAST i output/utkast_438/; Claude i chatten granskar och en foljdsession infor dem.

Las om den har filen efter varje kontextsammanfattning. Rapportera under QD, QE, QF, exakt de och inga andra.

## Regler
Andra inte CLAUDE.md, inget under .claude/, ingen kod, inga tester. Bara nya filer under output/utkast_438/ och STATUS.md. Nekas ett verktyg: ga aldrig runt det via bash/python — STOPP. HELA SVITEN KORS INTE (pytest tests/ ar forbjudet). Las aldrig inloggningsuppgifter, dod inga processer. Hanger git push: STOPP.

## QD — baslinje och kartlaggning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Lista: (1) varje avsnitt i CLAUDE.md med rader och byte; (2) ALLT som laser CLAUDE.md maskinellt: grep i scripts/ (hooks, granska.py, kontrollera_rapport.py, bevakare.py, sparra_kommando.py), tests/ och .claude/ efter 'CLAUDE.md', avsnittsrubriker ('## Avslutsrapport', '## Hooks', '## Kön', 'Produktion kor commit', 'Specmall') och strangar som citeras ur filen; for varje traff: fil:rad och vad som kravs (rubrik, exakt rad, storlek); (3) vilka deploy-/natt-specar och docs/ref som hanvisar till avsnitt i CLAUDE.md. Avsnitt som laser maskinellt far inte flyttas eller byta namn. Skriv BASLINJE.

## QE — utkast
I output/utkast_438/: CLAUDE.md (nytt, under 200 rader och under 12 000 byte; behaller oversikt, regler i produkten, kodkonventioner, dokumentregler, hemligheter, raden 'Produktion kor commit ...', avsnitt som QD visar laser maskinellt, och en tabell 'Skills' med en rad per skill: namn, nar den anvands); skills/<namn>/SKILL.md for minst deploy, ko-och-specmall, granskning-och-avslut, playwright, hooks-referens, kartlaggning (frontmatter 'name' och 'description' pa svenska som sager NAR skillen ska laddas; innehall flyttat ordagrant ur CLAUDE.md, inte omskrivet i sak); flytt.tsv med en rad per icke-tom rad i dagens CLAUDE.md: radnr <TAB> mal (CLAUDE.md|skills/<namn>|hook-forslag) — ingen rad far sakna mal; hookforslag.md: regler utan undantag som bor bli hook (t.ex. aldrig ga runt nekade verktyg, aldrig pytest tests/), med forslag pa monster. Nyckelord: SKILL.md.

## QF — prov och avslut
Prov i output/utkast_438/prov.txt med python3: antal rader och byte for nya CLAUDE.md; att varje icke-tom rad i dagens CLAUDE.md finns ordagrant i nya CLAUDE.md eller nagon SKILL.md (lista avvikelser; mal 0, annars AVVIKELSE med lista); att varje maskinellt last avsnitt fran QD finns kvar ordagrant. Commit bara STATUS.md med meddelandet 'docs: CLAUDE.md-utkast (session 438)' ('## Session 438 (2026-11-07) — CLAUDE.md och skills: utkast' overst, 'Senast uppdaterad: 2026-11-07 (session 438)', under 20000 byte; kor test_docs_storlek). Push main. spegla_docs.py. granska.py --session 438 --bas <HEAD fran QD, alla 40 tecken> sist; rapporten aven till output/korningar/438/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
