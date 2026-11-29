# Session 440 — Infor CLAUDE.md-utkastet och skills fran 438. Dagtid pa main. Ingen deploy, ingen produktkod.

Beslut av Max 2026-11-06 (ny arbetsstruktur steg 4), 2026-11-07 08:20 (prio 1B) och 2026-11-07 09:00 (uttrycklig tillatelse i .claude/settings.json for Write/Edit i .claude/skills/ och .claude/agents/, bara de tva; omvagar via bash/python forbjuds). Utkast granskat av Claude: output/utkast_438/ (CLAUDE.md 99 rader 8496 B, sex skills, prov 0 avvikelser).

Fore sessionen har Claude i chatten via bryggan lagt: (a) .claude/skills/<namn>/SKILL.md for deploy, ko-och-specmall, granskning-och-avslut, playwright, hooks-referens, kartlaggning (kopior byte for byte av output/utkast_438/skills/); (b) .claude/settings.json med permissions.allow ["Write(.claude/skills/**)","Edit(.claude/skills/**)","Write(.claude/agents/**)","Edit(.claude/agents/**)"] (deny oforandrad, hooks oforandrade). Det ar de enda andringarna i arbetskatalogen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under QK, QL, QM, exakt de och inga andra.

## Regler
Ingen produktkod (startklart/, static/), inga befintliga tester andras. Nekas ett verktyg: ga aldrig runt det via bash/python — STOPP. HELA SVITEN KORS INTE (pytest tests/ ar forbjudet). Las aldrig inloggningsuppgifter, dod inga processer. Hanger git push: STOPP.

## QK — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). git status --porcelain (visa): ENDAST ' M .claude/settings.json' och '?? .claude/skills/' far finnas; annat: STOPP. Faller baslinje.py bara pa dessa: visa och fortsatt. cmp varje .claude/skills/<namn>/SKILL.md mot output/utkast_438/skills/<namn>/SKILL.md (alla lika, annars STOPP). Visa .claude/settings.json. Skriv BASLINJE.

## QL — inforande
Ersatt CLAUDE.md med output/utkast_438/CLAUDE.md (Read + Write, inte cp). Lagg i CLAUDE.md under '## Regler i produkten som inte far brytas' eller narmaste allmanna regelavsnitt EN rad: 'Nekas ett verktyg: ga aldrig runt det via bash eller python — STOPP och redovisa (Max 2026-11-07).' Uppdatera raden 'Se hooks-avsnittet' i ## Avslutsrapport till 'Se skillen hooks-referens'. Kontrollera att varje rad i gamla CLAUDE.md (git show HEAD:CLAUDE.md) finns ordagrant i nya CLAUDE.md eller nagon .claude/skills/*/SKILL.md (samma prov som 438 QF, bara de tva raderna ovan far avvika). Ny tests/test_claude_md_440.py: CLAUDE.md under 200 rader och under 12 000 byte; rubrikerna '## Referensfiler' och '## Avslutsrapport' finns; tabellen '## Skills' namner varje mapp i .claude/skills och varje SKILL.md har frontmatter med name (= mappnamnet) och description; settings.json har exakt de fyra allow-raderna och deny ['Bash(ssh *)','Bash(scp *)']. Nyckelord: skills.

## QM — prov och avslut
Kor tests/test_claude_md_440.py, test_docs_storlek, test_spegla_docs, tests/test_hook_rapport.py och ovriga testfiler som laser CLAUDE.md enligt output/utkast_438/BASLINJE.md: 0 failed, 0 skipped. Commit 'docs: CLAUDE.md under 12 000 byte + skills (session 440)' med CLAUDE.md, .claude/settings.json, .claude/skills/, tests/test_claude_md_440.py och STATUS.md i SAMMA commit ('## Session 440 (2026-11-07) — CLAUDE.md och skills infors' overst, 'Senast uppdaterad: 2026-11-07 (session 440)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 440 --bas <HEAD fran QK, alla 40 tecken> sist; rapporten aven till output/korningar/440/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
