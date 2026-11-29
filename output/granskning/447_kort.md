# Kort granskning session 447

## COMMITS
7df6f96 docs: backlogstadning (session 447)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RK — baslinje
Status: OK.
## RL — klassning
Status: OK.
## RM — prov och avslut
Status: OK.

## FORSLAG
- SK-B030 (regelregister + bevakning): 429-434 (regelgaranti) och 442-444 (kunskapsindex + kvalitetspass) tacker delar. Punkten kan omformuleras eller delas i KLAR-del (regelgaranti pa plats) + KVAR-del (manadsbevakning + Boverkets BBR/BFS).
- SK-B018 formulerades som "inforande i ordning: 429 KLAR + 431 KLAR + 432 KLAR -> deploy". Deploy 446 har genomforts (2026-11-07 13:33 CET, commit 8aaf848). Punkten kan flyttas till Klara-arkivet.
- SK-B053, SK-B054, SK-B057, SK-B060 beskriver sessioner som deployats i 373/364/359 — rubrikerna innehaller egna "KLAR" + commit-hash direkt i backlogen, vilket indikerar att de aldrig borde ha kvarstatt som Oppna. Overvag att 'natten' (importmekanismen) automatiskt flyttar backlograder som innehaller "KLAR" + commit till backlog_klara.md.
- De 9 dubletterna (framst SK-B036/B118/B136 nattchatten och SK-B073/B098 BankID-kartlaggning rivning) bor slas ihop vid nasta backlog-redigering.
- SK-B094, SK-B095, SK-B075, SK-B091 (Chrome/svit/webbnat) ar prio 1 och aterkommande — kopplas till 446 RE4 AVVIKELSE (chrome_preflight example.com ger TimeoutError).
