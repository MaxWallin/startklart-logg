Session 145 — UX i steg 2 och 3 (åtgärdstexter, fastighetstyp som bildkort, våningar, rökrör, rum, våningsplan). Ingen deploy. Körs via kön.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/145_ux_steg2_steg3.md (5028 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh, även git. Servern bara med scripts/server.sh. Högst 60 rader per Write eller Edit. Ändringarna gäller båda flödena (Max beslut). Värdena som skickas till servern ändras inte; ingen fil under startklart/ ändras. Befintliga tester får bara ändras i selektorer för de ändrade fälten, aldrig i förväntade värden, och listas i rapporten. Ingenting raderas med rm. Status OK bara när resultatet visar det, skrivs exakt 'Status: OK'; en skärmbild är bevis först när du öppnat den med Read och beskrivit den. Ingen deploy, inga riktiga mejl, inga produktionskommandon, mot Neon bara SELECT. Varje fallet kommando redovisas med tid i rapporten. Delvis gjort är AVVIKELSE. granska.py körs sist av alla kommandon, rapporten efter. STOPP är stopp. Commit och push utan fråga, avsluta utan frågor.

Beteckningar:
AK1 — baslinje
AK2 — åtgärd
AK3 — fastighetstyp som bildkort
AK4 — antal våningar under Fastighet
AK5 — rökrörsdiameter
AK6 — rum som knappar
AK7 — våningsplan vid planritningen
AK8 — riktig körning, svit, dokument, avslut

Nyckelord:
AK1: BASLINJE
AK2: Nyinstallation av eldstad
AK3: Villa/småhus
AK4: eld-antal-van
AK5: 150
AK6: Vardagsrum
AK7: Bottenvåning
AK8: passed

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/145/rapport.md.
Rapportrad: AK1, AK2, AK3, AK4, AK5, AK6, AK7, AK8
Sist i rapporten: HEAD lokalt, origin/main och VPS.
