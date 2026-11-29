# Kort granskning session 625

## COMMITS
d9baa85 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-24T18:56:51Z exit=1 ps -o pid\,command -p 9710 9731
- 2026-11-24T18:56:57Z exit=1 pgrep -f bash scripts/svit.sh
- 2026-11-24T18:56:58Z exit=1 lsof -nPi :8000
- 2026-11-24T19:20:16Z exit=1 wc -l /tmp/svit_625.log.fasA /tmp/svit_625.log.fasB1 /tmp/svit_625.log.fasB2
- 2026-11-24T19:23:29Z exit=1 ls /tmp/svit_625.log.fasB1 /tmp/svit_625.log.fasB2
- 2026-11-24T19:35:37Z exit=6 curl -sS -o /dev/null -w %\{http_code\}\\n https://startklart.se/health
- 2026-11-24T19:39:23Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_625/kor.py
- 2026-11-24T19:50:00Z exit=1 python3 /Users/max/StartKlart/scripts/kontrollera_integritet.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AWS — forkontroll
Status: OK.
## AWT — anvandning (las-bara) och deploy
Status: OK (AVVIKELSE: 1 ERROR/Traceback i 10m efter bygget, konstant sedan 600; accessloggen ser bara inre nginx-IP — kan inte skilja klienter).
## AWU — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Status: OK ((h), (k), (l), (ac) AVVIKELSE som 619c — kanda; (ai), (aj), (ak) kraven uppfyllda).
## AWV — dokumenten
Status: OK.
## AWW — avslut
Status: OK.

## FORSLAG
1. Promptens AWT-kommando `grep -c -E "ERROR|Traceback"` ger bara en siffra; `(spec: forsta 3 raderna)` krav i 625 kan inte uppfyllas utan att bryta ordagrant-regeln. Overvag att lagga till ett ordagrant kommando `... | grep -E "ERROR|Traceback" | head -3` i nasta session, eller stryka 3-raders-kravet.
2. Loggens anrop skiljer inte klienter — alla kommer in fran reverse-proxyn med samma inre IP. For att kunna svara "antal klienter senaste veckan" behover accessloggen `X-Forwarded-For`-vardet (eller en motsvarande hash per request). Ingen rattning nu, men en liten uppgift langre fram.
3. `/api/actions/kommunkrav/<kod>` har inte anropats i loggens 22-h-period. Kundflodet kanske inte nar till kommunvalet i steg 2 — eller sa gar anropen en annan vag. Vart att verifiera innan vi forlitar oss pa den loggsignalen for anvandning.
4. Granskning upptacker `3 FEL` (Schiedel PERMETER 25) som ar kanda sedan 619c. De blockerar inte deploy men bor atgardas i produktregistret — en separat ko-session.
5. 610b-sammanfattningen flyttades ut ur STATUS.md for att halla gransen 20 000 B. Overvag att forkorta Session 619c-avsnittet nasta session om 625+ligger kvar och nasta session gor STATUS.md tung igen.
