Session 529d — Deploy av data i Neon: yttermått för NVI 3000 och NVI 2000 T450 Combi (Max B-529-data, DEPLOY_GODKAND) efter liten rättning av scripts/yttermatt_529.py.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/529d_yttermatt_data.md (1984 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar), aldrig git stash. sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Bara scripts/yttermatt_529.py och ny testfil ändras. Ingen deploy av kod, inga mejl, inga kommandon mot servern (ingen ssh), inget mot startklart.ai. Mot Neon bara SELECT utom kommandona nedan, ordagrant, vid sin beteckning. Stäng aldrig av TLS-verifiering. Hemligheter skrivs aldrig ut. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det, STOPP. Fel: redovisa, rätta inte. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer utom den lokala server du själv startat. Hänger git push: STOPP — läs aldrig inloggningsuppgifter. Commit och push utan fråga på main, avsluta utan frågor.

Kommandon mot Neon:
AEE (i ordning):
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --session 529d --dry-run --out-md /Users/max/StartKlart/output/korningar/529d/plan.md
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --session 529d --apply --bekrafta 2
Återställning (bara om kontrollen i AEE steg 3 visar fel):
bash scripts/k.sh python3 /Users/max/StartKlart/scripts/yttermatt_529.py --session 529d --aterstall /Users/max/StartKlart/output/korningar/529b/fore.json --bekrafta 2

Tillatna testandringar: inga (bara ny fil tests/test_yttermatt_529_skript.py)

Beteckningar:
AED — skripträttning
AEE — data
AEF — avslut

Nyckelord:
AED: --session
AEE: yttermatt_bredd_m
AEF: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/529d/rapport.md.
Rapportrad: AED, AEE, AEF
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
