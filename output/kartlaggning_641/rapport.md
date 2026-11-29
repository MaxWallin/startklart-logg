# Rapport 641 — Kartlaggning: invandig eldstad syns inte i fasadritningen

Spec: `output/spec/641_eldstad_invandig_syns_inte.md` (2844 bytes). Ingen kod andras, inget committas, ingen deploy. Local server EJ startad (ingen port 8041-anvandning behovs; test gors direkt mot generators).

Startlage: HEAD `fb740a0`, main = origin/main = fb740a0, kon 639d har AVBRUTEN (rutin ok).

## BAZ — aterskapa och hitta forsta commit. Status: OK

Nyckelord: forsta.

**Vad som ska synas (referens 562c + 574):**
- 562c `lahall_med_amatt_1_5_mot_nock_F-02.png` visar streckad "Eldstad"-ruta + lodratt streckad "Rökkanal (invändig, dold)"-linje inne i byggnaden + "A-mått 1,50 m" (med genomforing).
- 574 `LAHALL_innervagg_3_Fasadritning_sida2.png` visar streckad "Eldstad"-ruta + "Rökkanal (invändig, schematisk)"-linje rakt upp till skorstenen (utan A-matt, "ny invandig" utan genomforing).

**Tagning: Taby LAHALL 12:9, rokkanal_typ=invandig, utan genomforing** (same som Max). Byggnadsmatt fran Lantmateriet-polygon ger `langd=12.40 bredd=8.70`, placering px=10.34 py=1.71 → skorsten_x_m=12.19, skorsten_y_m=0.24. Payload byggd i `output/kartlaggning_641/gen641.py` (ingen pilotkod, ingen natverk).

Korning via `startklart.generators.fasadritning.rita_fasadritning` i 7 worktrees + HEAD. Flaggor fran PDF-text (blad 2 = F-02):

```
HEAD:    {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
aadd9ec: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
0bec146: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
fb207d8: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
cbdd0c2: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
1b9edf2: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
c9f9202: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
7ed4ec6: {'rokkanal_label': True, 'eldstad_label': True, 'a_matt': False}
```

PNG-renderingar i `output/kartlaggning_641/<hash>/forhandsvisning.png` + `production_sida2.png`. Varje bild visar Eldstad-rutan + den lodratta streckade rokkanal-linjen + etiketten "Rökkanal (invändig, schematisk)" inne i byggnadspolygonen, bade pa F-01 (langsida) och F-02 (gavel).

**Forsta deploy-commit dar det saknas: INGEN av de sju.** `_rita_invandig_rokkanal` ritas i alla provade commits for Max-fallet (se `startklart/generators/fasadritning.py:1613-1617` for F-01 och `:1720-1724` for F-02). "Eldstad och rokkanal ritas alltid"-regeln lades in i `f097197` (567c, 2026-11-19), lange fore aldsta provade deploy-commit `7ed4ec6` (2026-11-22). Manuell bisect inom intervallet behovs darfor inte — regressionen reproducerade sig inte i backend-koden.

Verifierat aven for pulpettak, platt tak och valmat samt placeringar i mitten, nara hornen och nara eavesen (10 varianter, se `output/kartlaggning_641/variations/` + `gen641_variations.py`). Alla ger `{'rokk': True, 'eld': True}`.

## BBA — orsak och forslag. Status: AVVIKELSE (orsak ej isolerad)

Nyckelord: orsak.

**Forvantat:** att nagon av de sju deploy-commits (eller en commit inom intervallet) tappar Eldstad+rokkanal fran fasadritningen for Maxs fall.
**Fick:** alla deploy-commits ritar Eldstad+rokkanal korrekt.

Backend-koden kan darfor inte vara den direkta orsaken till det Max ser i skarmdumpen 2026-11-26 09:10. Mojliga rotorsaker (ingen av dem bevisad):

1. **Frontend-cache / rokkanal-radioval.** `static/js/eldstad.js:3104-3105` skickar `rokkanal_typ=befintlig` om ingen radio ar klickad: `var rk = document.querySelector('input[name="rokkanal"]:checked'); fd.append('rokkanal_typ', rk ? rk.value : 'befintlig');`. `static/index.html:681` har `befintlig` som forval. Nar backend far `rokkanal_typ=befintlig` hoppas hela blocket `_rita_invandig_rokkanal` (fasadritning.py:1607, `if not utanpa and not befintlig:` → `befintlig=True`). Om mobilbrowsern cachat en aldre eldstad.js, eller om radion inte propagerade till DOM innan `eldFasadForhandsvisningForsok` kallades, forklarar det tomma byggnader utan Eldstad-box.
2. **Visuell skalning.** Eldstad-rektangeln ar 0,50 x 1,0 m. Vid skala 1:50 pa A3 blir streckningen mycket fin; nerzoomas den till mobilbredd (650 px) kan den stickchade kanten bli <1 pixel bred och forsvinna optiskt. Bild med lag JPEG-komprimering kan ocksa radera detaljen.
3. **Specifik payload vi inte provat.** Kan inte uteslutas; testat sadeltak/pulpettak/platt/valmat med 6 placeringar, inga drev "eldstad: False".

Felet finns ocksa i PDF:en teoretiskt — men samma kodvag ritar F-01 och F-02 i bade forhandsvisningens PNG och den PDF som laggs i zip:en. Om backend far `rokkanal_typ=befintlig` saknas Eldstad+rokkanal pa bada stallen; om det far `invandig` syns det pa bada. Gallbar aven for ovriga 11 pilotkommuner — inget kommunberoende i `_rita_invandig_rokkanal`.

**Forslag till rattning:** `output/kartlaggning_641/forslag.diff` (INTE tillampad). Defensiv forbattring: lagg gra fyllning bakom Eldstad-rektangeln + fetstil pa labeln sa symbolen tal mobilskala. Pavverkar inte PDF:ens innebord, inga testforvantningar behover andras.

**Tester som tacker omradet:** `tests/test_lahall_vyer_449.py` (invandig rokkanal pa LAHALL), `tests/test_a_matt_562.py` (A-matt + rokkanal streckad), `tests/test_fasadritning_tva_blad_501.py`.

**Rekommendation fore kodrattning:** Max skickar skarmdump av DevTools Network-flikens POST `/api/eldstad/fasad_forhandsvisning` fran mobilen 2026-11-26 09:10 — sarskilt Form-field `rokkanal_typ`. Det avslutar hypotes (1) eller (3).

## BBB — avslut. Status: OK

Nyckelord: SAMLAT.

```
$ git worktree list
/Users/max/StartKlart  fb740a0 [main]
```

Worktrees borttagna, `/tmp/sk641_*` radade.

```
$ git status --porcelain
```

(ren)

```
$ lsof -iTCP:8041 -sTCP:LISTEN
```

(tom — port 8041 anvandes aldrig i denna session)

HEAD lokalt (main): `fb740a0` · origin/main: `fb740a0` · VPS: ej kontrollerad.

SAMLAT: OK
