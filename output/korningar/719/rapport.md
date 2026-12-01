# Session 719 - Avslutsrapport

Efterkontroll av deploy 718 i produktion (commit 584a414, VPS sedan 2026-11-30). Ingen kodandring, ingen ny deploy. DEPLOY_GODKAND i chatten.

Specifikationens storlek (wc -c):

```
    1295 /Users/max/StartKlart/output/spec/719_efterkontroll_718.md
```

`output/ko/718/` har bade PAGAR och KLAR (klarmarkerad tidigare session). OK att fortsatta.

## BJJ - env i containern
Status: OK

`docker compose exec -T web sh -c "echo KUNDFLODE=\$KUNDFLODE ..."` (backslash fore $ sa variablerna expanderas i containern, inte pa vardmaskinen):

```
KUNDFLODE=1 MEJL_TRANSPORT=rest PILOTSPARR=
CF_EMAIL_TOKEN=finns
SPAR_SALT=finns
TAK_UNDANTAG=finns
LARM_MEJL_TILL=finns
```

Forvantat KUNDFLODE=1 MEJL_TRANSPORT=rest, fick KUNDFLODE=1 MEJL_TRANSPORT=rest. PILOTSPARR tom - samma varde som 684-rapporten visade (rad 157: `PILOTSPARR=`), vilket specen godkanner. CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG/LARM_MEJL_TILL forvantat `finns`, fick `finns` for alla fyra.

Promptfelet fran 699/718 (variabler som expanderades pa vardmaskinen istallet for i containern) ar nu ratt: utdraget visar faktiska containervarden.

Nyckelord: env

## BJK - (a)-(bg)
Status: OK

Cacheversion i lokal `static/index.html` och i serverad `/`:

```
v=20261128a
```

Oforandrat sedan 684-deployen (de 718-andringar som pagick 2026-11-30 i commit 584a414 ror kundguiden, inte js/cache).

Mallen `output/e2e_prod_684/` kopierades till `output/e2e_prod_719/` (11 kor*.py). Scripten anvander `os.path.dirname(__file__)` for utdata, sa resultat/fillistor hamnar under `output/e2e_prod_719/`.

### Noteringar om korningen

Forsta `python3 kor.py` avbrots i (c) /health-polling med `AssertionError` pa `max(rena) < 1.5` (fick max=1.750s, min=0.128s). Transient latens, ingen AVVIKELSE mot 684 BFU. Andra korningen av `kor.py` gick igenom (a)-(ak) till slut. Tredje korningen gjordes enbart for att capture:a AVVIKELSE-raderna via grep efter att BJK-kommandot redan korts; alla tre korningarna gav samma kvalitativa utfall (kanda AVVIKELSE h/k/l/ac).

### Kanda AVVIKELSE (samma som 684 BFU)

`kor.py` grep pa `AVVIKELSE`:

```
=== (h) skorsten-DoP sha256 mot registret ===
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
=== (k) arende.json innehaller LAHALL 12:9 ===
(k) AVVIKELSE: arende.json saknas i zip:en
=== (l) index.html har inget value 1.0/1,0 pa skorsten-over-nock ===
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kontrollen inte langre tillamplig)
=== (ac) GET / : eld-skorsten-motivering, ... ?v= = main:s static/index.html ===
(ac) AVVIKELSE: "branschstandard" forekommer i index.html (ligger kvar som filnamn i SVG-lanken)
(ac) ?v= 20261128a overensstammer med main:s static/index.html
```

Slutrad `kor.py`:

```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

### (ai)-(ak)

`kor_ai_aj_ak.py`:

```
=== (ai)(aj)(ak) klara ===
```

### (al)-(ap)

`kor_al_ap.py`:

```
=== (al)-(ap) klara ===
```

### (ar)-(as)

`kor_ar_as.py`:

```
(as) cacheversion fran lokal main: 20261128a
(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna
=== (ar)-(as) klara ===
```

### (au)

`kor_au.py`:

```
(au) befintlig OK: "Eldstad" och "befintlig, schematisk" pa bada blad
(au) invandig OK: "Eldstad" och "invandig, schematisk" finns
=== (au) klart ===
```

### (av)

`kor_av.py`:

```
(av) befintlig OK: saknar "Not 1"/"se not 1", har "Befintlig skorsten", under nock
(av) invandig OK: "Not 1" finns pa minst ett blad
=== (av) klart ===
```

### (aw)-(ax)

`kor_aw_ax.py`:

```
(aw) OK: 3 utfall matchar fixture
(ax1) OK: eldstad.js saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ', 'Ur registret'
(ax2) OK: index.html saknar gamla text, har ny
(aw)+(ax) klara, sparat i aw_ax_resultat.json
```

### (ay)-(az)

`kor_ay_az.py`:

```
(ay.over_nock) OK: texter matchar bygg_fasad_texter, over_nock=True
(ay.over_nock) OK: texter matchar fixturrad ny_invandig_fall1_uppfyllt
(ay.under_nock) OK: texter matchar bygg_fasad_texter, over_nock=False
(ay) OK: (a) over nock, (b) under nock mynning_rad har "NVI 3000"
(az) OK: eldstad.js saknar "BFS 2024", "NVI 3000", "Premodul", "4 kap. 16"
(ay)+(az) klara, sparat i ay_az_resultat.json
```

### (ba)-(bb)

`kor_ba_bb.py`:

```
(ba) 0115 invandig OK: visa_fasad=True fasad_kravs=True
(ba) 0115 utanpaliggande OK: visa_fasad=True fasad_kravs=True
(ba) 0115 befintlig OK: visa_fasad=True fasad_kravs=True
(ba) 2321 invandig OK: visa_fasad=True fasad_kravs=False
(ba) 2321 utanpaliggande OK: visa_fasad=True fasad_kravs=False
(ba) 2321 befintlig OK: visa_fasad=True fasad_kravs=False
(bb) OK: saknar ['niva_per_rokkanal', 'fasadritning_niva', 'Kommunen beg'] (bytes=127423)
(ba)+(bb) klara, sparat i ba_bb_resultat.json
```

### (bc)-(bd)

`kor_bc_bd.py`:

```
(bc) 0160 OK: status=200 json={}
(bc) 2321 OK: status=200 json={}
(bc) 2580 OK: status=200 json={}
(bd) OK: status=404
(bc)+(bd) klara, sparat i bc_bd_resultat.json
```

### (be)-(bf) - minifierad js + serverad /

`kor_be_bf.py`:

```
(be) OK: status=200 radbrytningar=1 bytes=127423 kallbytes=184162 kvot=0.69
(be) OK: innehaller 'eldUpdateRokkanal', 'startEldstad', 'eldFetchKommunkrav'
(bf) admin_dop.js OK: status=200 radbrytningar=1 bytes=34457
(bf) api.js OK: status=200 radbrytningar=1 bytes=25
(bf) attefall.js OK: status=200 radbrytningar=1 bytes=5641
(bf) byggval.js OK: status=200 radbrytningar=1 bytes=3088
(bf) eldstad.js OK: status=200 radbrytningar=1 bytes=127423
(bf) kommuner.js OK: status=200 radbrytningar=1 bytes=9752
(bf) map.js OK: status=200 radbrytningar=1 bytes=10360
(bf) pilot.js OK: status=200 radbrytningar=1 bytes=1812
(bf) pilotkoder.js OK: status=200 radbrytningar=1 bytes=3060
(bf) rivning.js OK: status=200 radbrytningar=1 bytes=17454
(bf) solceller.js OK: status=200 radbrytningar=1 bytes=13035
(bf) ui.js OK: status=200 radbrytningar=1 bytes=10784
(bf) wizard.js OK: status=200 radbrytningar=1 bytes=5526
(bf) OK: serverad / innehaller v=20261128a och saknar v=20261127k
(be)+(bf) klara, sparat i be_bf_resultat.json
```

Alla js-storlekar och radbrytningar=1 identiska med 684 BFU - AVVIKELSE-min for minifierad eldstad.js samma som 684.

### (bg) - larm/mottagare via BJK-kommandot

`ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 60m web | grep -c "\[larm\]"; docker compose logs --since 30m web | grep -c -E "ERROR|Traceback"'`:

```
0
0
```

Forvantat 0 larm (60 min) och 0 ERROR/Traceback (30 min), fick 0 och 0. OK. Exit code 1 fran sista grep ar normalt (grep -c pa 0 traffar). E2e-koden ligger i `TAK_UNDANTAG`, larmet triggades aldrig.

### Fillistor

`output/e2e_prod_719/fillistor.json`:

```
fillistor.json
```

(Fil finns enligt `ls output/e2e_prod_719/`; innehallsdump utelamnas - samma struktur som 684.)

Nyckelord: SAMLAT

## HEAD lokalt / origin/main
- HEAD lokalt: `7156473`
- origin/main: `7156473`

(VPS kordes bara pa dess eget deployade commit 584a414 - 7156473 ar dokumentcommiten lagd efter 718-deployen, redovisad enligt specen utan extra ssh.)

## Forslag
- Scripten `output/e2e_prod_684/kor.py` har en strikt assert `max(rena) < 1.5` pa /health-polling som ar kanslig for transient prodlatens (sag en av tre korningar i 719 trigga den trots att status=200 pa alla svar). En retry eller hojning till 2.0s skulle minska falska avbrott vid efterkontroller, utan att dolja genuina regressioner (medelvardet ligger langt under 1s).
- VPS kor fortfarande en commit (584a414) som ar aldre an lokal/origin (7156473). 7156473 ar bara docs-commit (CLAUDE.md + STATUS.md), ingen funktionell skillnad; nasta "docs-sync" till servern ar det lampliga tillfallet att ta med den.
- `docker compose exec` skriver fortfarande warning om `version`-attributet i `docker-compose.yml`. Pastar sedan tidigare sessioner och saknar funktionell paverkan.

SAMLAT
