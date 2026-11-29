Fortsätt session 220 där du slutade. Läs om /Users/max/StartKlart/output/spec/220_ihopslagning_natt_20.md och logs/k.log, kör inget som redan är klart (ingen ny merge om df6e321 eller en senare merge-commit redan finns; ingen push om origin/main redan har den).

VIKTIGT (fjärde försöket): sessionen körs headless och avslutas när du använder ScheduleWakeup eller lägger ett kommando i bakgrunden. Använd ALDRIG ScheduleWakeup, Monitor eller run_in_background. Kör i stället hela sviten i sex delar, en i taget, i förgrunden med timeout 600000 per anrop:
bash scripts/k.sh python3 -m pytest tests/test_[a-d]*.py -q
bash scripts/k.sh python3 -m pytest tests/test_[e-f]*.py -q
bash scripts/k.sh python3 -m pytest tests/test_[g-l]*.py -q
bash scripts/k.sh python3 -m pytest tests/test_[m-r]*.py -q
bash scripts/k.sh python3 -m pytest tests/test_[s]*.py -q
bash scripts/k.sh python3 -m pytest tests/test_[t-z]*.py -q
Avbryts en del av tidsgränsen: dela just den delen i två och kör om dem. Summera passed/failed för alla delar i rapporten. Ett test som faller körs en gång till för sig enligt specen. Rapportera under KS, KT, KU.
