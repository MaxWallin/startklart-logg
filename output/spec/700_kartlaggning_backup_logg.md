# Session 700 - Kartlaggning (las-bar): nattlig backup av output/ (text) till privat repo startklart-logg. Inga commits, ingen push.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHI, BHJ, exakt de och inga andra.

## Bakgrund
Max 2026-11-29 Godkanns: nattlig backup av output/ (bara text, utan stora bilder/PDF) till privat GitHub-repo startklart-logg. Repot skapades av Max 2026-11-25 (beslutslogg). Macen kan ga sonder.

## BHI - nulage (las-bar)
1. Finns en lokal klon? ls -d /Users/max/startklart-logg /Users/max/StartKlart-logg /Users/max/StartKlart/../startklart-logg 2>&1; grep -rn 'startklart-logg' /Users/max/StartKlart/docs /Users/max/StartKlart/output/docs /Users/max/StartKlart/scripts 2>/dev/null | head -20.
2. git ls-remote https://github.com/MaxWallin/startklart-logg.git EN gang (timeout 600000 ms): redovisa om det svarar (antal refs) eller felraden. Inga credential-kommandon.
3. Textmangd: find /Users/max/StartKlart/output -type f \( -name '*.md' -o -name '*.csv' -o -name '*.txt' -o -name '*.json' -o -name '*.py' -o -name '*.sh' -o -name '*.patch' \) -size -2M | wc -l, och summa bytes. Samma for .jsonl (claude-loggar) separat. Storsta 20 textfiler.
4. Finns hemligheter i textmangden? grep -rl -E 'ghp_[A-Za-z0-9]{10}|github_pat_|BEGIN [A-Z ]*PRIVATE|postgres(ql)?://[^ ]*:[^ ]*@' over textmangden: bara filnamn. (k.log fran 2026-11-05 innehaller en gammal sparrad token - exkludera logs/ och *.log.)
Nyckelord: nulage.

## BHJ - forslag
Skriv output/kartlaggning_700/plan.md: (a) var klonen ska ligga (utanfor StartKlart, t.ex. /Users/max/startklart-logg), (b) rsync-filter (inkludera textandelser, exkludera *.log, *.jsonl om > 50 MB totalt, filer > 2 MB, karantan, lokal_hemligt), (c) skript scripts/backup_logg.sh (forslag, skrivs inte), (d) nattlig korning via kon (ett ko-jobb kl 02:30) eller launchd (kraver Max), (e) hemlighetskontroll fore varje commit (stoppa vid traff), (f) storlek per natt.
Nyckelord: SAMLAT.
