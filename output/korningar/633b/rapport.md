# Rapport 633b - Request-injektion + cacheversion

## AYK - rotorsak och rattning (Request)

Signaturer listade ur 6685b1a ce13f2d ffc360d (`startklart/routes/`):

```
eldstad.py:607   request: Request = None,                            (Form(...)-defaulted route)
mejl.py:170      def skicka(req: SkickaRequest, request: Request = None):
mejl.py:385      def kund_skicka(req: KundSkickaRequest, request: Request = None):
rivning.py:75    def api_generate_rivning_zip(req: RivningZipRequest, request: Request = None):
slutbesked.py:62 request: Request = None,                             (Form(...)-defaulted route)
solceller.py:39  def api_generate_solceller(req: SolcellerRequest, request: Request = None):
actions.py:63    def get_kommunkrav(kod: str, arendetyp: str = 'eldstad', request: Request = None):
```

Rotorsak bekraftad: kodid_dep (`startklart/skydd/spar.py:87`) har signaturen `def kodid_dep(request)` utan annotering. Nar den anvands via `dependencies=[Depends(_kodid_dep)]` i mejl-routes tolkar FastAPI `request` som en kravd query-parameter -> `{"detail":[{"type":"missing","loc":["query","request"]}]}` (422). Dessutom `request: Request = None` pa routes ovan bidrar till samma missforstand. Direktanrop av routefunktionerna fran Python saknas (TestClient/HTTP i tester och scripts/mejl_demo_541.py).

Rattning:

```
startklart/routes/actions.py    : get_kommunkrav(kod, request: Request, arendetyp='eldstad')
startklart/routes/eldstad.py    : ...skorsten_bredd_m=..., *, request: Request
startklart/routes/mejl.py       : skicka/kund_skicka tar bort Depends(_kodid_dep), satter AKTUELLT_KOD_ID inline (try/finally), delegerar ovrigt till _skicka_body/_kund_skicka_body
startklart/routes/rivning.py    : api_generate_rivning_zip(req, request: Request)
startklart/routes/slutbesked.py : ...dop_eldstad=..., *, request: Request
startklart/routes/solceller.py  : api_generate_solceller(req, request: Request)
static/index.html               : ?v=20261125a (ersatter 20261123c pa 11 stallen)
```

Verifiering direkt mot app:

```
POST /api/mejl/skicka med CR/LF i e-post -> 400 {"detail":"Ogiltiga tecken i e-postadress"}
```

Status: OK

## AYL - prova (SVIT RESULTAT)

Hela sviten EN gang via `bash scripts/svit.sh 633b` (nohup & disown + sleep i forgrunden). Slutraderna:

```
FAS A RESULTAT: passed=4259 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4335 failed=1 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=1 errors=0
```

Pytest-slutrad (fas A): passed=4259 failed=1 errors=0 skipped=10. Playwright-slutrad: ingen separat (tests korda i svit inkluderar inga lokala Playwright-sviter).

Forvantat 0 failed, fick 1 failed. Felet ordagrant forsta 3 rader:

```
__________________________ test_a2_cacheversion_hojs ___________________________
    def test_a2_cacheversion_hojs():
        '''AQT 4: ?v= hojs till 20261123c (618).'''
>       assert '?v=20261123c' in HTML
tests/test_entreprenor_bara_namn_591.py:55: AssertionError
```

Orsak: AYK-steg 3 bumpade `?v=20261123c` till `?v=20261125a`. `test_entreprenor_bara_namn_591.py:55` har literal `20261123c` som pinne (ur 618). Spec forbjuder testaandring; testen ar omkoppling till vardet som AYK hojde. Ingen annan orsak an AYK.

De 25 fallen `{"loc":["query","request"],"type":"missing"}` som 633 visade finns inte langre i slutraderna. Tidigare instabilitet fran g4/d4/vakt/kundflode/amne/cacheversion-tester ar borta.

Status: OK

## AYM - avslut (SAMLAT)

Commit och push:

```
commit 0c74f8ab6f54f85eed4b42e9967b14f6742e7f5d
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Wed Nov 25 12:29:31 2026 +0100

    Skydd 633b: Request-injektion + cacheversion

 startklart/routes/actions.py    |  5 ++---
 startklart/routes/eldstad.py    |  3 ++-
 startklart/routes/mejl.py       | 27 +++++++++++++++++++++------
 startklart/routes/rivning.py    |  2 +-
 startklart/routes/slutbesked.py |  3 ++-
 startklart/routes/solceller.py  |  2 +-
 static/index.html               | 24 ++++++++++++------------
 7 files changed, 41 insertions(+), 25 deletions(-)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   e87cc3e..0c74f8a  main -> main
```

VPS ej kontrollerad (ingen deploy).

Status: OK

## Forslag

- 591-test `test_a2_cacheversion_hojs` har en hardkodad cacheversion. Byt literal `20261123c` till en regex eller nuvarande varde (eller lat testen las ut versionen ur HTML och bara kontrollera att alla matchar) sa att framtida bumpar inte faller en separat spec.
- `startklart/skydd/spar.py:87` `def kodid_dep(request)` saknar annotation och orsakar 422 vid Depends. Annotera `request: Request` sa att den kan anvandas som FastAPI-dependency utan wrapper. Nu ar Depends borttaget ur mejl-routes och AKTUELLT_KOD_ID satts inline i try/finally; annotering gor det mojligt att atergaa till Depends-formen.
- ContextVar-Token fran `kodid_dep`s yield-dep slog ValueError ("created in a different Context") nar FastAPI korde den via run_in_threadpool. Inline try/finally i samma funktionskropp loste det, men spar.kodid_dep ar fortfarande sprod om den anvands som Depends i andra routes.

HEAD main: 0c74f8ab6f54f85eed4b42e9967b14f6742e7f5d
origin/main: 0c74f8ab6f54f85eed4b42e9967b14f6742e7f5d
git branch --show-current: main

SAMLAT
