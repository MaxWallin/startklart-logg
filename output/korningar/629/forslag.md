Max gor repot https://github.com/MaxWallin/startklart-logg privat i GitHub-installningarna (Settings -> Danger Zone -> Change visibility -> Make private). Verifiera efterat med anonym `curl -s -o /dev/null -w '%{http_code}' https://github.com/MaxWallin/startklart-logg` -> ska ge 404.
Nar repot ar privat: kor om session 629 med samma spec. AXJ.2 passerar da och resten (klon, skript, plist, commit) kan utforas.
Alternativt: byt namn pa repot till ett nytt privat repo och uppdatera URL i spec innan omkorning.
