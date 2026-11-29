**Kartlägg `ovriga_typeOfBuilding` och `attachments_page` för 0115/0117/0162** via Max BankID + ByggR-dump. Nytta: ersätter de generiska texterna i steg 2 (0115/0162) och bekräftar Österåkers exakta radiotext (katalogsidans `Rivningslov eller marklov` kan avvika från formulärets); möjliggör ombudsmodell. Risk: engångsarbete per kommun.
**Lägg till pilotrutan (`#rv-pilot-info`) i rivningsflödet** — fortfarande kvar som förslag från 244. Rivningens wizard saknar pilotrutan som eldstadsflödet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
**Hooken bör acceptera `run_in_background` när prompten uttryckligen ber om det** (ex. spec:n "starta ... med Bash-verktygets run_in_background"). Nytta: speck-styrda bakgrundskörningar fungerar som planerat; mindre risk att behöva kringgå spärren med nohup. Risk: hooken måste läsa prompten likadant som för produktionskommandon.
HEAD lokalt: `f684cd47756484caf65331425d146fee96045249`
origin/main: `f684cd47756484caf65331425d146fee96045249`
VPS: ej kontrollerad.
