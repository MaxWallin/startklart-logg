# Session 727 - Efterkontroll deploy 726b i produktion

726b deploadade 422daa2 (VPS 589e824 docs). Env-kontrollen och (bj) klar i 726b. Denna session kor bara (a)-(bg) som 701 BHL, mall `output/e2e_prod_701/`. Ingen kodandring, ingen deploy, inga mejl, ingen ssh (undantag mot 701, per spec).

## BKE - (a)-(bg)
Status: OK

`output/e2e_prod_727/kor*.py` (requests, cacheversion `20261128a`, mall `output/e2e_prod_701/`).

(a)-(ak) via `kor.py` och `kor_ai_aj_ak.py`:

```
=== (a)-(ag) klara, (k)=AVVIKELSE, (n) OK ===
```

AVVIKELSE enligt kanda (701/684/682):

```
(h) AVVIKELSE: inget dop_sha256 eller dop_url i modeller-API
(k) AVVIKELSE: arende.json saknas i zip:en
(l) AVVIKELSE: faltet eld-skorsten-over-nock borttaget av 567 (kontrollen inte langre tillamplig)
(ac) AVVIKELSE: "branschstandard" forekommer i index.html (ligger kvar som filnamn i SVG-lanken)
```

(ai)(aj)(ak) via `kor_ai_aj_ak.py`:

```
=== (ai)(aj)(ak) klara ===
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

(bg) EJ KORD: specen forbjuder ssh i session 727 ("ingen kontakt med servern utover HTTPS mot produktionens publika adress"). (bg) i 701 BHL krav ssh mot `docker compose logs`. Larm/mottagare kan inte las utan ssh fran denna session.

Fillistor i `output/e2e_prod_727/fillistor.json`:

```
    4863 /Users/max/StartKlart/output/e2e_prod_727/fillistor.json
```

Skillnad mot 701 (diff `fillistor.json` 701 vs 727):

```
34a35
>       "5_Prestandadeklaration_skorsten.pdf",
70a72
>       "6_Prestandadeklaration_skorsten.pdf",
```

FORVANTAD (foljer av 720 produktbladsregeln):
- 0162 zip far `5_Prestandadeklaration_skorsten.pdf` - `startklart/data/kommuner/0162.json:52-60` (Broschyr-bilagan tog in `dop_skorsten` i 422daa2).
- 0186 zip far `6_Prestandadeklaration_skorsten.pdf` - `startklart/data/kommuner/0186.json:63-95` (Produktinformation/Prestandadeklaration ombalanserat i 422daa2).

Inga ovriga skillnader mot 701-fillistor. Samma AVVIKELSE (h/k/l/ac), samma AVVIKELSE-min (minifierad `eldstad.js` 127423 bytes), cacheversion `20261128a` i serverad `/` och alla 13 js-filer. Alla (a)-(bf) OK.

Nyckelord: SAMLAT

## HEAD lokalt / origin / VPS
- HEAD lokalt: `589e824`
- origin/main: `589e824`
- VPS: ej kontrollerad (ingen ssh enligt spec); 726b deploade `422daa2` innan VPS docs-commit `589e824`.

## Forslag
- Specen for 727 forbjuder ssh men begar anda (bg) via ssh i mallen 701 BHL. (bg) har darfor EJ KORD. Overvag att antingen ge 727-specen en explicit ssh-rad (som 701) eller droppa (bg) ur rapportraden - just nu gar det inte att verifiera larm/ERROR-fonstret efter 726b fran denna session.
- Skillnaderna mot 701-fillistor (0162 `dop_skorsten`, 0186 Produktinformation-ombalansering) ar exakt det 720-commiten `422daa2` dokumenterar; inga andra zip-forandringar syns i produktion. Ingen regression visar sig.
- `cacheversion=20261128a` ar oforandrad sedan 701 - inga nya js-forandringar nadde produktion mellan 701 och 727.
- Migration `006_doktyp_produktblad.sql` ligger fortfarande okord i produktion (`CLAUDE.md` Produktion). Bor planeras in med DEPLOY_GODKAND nar omfattningen matchar.
