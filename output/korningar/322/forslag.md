Rensa gamla ASCII-strängar som är kvar i `static/js/eldstad.js:708` (`': yttervagg ' + Math.round(d * 100)`) om texten är användarsynlig; samma stavningsregel bör gälla där. Nytta: enhetlig stavning i UI; risk: liten (JS-strängar är ASCII i resten av filen).
`tests/test_steg3_nara_yttervagg.py` innehåller fortfarande ASCII-vagg i strängar som visas för kund (`är vaggen av brännbart material`). Nytta: samma; risk: hooken spärrar tester under tests/ utan Tillåtna teständringar-rad.
HEAD lokalt: d21df4d4ffca02da39c558132fd7358f1017aa1d
origin/natt/2026-10-29: d21df4d4ffca02da39c558132fd7358f1017aa1d
origin/main: 0d08dc68605a85a3accadb1d6ab529242c0382f5
VPS: ej kontrollerad.
