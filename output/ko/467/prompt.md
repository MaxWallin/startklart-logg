Session 467 — Utredning (ingen kodändring): kan Lantmäteriet förifylla antal våningar, fastighetstyp och höjd/takform, och vad gäller för tilluftsintag på grannhus (regelexpert, källor), lika för ny invändig rökkanal och befintlig skorsten. Max Godkänns 2026-11-09 (B-464-B, B-464-C). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/467_utredning_lm_tilluft.md (3597 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen kod, inga tester, inga data eller regler ändras. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Mot Lantmäteriet bara läsande anrop via projektets befintliga klient, högst 20; nycklar visas aldrig. Stäng aldrig av TLS-verifiering. OpenStreetMap används inte. Regler bara via underagenten regelexpert med källa, aldrig ur minnet. HELA SVITEN KÖRS INTE. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
UH — Lantmäteriet
UI — tilluft grannhus
UJ — resultat, avslut

Nyckelord:
UH: BASLINJE
UI: tilluft
UJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/467/rapport.md.
Rapportrad: UH, UI, UJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
