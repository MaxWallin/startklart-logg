# Plan: inloggad kartlaggning (niva 2-3) - start kvall 2026-11-29

Max 2026-11-29: forst helt klara med de 11 pilotkommunerna, sedan norra Stockholm + Uppsala, sedan efter storlek och antal villor. Stockholms stad (0180) exkluderas tills vidare.

## Regler for varje inloggad kartlaggning
- Max loggar in med BankID; Claude styr den inbyggda webblasaren i chatten och skriver ner steg, faltetiketter, obligatoriska falt och bilagerubriker ordagrant.
- Aldrig skicka in: stopp pa sista sidan fore 'Skicka'/'Signera' (granska-sidan kartlaggs).
- Inga personuppgifter sparas (lagfarna agare, sokandens uppgifter). Bara faltnamn.
- En testfastighet per kommun: en villa (smahus, en huvudbyggnad), godkand av Max i config/testfastigheter.csv innan kvallen.
- Resultat: output/spec/kartlaggning_<kod>_<datum>.md (samma format som 0117 2026-10-15) -> skillnadsprofil i startklart/data/kommuner/<kod>.json (dagtid, kon) -> niva 2 (kartlagd inloggad) eller 3 (skarpt provad).

## Fas A - de 11 pilotkommunerna helt klara
Nulage: niva 3 = 0160 Taby, 0188 Norrtalje, 0115 Vallentuna, 0117 Osteraker, 0162 Danderyd. Niva 2 = 0123 Jarfalla, 0163 Sollentuna, 0186 Lidingo, 2380 Ostersund, 2580 Lulea, 2321 Are (blankett). Pilotkontrollen 5/11 PASS (detaljkrav saknas for 6 i testverktyget).
'Helt klar' = (1) e-tjansten kartlagd till granska-sidan, (2) profil + kundguide stammer mot kartlaggningen, (3) pilotkontrollen PASS, (4) testfastighet i CSV.
- A1 (Claude, i eftermiddag, ko 694): inventering per kommun av (1)-(4), lista exakt vilka steg som saknas (t.ex. 0117 stannade pa steg 28 av 38).
- A2 (Claude, ko): detaljkrav for de 6 i pilotkontrollen -> 11/11 PASS (ingen Max-insats).
- A3 (Max + Claude, kvall): bara de inloggade luckor A1 hittar. Ordning: 2321 Are (e-tjanst, BankID - stod i backloggen), sedan niva 2-kommunerna 0123, 0163, 0186, 2380, 2580, sedan luckor i niva 3-kommunerna.

## Fas B - norra Stockholm + Uppsala (7 nya)
| Kod | Kommun | 685: sida/plattform | Kommentar |
|---|---|---|---|
| 0191 | Sigtuna | eldstadssida, Sokigo | |
| 0139 | Upplands-Bro | eldstadssida, Sokigo, blankett | blankett -> kanske ingen BankID |
| 0184 | Solna | eldstadssida, Sokigo, e-tjanst | |
| 0183 | Sundbyberg | eldstadssida, okand plattform | |
| 0114 | Upplands Vasby | webbplats saknas i registret | adress laggs till forst |
| 0187 | Vaxholm | ingen eldstadssida hittad | |
| 0380 | Uppsala | eldstadssida, Sokigo | storst |
Testfastigheter tas fram av Claude i eftermiddag (ko 694, 2 kandidater per kommun via den egna fastighetssokningen lokalt), Max godkanner med ett klick.

## Fas C - resten efter storlek och villor
Rangordning (ko 694): SCB, antal lagenheter i smahus per kommun (BO0104) + folkmangd; 0180 exkluderad; redan klara bort. Samma plattform (Sokigo ByggR ca 91 st, Open ePlatform ca 30) grupperas sa att en kartlaggning blir mall for nasta.

## Kvallen 2026-11-29 (forslag)
Ca 20 min per kommun. Realistiskt: Are + 3-5 niva 2-luckor (~1,5-2 h). Fas B startar nar A3 ar klar (troligen nasta kvall).

## Max beslutar
1. Tid i kvall (BankID-inloggningar kraver dig vid datorn).
2. Godkann testfastigheterna (lista kommer i eftermiddag).
3. Upplands-Bro och andra blankettkommuner: kartlagg blanketten utan BankID (Claude ensam) - ja/nej.
