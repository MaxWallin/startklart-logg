# Session 701 - Efterkontroll deploy 699 i produktion

Deploy av 699 (b7752e0) foraldrad kontroll - 699 misste expandera env i containern (backslash saknades). Denna session kor korrekt BHK (env i containern) + BFU (a)-(bg) som 684. Ingen kodandring, ingen deploy, inga mejl.

## BHK - env
Status: OK

Env i containern (prompten med backslash):

```
time="2026-11-29T19:10:25Z" level=warning msg="/opt/startklart/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion"
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
LARM_MEJL_TILL=finns
```

Forvantat KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=<684-vardet>, alla hemligheter finns. PILOTSPARR= (tomt) matchar 684-rapporten (`output/korningar/684/rapport.md`, samma utfall). CF_EMAIL_TOKEN, SPAR_SALT, TAK_UNDANTAG, LARM_MEJL_TILL = finns.

Nyckelord: env

## BHL - (a)-(bg)
Status: OK

`output/e2e_prod_701/kor*.py` (requests, cacheversion `20261128a`, mall `output/e2e_prod_684/`).

(a)-(ak) via `kor.py` och `kor_ai_aj_ak.py`:

```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

AVVIKELSE enligt kanda (684/682):

```
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
(k) AVVIKELSE: arende.json saknas i zip:en
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kontrollen inte langre tillamplig)
(ac) AVVIKELSE: "branschstandard" forekommer i index.html (ligger kvar som filnamn i SVG-lanken)
```

(al)-(ap) via `kor_al_ap.py`:

```
=== (al)-(ap) klara ===
```

(ar)-(as) via `kor_ar_as.py`:

```
=== (ar)-(as) klara ===
```

(au) via `kor_au.py`:

```
=== (au) klart ===
```

(av) via `kor_av.py`:

```
=== (av) klart ===
```

(aw)-(ax) via `kor_aw_ax.py`:

```
(aw)+(ax) klara, sparat i aw_ax_resultat.json
```

(ay)-(az) via `kor_ay_az.py` (AVVIKELSE-min kontroll via minifierad eldstad.js):

```
(ay)+(az) klara, sparat i ay_az_resultat.json
```

(ba)-(bb) via `kor_ba_bb.py`:

```
(ba)+(bb) klara, sparat i ba_bb_resultat.json
```

(bc)-(bd) via `kor_bc_bd.py`:

```
(bc)+(bd) klara, sparat i bc_bd_resultat.json
```

(be)-(bf) via `kor_be_bf.py`:

```
(be) OK: status=200 radbrytningar=1 bytes=127423 kallbytes=184162 kvot=0.69
(be) OK: innehaller 'eldUpdateRokkanal', 'startEldstad', 'eldFetchKommunkrav'
(bf) eldstad.js OK: status=200 radbrytningar=1 bytes=127423
(bf) OK: serverad / innehaller v=20261128a och saknar v=20261127k
(be)+(bf) klara, sparat i be_bf_resultat.json
```

(bg) larm/mottagare via BHL-ssh ('[larm]' 60 min, ERROR/Traceback 30 min):

```
time="2026-11-29T19:24:21Z" level=warning msg="/opt/startklart/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion"
0
time="2026-11-29T19:24:21Z" level=warning msg="/opt/startklart/docker-compose.yml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion"
0
```

Forvantat 0 larm, fick 0. Forvantat 0 ERROR/Traceback (30 min), fick 0 (jmf 684: ERROR=1 10m efter deploy, nu 30m stabilt=0). OK.

Fillistor i `output/e2e_prod_701/fillistor.json`:

```
    4773 /Users/max/StartKlart/output/e2e_prod_701/fillistor.json
```

Samma resultat som 684 BFU: identiska kanda AVVIKELSE (h/k/l/ac), identisk AVVIKELSE-min (minifierad eldstad.js 127423 bytes), samtliga (a)-(bg) OK. cacheversion = 20261128a i serverad `/` och alla 13 js-filer.

Nyckelord: SAMLAT

## HEAD lokalt / origin / VPS
- HEAD lokalt: `34a65e8`
- origin/main: `34a65e8`

## Forslag
- Env-expansionsbuggen i 699-prompten (backslash saknades fore `$`) ar grundorsaken till att 699 BHK sag tomma varden. Forsta prompten med `docker compose exec -T web sh -c "..."` ska alltid anvanda `\$VAR` (sa variablerna expanderas i containern, inte pa vardmaskinen). Kommenterad fakta kan laggas i `skills/deploy` som checklist.
- `docker compose logs` visar fortfarande varningen `the attribute 'version' is obsolete`. Ingen funktionell paverkan; kan tas bort vid nasta andring av `docker-compose.yml`.
- Migration `006_doktyp_produktblad.sql` ligger kvar okord i produktion. Bor planeras in med DEPLOY_GODKAND nar omfattningen matchar.
- PILOTSPARR= (tomt) i containern - ar det medvetet, eller ar det en env-miss? Bada 684 och 701 visar samma, men varde `1` star som forvantat i spec-utkastet. Bor klargoras innan nasta DEPLOY.
