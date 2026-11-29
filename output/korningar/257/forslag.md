(C) BankID-meningen i rivningens pilotruta kan levereras i nasta
session som en specpunkt dar prompten uttryckligen listar
`tests/test_rivning_pilotruta_227.py` under "Tillatna
testandringar:" sa att `_MAX_TEXT`-konstanten och de tva
assertionerna kan uppdateras samtidigt som JS andras. Nytta: oppnar
for sessionens egentliga mal utan att bryta testregeln. Risk: en
specpunkt till som Max maste skriva.
Laddningsindikatorns inlineade CSS kan brytas ut till en
`.rv-ortofoto-laddning`-klass i `static/css/main.css` i en senare
stadaresession om fler kartlagers-overlays behovs. Nytta: enklare
styling, lattare att andra. Risk: inlined CSS fungerar som den ar;
tjanar lite pa att vanta tills behov uppstar.
HEAD lokalt: `4001fde894080fb17b86b94b18c344ac9fcfbb4c`
origin/main: `4001fde894080fb17b86b94b18c344ac9fcfbb4c`
VPS: ej kontrollerad.
