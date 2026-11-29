# Rapport 641 — Kartlaggning: eldstadens invandiga placering syns inte i fasadritningen

Startlage: HEAD `fb740a0`, origin/main = `fb740a0`, kon 639d har `AVBRUTEN` (rutin ok, inget andras). Ingen kod andras, inget committas, ingen deploy, ingen natverk mot servern/VPS/prod, inga mejl, ingen Neon-skrivning. Lokal server ej startad (port 8041 aldrig uppbunden).

Spec-storlek verifierad:

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/641_eldstad_invandig_syns_inte.md
    2844 /Users/max/StartKlart/output/spec/641_eldstad_invandig_syns_inte.md
```

Ko-status innan start:

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/639d/
AVBRUTEN
DEPLOY_GODKAND.anvand
KOR
PAGAR
fortsatt.md
prompt.md
```

AVBRUTEN finns → ingen STOPP.

## BAZ — aterskapa och hitta forsta commit. Status: OK

Nyckelord: forsta.

Referens for vad som ska synas: `output/korningar/562c/bilder/lahall_med_amatt_1_5_mot_nock_F-02.png` (streckad "Eldstad" + "Rökkanal (invändig, dold)" + "A-mått 1,50 m") och `output/korningar/574/bilder/LAHALL_innervagg_3_Fasadritning_sida2.png` (samma inre element, utan A-matt, "schematisk" i stallet for "dold"). Lasta via Read-verktyget.

Worktrees skapade for de sju deploy-commits spec'en listar:

```
$ for h in aadd9ec 0bec146 fb207d8 cbdd0c2 1b9edf2 c9f9202 7ed4ec6; do
    git -C /Users/max/StartKlart worktree add --detach /tmp/sk641_$h $h
  done
Preparing worktree (detached HEAD aadd9ec)  HEAD is now at aadd9ec Profillasare via las_profil (635c)
Preparing worktree (detached HEAD 0bec146)  HEAD is now at 0bec146 Test 591 foljer cacheversionen (633d)
Preparing worktree (detached HEAD fb207d8)  HEAD is now at fb207d8 Fastighetsnamn ur Lantmateriet (623 AWM)
Preparing worktree (detached HEAD cbdd0c2)  HEAD is now at cbdd0c2 Tester foljer Not 1 (619b)
Preparing worktree (detached HEAD 1b9edf2)  HEAD is now at 1b9edf2 Slutfor 614b, Are blankett + LIEN 3:18 (615c)
Preparing worktree (detached HEAD c9f9202)  HEAD is now at c9f9202 Regelgaranti: NVI 3000-text kand forekomst (609b)
Preparing worktree (detached HEAD 7ed4ec6)  HEAD is now at 7ed4ec6 Test 475 stabil / NVI-rad (599)
```

Payload byggd i `output/kartlaggning_641/gen641.py` fran Lahall-polygonen i `output/e2e_prod_636/kor.py` (inga pilotkoder, ingen natverk). `rokkanal_typ=invandig`, placement px=10.34 py=1.71, ingen genomforing (motsvarar "ny invandig skorsten, rakt ovanfor eldstaden"). Kort direkt mot `startklart.generators.fasadritning.rita_fasadritning` i varje worktree + HEAD:

```
$ for h in aadd9ec 0bec146 fb207d8 cbdd0c2 1b9edf2 c9f9202 7ed4ec6; do
    LM_CLIENT_ID=x LM_CLIENT_SECRET=x python3 output/kartlaggning_641/gen641.py /tmp/sk641_$h output/kartlaggning_641/$h
  done
HEAD:    {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
aadd9ec: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
0bec146: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
fb207d8: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
cbdd0c2: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
1b9edf2: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
c9f9202: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
7ed4ec6: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
```

`LM_CLIENT_ID=x` behovs i worktrees eftersom `.env` ligger bara i `/Users/max/StartKlart` — `dotenv.find_dotenv` fran worktrees hittar ingen fil. Dummy-varde triggar ingen kalla mot Lantmateriet.

Bevis per commit (lagrade under `output/kartlaggning_641/<hash>/`):
- `forhandsvisning.png` (combined F-01 + F-02, dpi=150) — visar Eldstad-rektangel + lodrat streckad linje + "Rökkanal (invändig, schematisk)"-text inne i byggnadspolygonen bade pa F-01 och F-02.
- `production_sida1.png`/`production_sida2.png` (produktions-PDF per blad, dpi=120).
- `production_sida1.txt`/`production_sida2.txt` (extraherad PDF-text).
- `meta.json` (byggmatt, placement, flaggor).

Dessutom 10 varianter (sadeltak/pulpettak/platt/valmat × placering mitten/hornen/eavesen) i `output/kartlaggning_641/variations/`:

```
langd=12.40 bredd=8.70
a_hog_px_py sxm=12.19 sym=0.24 {'rokk': True, 'eld': True}
b_lag_px_py sxm=10.27 sym=8.36 {'rokk': True, 'eld': True}
c_mitten    sxm=9.19  sym=3.55 {'rokk': True, 'eld': True}
d_vid_hornet sxm=5.47 sym=4.34 {'rokk': True, 'eld': True}
e_platt_tak sxm=9.19  sym=3.55 {'rokk': True, 'eld': True}
f_pulpettak sxm=9.19  sym=3.55 {'rokk': True, 'eld': True}
g_valmat    sxm=9.19  sym=3.55 {'rokk': True, 'eld': True}
h_mansard   FAIL ValueError('Okänd takform: mansard')
i_lag_vagg  sxm=9.19  sym=3.55 {'rokk': True, 'eld': True}
j_hog_vagg_nock_lag sxm=9.19 sym=3.55 {'rokk': True, 'eld': True}
```

**Forsta deploy-commit dar det saknas: INGEN.** Alla sju ritar Eldstad+rokkanal korrekt for Maxs fall. "Eldstad och rokkanal ritas alltid" lades in i `f097197` (567c, 2026-11-19), fore aldsta provade deploy-commit `7ed4ec6` (2026-11-22). Manuell bisect inom intervallet behovdes darfor inte — det finns ingen forsta-saknad-commit att hitta.

## BBA — orsak och forslag. Status: AVVIKELSE

Nyckelord: orsak.

**Forvantat:** att en av de sju deploy-commits tappar Eldstad+rokkanal.
**Fick:** alla sju ritar Eldstad+rokkanal korrekt (se BAZ).

Orsak i backend-koden kan inte pekas ut — den finns inte dar i de scenarier jag reproducerat. Mojliga rotorsaker (ingen bevisad):

1. **Frontend / rokkanal-radioval.** `static/js/eldstad.js:3104-3105` default:ar till `rokkanal_typ=befintlig`:
   ```
   var rk = document.querySelector('input[name="rokkanal"]:checked');
   fd.append('rokkanal_typ', rk ? rk.value : 'befintlig');
   ```
   `static/index.html:681` har `befintlig` som forval (`checked`). Fasadritning.py:1607 (`if not utanpa and not befintlig:`) hoppar hela Eldstad+rokkanal om `rokkanal_typ=befintlig`. Om mobilbrowsern cachat en aldre eldstad.js, eller om radion inte propagerat till DOM nar forhandsvisa anropades, forklarar det tomma byggnader.
2. **Visuell skalning.** Eldstad = 0,50 x 1,0 m. Skala 1:50 pa A3 → ~10 x 20 mm. Nerzoomat till mobilbredd 650 px blir streckade kanter <1 px breda.
3. **Specifik payload jag inte provat.** Restrisk kvar — provade 7 tak/placering-kombinationer + alla sju deploy-commits = 70+ renderingar.

Felet finns teoretiskt ocksa i PDF:en (samma kodvag ritar F-01/F-02 i forhandsvisnings-PNG och zip-PDF:en). Ingen kommunberoende i `_rita_invandig_rokkanal` → alla 11 pilotkommuner paverkas likadant om fel payload gar in.

**Forslag till rattning (INTE tillampad):** `output/kartlaggning_641/forslag.diff`. Defensiv forbattring: gra fyllning bakom Eldstad-rutan + fetstil pa labeln, sa symbolen tal mobilskalning. Testforvantningar paverkas inte.

**Tester som tacker omradet:**
- `tests/test_lahall_vyer_449.py` (`_rita_invandig` helper + 2 placeringar).
- `tests/test_a_matt_562.py` (NVI/rokkanal streckad).
- `tests/test_fasadritning_tva_blad_501.py` (blad 1 + blad 2 asserts).

Ingen testforvantning behover andras av det defensiva forslaget.

**Rekommendation fore kodrattning:** fa fran Max DevTools Network-POST `/api/eldstad/fasad_forhandsvisning` fran mobilen 2026-11-26 09:10 (sarskilt Form-field `rokkanal_typ`). Avgor om hypotes (1), (2) eller (3) stammer.

## BBB — avslut. Status: OK

Nyckelord: SAMLAT.

Worktrees borttagna:

```
$ for h in aadd9ec 0bec146 fb207d8 cbdd0c2 1b9edf2 c9f9202 7ed4ec6; do
    git -C /Users/max/StartKlart worktree remove --force /tmp/sk641_$h
  done
$ git -C /Users/max/StartKlart worktree list
/Users/max/StartKlart  fb740a0 [main]
```

```
$ ls /tmp | grep '^sk641'
(ingen)
```

Git ren:

```
$ git -C /Users/max/StartKlart status --porcelain
(ingen output = ren)
```

Port 8041 fri:

```
$ lsof -iTCP:8041 -sTCP:LISTEN
(ingen output = fri)
```

Rapporter sparade:
- `output/kartlaggning_641/rapport.md`
- `output/korningar/641/rapport.md` (denna)

## Forslag

- Aktivera cache-brytande ETag eller `?v=<commit-sha>` pa png-base64-svar fran `/api/eldstad/fasad_forhandsvisning` om hypotes (1) stammer — eliminerar `befintlig`-default-tystnaden.
- Overvag att andra `eldstad.js:3104-3105` sa att saknad radio ger 400 fran backend i stallet for tyst fallback till `befintlig` — en explicit valdefault ("invandig") pa serverns sida gor felet omojligt.
- `_rita_invandig_rokkanal` tar ingen hansyn till `y_bot + 0.1 > y_top` — i det fallet ritas bara Eldstad-rutan, ingen stickchad linje. Lagg till en kort stickchad linje uppat (t.ex. 0,2 m) sa Eldstad-rutan alltid har en visuell "koppling" uppat, aven i degenererade fall. Inte en bugg, men gor felsokning lattare.

## HEAD

```
$ git -C /Users/max/StartKlart rev-parse HEAD
fb740a08a9f771f3c97d2b5821d7b2f9067df109
$ git -C /Users/max/StartKlart rev-parse origin/main
fb740a08a9f771f3c97d2b5821d7b2f9067df109
```

HEAD lokalt (main): `fb740a0` · origin/main: `fb740a0` · VPS: ej kontrollerad.

SAMLAT: OK
