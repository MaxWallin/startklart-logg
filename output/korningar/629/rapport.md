# 629 - Steg 0 backup: nattlig push till privat repo startklart-logg

## AXJ - repo och kontroll
STOPP (repot svarar HTTP 200 anonymt - inte privat).

Nyckelord: privat

1. git remote get-url origin i /Users/max/StartKlart:
```
https://github.com/MaxWallin/StartKlart.git
```
Agare bekraftad: MaxWallin. Mal-repo enligt spec: https://github.com/MaxWallin/startklart-logg.git.

2. Anonym kontroll av att repot ar privat:
```
$ curl -s -o /dev/null -w '%{http_code}' https://github.com/MaxWallin/startklart-logg
200
```
Extra verifiering (foljer redirect + GitHub API):
```
$ curl -sL -o /dev/null -w 'status=%{http_code} url=%{url_effective}\n' https://github.com/MaxWallin/startklart-logg
status=200 url=https://github.com/MaxWallin/startklart-logg

$ curl -s -H 'Accept: application/vnd.github+json' -o /dev/null -w '%{http_code}\n' https://api.github.com/repos/MaxWallin/startklart-logg
200
```
Forvantat 404 (privat). Fick 200 pa bade HTML-sidan och API. Spec AXJ.2: "Ger den 200: STOPP (publikt repo, inget pushas)." STOPP.

3. Klon till /Users/max/StartKlart-logg: EJ KORD (STOPP i AXJ.2). Mappen existerar inte:
```
$ ls -la /Users/max/StartKlart-logg
ls: /Users/max/StartKlart-logg: No such file or directory
```

## AXK - skript
EJ KORD (STOPP i AXJ.2 - inget pushas forran repot ar privat). scripts/natt/push_logg.sh inte skapad.

Nyckelord: push_logg

## AXL - nattlig korning
EJ KORD (STOPP i AXJ.2 - ingen plist skapad eller laddad). scripts/launchd/ existerar inte, ingen launchctl-anrop gjord.

Nyckelord: launchctl

## AXM - avslut
EJ KORD (STOPP i AXJ.2 - ingen commit, ingen push). Inga filer skapade eller andrade i huvudrepot.

Nyckelord: SAMLAT

## Forslag
- Max gor repot https://github.com/MaxWallin/startklart-logg privat i GitHub-installningarna (Settings -> Danger Zone -> Change visibility -> Make private). Verifiera efterat med anonym `curl -s -o /dev/null -w '%{http_code}' https://github.com/MaxWallin/startklart-logg` -> ska ge 404.
- Nar repot ar privat: kor om session 629 med samma spec. AXJ.2 passerar da och resten (klon, skript, plist, commit) kan utforas.
- Alternativt: byt namn pa repot till ett nytt privat repo och uppdatera URL i spec innan omkorning.

## HEAD
```
HEAD main         : 34fc6faa8f122932230e8f6f745c60167271d127
origin/main       : 34fc6faa8f122932230e8f6f745c60167271d127
git branch --show-current : main
VPS               : ej kontrollerad
```

SAMLAT
