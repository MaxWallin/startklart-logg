Session 529c — Deploy av data i Neon: yttermått för NVI 3000 och NVI 2000 T450 Combi (Max B-529-data, DEPLOY_GODKAND). Ingen kod.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/529c_yttermatt_data.md (1655 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod ändras, inga tester ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (ingen ssh), inget mot startklart.ai. Mot Neon bara SELECT utom kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Hemligheter skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utom den lokala server du själv startat. Läs aldrig inloggningsuppgifter. Avsluta utan frågor.

Kommandon mot Neon:
ADZ (i ordning):
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --dry-run --out-md /Users/max/StartKlart/output/korningar/529c/plan.md
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --apply --bekrafta 2
Återställning (bara om kontrollen i ADZ steg 3 visar fel):
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --aterstall /Users/max/StartKlart/output/korningar/529b/fore.json --bekrafta 2

Tillatna testandringar: inga

Beteckningar:
ADZ — data
AEA — avslut

Nyckelord:
ADZ: yttermatt_bredd_m
AEA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/529c/rapport.md.
Rapportrad: ADZ, AEA
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
