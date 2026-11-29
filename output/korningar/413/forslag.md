Lägg till spärr också mot `ssh-agent`-kommandon och `aws configure`-lignende utmatning av hemligheter (risk: samma läckfall men via andra hjälpprogram; nytta: bredare täckning).
Spegla detekteringsreglerna i `scripts/k.sh` så att det blockerar även om hooken kringgås (risk: dubbelspärr men täcker scenariot där hooken inte är laddad; nytta: försvar på djupet).
Loggrotera `claude*.jsonl` + `logs/k.log` så att tidigare token-läckage från session 410 skrivs över snabbare (risk: minskar granskningsmöjligheter; nytta: minskar fönster för läckage).
HEAD lokalt: `d2fea6de11c811c95c183e71de5085a2da3b8abb`
origin/main: `d2fea6de11c811c95c183e71de5085a2da3b8abb`
VPS: ej kontrollerad
