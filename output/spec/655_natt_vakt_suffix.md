# 655 - Natt: vakten ser sessioner med bokstavssuffix (fix ur 654)

Bakgrund: 654 (output/korningar/654/rapport.md, output/utredning_654/) visade att scripts/ko/vakt.py:_lista_pagar() rad 142 bara matchar r'\d+'. Sessioner som 633b/639d/644b syns inte; efter 15 min tystnad kickstartar vakten bevakaren, som da aldrig skriver KLAR -> AVBRUTEN 'processen finns inte (omstart?)'. Fix: r'\d+[b-z]?'. Arbetet sker pa befintlig gren natt/2026-11-27 (0162bb8 fran 653). Bara scripts/ko/vakt.py och en ny testfil tests/test_vakt_sessionsnamn_655.py far andras.

## BCE - fix
1. git status (smutsig utom output/: STOPP), git fetch, git checkout natt/2026-11-27, git pull --ff-only. Redovisa git log -1 (ska vara 0162bb8 eller senare pa grenen).
2. git apply output/utredning_654/bevakare.patch. Visa git diff (ska vara exakt en rad i _lista_pagar). Annat an den raden: STOPP och git checkout -- scripts/ko/vakt.py.
3. Ny testfil tests/test_vakt_sessionsnamn_655.py (unittest, tmp-katalog, ingen launchctl, inga riktiga processer): _lista_pagar listar 654 och 654b med PAGAR; listar inte en mapp utan PAGAR, inte 'arkiv' eller '654bb'. Mocka det som behovs for att inte rora output/ko.
Nyckelord: suffix.

## BCF - test och avslut
pytest tests/test_vakt_sessionsnamn_655.py plus de befintliga testfiler som importerar vakt eller bevakare (grep -l 'vakt\|bevakare' tests/). HELA SVITEN KORS INTE. Befintliga tester ska passera oforandrade.
Commit 'Ko 655: vakten ser sessioner med bokstavssuffix', push till natt/2026-11-27. Rapport till output/korningar/655/rapport.md. Sist: git checkout main (ren), HEAD natt/2026-11-27, origin/natt/2026-11-27, origin/main, git branch --show-current (ska vara main), raden SAMLAT. VPS ej kontrollerad.
