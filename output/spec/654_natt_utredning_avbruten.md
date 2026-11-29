# 654 - Natt: utredning varfor kon skriver AVBRUTEN efter fullbordade sessioner (las-bara)

Bakgrund: bevakaren (scripts/ko/bevakare.py) har skrivit AVBRUTEN fast sessionen var klar och rapporten komplett: 633b, 633e, 635b, 635c, 639d, 642b, 644b. Ingen kodandring i denna session - bara utredning och ett forslag som patchfil i output/. Arbetskopian (main) och grenen rors inte; byt inte gren.

## BCC - fakta
1. git status och git branch --show-current: redovisa (ingen andring). Las scripts/ko/bevakare.py i sin helhet. Redovisa kort hur KLAR respektive AVBRUTEN beslutas (funktion, villkor, radnummer).
2. For var och en av 633b, 633e, 635b, 635c, 639d, 642b, 644b samt tva KLAR-sessioner som jamforelse (652, 640): las output/ko/<NNN>/AVBRUTEN eller KLAR och raderna for sessionen i output/ko/bevakare.log och bevakare.log.1 (grep pa numret). Tabell: session, exit, forsok, tid, langd, sista loggrader, vilket villkor som gav AVBRUTEN.
Nyckelord: villkor.

## BCD - orsak och forslag
1. Gemensam orsak med bevis (citat ur logg och kod). Saknas bevis: skriv 'oklart' och vad som behover loggas.
2. Forslag som patch: skriv output/utredning_654/bevakare.patch (git diff-format mot HEAD, skapas med ett tillfalligt kopiaexemplar i output/utredning_654/, ALDRIG genom att andra scripts/). Verifiera med git apply --check output/utredning_654/bevakare.patch. Plus output/utredning_654/rapport.md: orsak, patch, risk, hur den testas.
3. git status ska vara oforandrad mot BCC. Inget committas.
Nyckelord: SAMLAT.
