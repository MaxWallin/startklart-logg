# Session 530 — rapport

Bara lokalt. Ingen kod, inga tester, ingen data andrad. Bara filer
under `output/exempel_530/`, `output/korningar/530/` + denna rapport.

## AEB — riktning och exempel

Status: OK (exempel genererat; direktionsnamnen i spec och i koden
pekar inte samma vag vid rg=180 — se Forslag).

### Kartlaggning av sidorna

JS (`static/js/eldstad.js:1520` `eldSidesVec`) och Python
(`startklart/rules/placering_zoner.py:87` `riktning_vektorer`) raknar
identiskt:

```
bak    = (cos(rg),  sin(rg))
hoger  = (-sin(rg), cos(rg))      # sett framifran
vanster= ( sin(rg), -cos(rg))
lucka  = (-cos(rg), -sin(rg))     # framsidan
```

Varldskoordinater: +x = oster, +y = norr (canvas:
`static/js/eldstad.js:1284` `eldToCanvas` speglar y, sa +y matar upp pa
skarmen; i matplotlib ar +y upp per default).

| rg  | bak (ut mot baksidan) | lucka / framsidan | hoger (sett framifran) | vanster |
|-----|-----------------------|-------------------|------------------------|---------|
| 0   | oster  (+x)           | vaster (-x)       | norr  (+y)             | soder (-y) |
| 90  | norr   (+y)           | soder (-y)        | vaster (-x)            | oster (+x) |
| 180 | vaster (-x)           | oster (+x)        | soder (-y)             | norr  (+y) |
| 270 | soder  (-y)           | norr  (+y)        | oster  (+x)            | vaster (-x) |

Kallor:
- JS: `static/js/eldstad.js:1520-1526` (`eldSidesVec`),
  `static/js/eldstad.js:1570-1591` (`_eldRitaEldstad`; `ctx.rotate(-r)`
  pa den y-flippade canvas = positiv rotation i varldskoord;
  luckatriangeln ritas pa lokala -x = lucka-riktningen).
- PY: `startklart/rules/placering_zoner.py:87-95` (`riktning_vektorer`),
  `startklart/rules/placering_zoner.py:314-325` (`_sida_v_och_halv`) och
  `startklart/rules/placering_zoner.py:328-350` (`innervagg_segment`).

Spec AEB.2 vill: "framsidan in mot rummet (oster)" vid vastra
ytterväggen -> enligt tabellen `rg = 180`. "Hoger" vid rg=180 ar enligt
koden SODER, inte norr; "vanster" ar norr. Spec skriver "hoger (norr)",
sa jag tolkar Max visuellt lage ("norr") som det styrande och valjer
`sidor=['vanster']` i generatorn (= norr vid rg=180). Se Forslag for
bedomningen av namn-fragan.

### Canvas vs PDF

Samma matematik pa bada sidor (identiska `eldSidesVec` /
`riktning_vektorer` + samma `_eldInnervaggSegment` / `innervagg_segment`
med samma sidor-vektorer). Canvas och PDF ritar innervaggen pa samma
sida relativt eldstaden vid alla rg. I 528b-rapporten
(`output/korningar/528b/rapport.md`) ritades innervaggen pa x=0.45 i
PDF:en med rg=0, framfor 0.80 — identiskt med kanvasens realtidsritning
som anvander samma `_eldInnervaggSegment`. Inget fel i geometrin funnet
— STOPP ar inte aktuellt.

### Exempelbilaga Lahall 12:9

Generator: samma vag som `output/e2e_528b/bilder.py` — direkt anrop till
`startklart.generators.planritning_inomhus.generate_planritning_inomhus_pdf`
(via `output/exempel_530/bild.py`).

Indata:
- Hus: Polygon(0,0 - 10.6,0 - 10.6,13.7 - 0,13.7) (samma dimensioner
  som 528b-exemplet Lahall 12:9).
- Placering: `(1.25, 6.85)` (eldstadens mittpunkt).
- `riktning_grad = 180.0` -> bak vaster, lucka oster (framsidan in mot
  rummet).
- `sidor = ['vanster']`, `innervagg_avstand_m = {'vanster': 0.60}`
  (= norr om eldstaden vid rg=180).
- `brannbar = 'nej'`.

Geometrikontroll (handrakning, ELD_BREDD=0.6, ELD_DJUP=0.5):
- Eldstadens rektangel: `x in [1.0, 1.5]`, `y in [6.55, 7.15]`.
- Bak-kant vid `x=1.0`; inre yttervagg vid `x=0.3`; avstand = 0.70 m
  (matchar yttervaggspilens "0,7 m" i PDF:en).
- Innervagg (vanster-sidan, +y): kant vid `y=7.15`, pil vid
  `y=7.75`; linje fran `(0.5, 7.75)` till `(2.0, 7.75)` (horisontell,
  klarar sig innanfor inre polygonen `x in [0.3, 10.3]`).
- Brandavstandscirkel r=0.5 kring `(1.25, 6.85)`: nar inte inre
  yttervagg (minsta clearance 0.75 - 0.3 = 0.45 m) och nar inte
  innervagg (7.75 - 7.35 = 0.40 m).

Kommando och utdata:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/exempel_530/bild.py
skrev /Users/max/StartKlart/output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.pdf skala=1:100 papper=A4
--- sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAHÄLL 12:9'
'VARDAGSRUM'
'Innervägg inom 1 m från eldstaden: vänster.'
'Ytterväggens insida'
'Brandavstånd 500\xa0mm'
'0,60 m'
'0,7 m'
'Skala 1:100 (A4)'
sha256(PDF): a2765c1ef7aaf57d202c23d1adf72e38b7778bdeabbddfe6dbdd4743139df58e
sha256(PNG): 82c5e6b39eb96a1b285194f64821d595b1ab4a7d337c002a47bd0a0ff923f2ee
skrev /Users/max/StartKlart/output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.png
```

Filer:
- `output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.pdf`
  (sha256 `a2765c1ef7aaf57d202c23d1adf72e38b7778bdeabbddfe6dbdd4743139df58e`)
- `output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.png`
  (sha256 `82c5e6b39eb96a1b285194f64821d595b1ab4a7d337c002a47bd0a0ff923f2ee`,
  200 dpi, A4 stand).
- `output/exempel_530/bild.py` (generator; samma vag som 528b).

Krav fran spec AEB.2 vs faktiskt:

| Krav | Forvantat | Faktiskt | Status |
|------|-----------|----------|--------|
| innervaggen ritad inne i rummet | inte pa dashed ytterv. insida | lila horisontell linje vid `y=7.75`, mellan `x=0.5` och `x=2.0`, tydligt innanfor inre polygonen (x in [0.3, 10.3]) | OK |
| pil "0,60 m" till innervaggen | ja | gron pil + etikett "0,60 m" fran eldstadens norra kant (y=7.15) upp till linjen (y=7.75) | OK |
| yttervaggspil till vastra ytterv. med sitt matt | ja | gron pil vasterut med etikett "0,7 m" fran rektangelns vastra kant (x=1.0) till inre yttervagg (x=0.3) | OK |
| brandavstandscirkeln korsar ingen vagg | ja | rod streckad cirkel r=0.5 kring (1.25, 6.85), 0.45 m clearance till inre yttervagg vaster, 0.40 m till innervagg norr | OK |
| ingen text overlappar | ja | "0,60 m" och "0,7 m" skilda; "LAHÄLL 12:9" i rubriken, "VARDAGSRUM" under eldstaden, "Innervägg inom 1 m fran eldstaden: vänster." nertill; inget overlapp vid visuell inspektion | OK |

### Bildbeskrivning (PNG)

- Hus: svart heldragen yttervagg (rektangel 10.6 m bred, 13.7 m hog).
  Stracken runt om ar yttervaggens tjocklek.
- Dashed svart linje innanfor yttervaggen = "Ytterväggens insida"
  (legend uppe till hoger).
- Ljusgult rumsomrade innanfor dashed linjen (hela huset = Vardagsrum).
- Rubrik hogst upp: "Planritning – Eldstad (skala 1:100)" pa rad 1
  och "LAHÄLL 12:9" pa rad 2.
- Legend uppe till hoger: "---· Ytterväggens insida" (dashed) och
  "[---] Brandavstand 500 mm" (rod streckad rektangel).
- Eldstaden: orange rektangel 0.5 x 0.6 m vid cirka `(1.25, 6.85)`.
  Mindre orange triangel pa rektangelns ostra kortsida (luckan)
  pekande oster = framsidan in mot rummet.
- Brandavstandscirkeln: rod streckad cirkel r=0.5 m kring
  eldstadens centrum. Korsar varken yttervagg eller innervagg.
- Lila markerat omrade (filled polygon) kring eldstaden: hela
  "1 m-zonen" inklusive innervagg-sidan.
- Innervagg: kort LILA horisontell linje ovanfor eldstaden
  (= norr om den), vid `y=7.75`, cirka 1.5 m lang.
- Innervagg-pil: gron pil med etikett "0,60 m" strax norr om
  rektangeln.
- Yttervaggspil: gron pil vasterut fran rektangelns vastra kant med
  etikett "0,7 m".
- Rumsnamn: "VARDAGSRUM" i fet svart precis soder om eldstaden.
- Text under ritningen: "Innervagg inom 1 m fran eldstaden: vänster."
- Nere i vanster: "Skala 1:100 (A4)".

Nyckelord: exempel_530.

## AEC — avslut

Status: OK

Inga commits (bara `output/`). Inga mejl, ingen deploy, inget mot
servern eller produktionen.

Rapporten ligger i:

```
$ bash scripts/k.sh ls -1 /Users/max/StartKlart/output/korningar/530/ /Users/max/StartKlart/output/exempel_530/
/Users/max/StartKlart/output/exempel_530/:
Planritning_exempel_innervagg_Lahall_12_9.pdf
Planritning_exempel_innervagg_Lahall_12_9.png
bild.py

/Users/max/StartKlart/output/korningar/530/:
rapport.md
```

granska

Nyckelord: granska.

## Forslag

- **Namn-missmatch mellan "cardinal" och "eldstadens egen sida".** Vid
  rg = 180 blir eldstadens "hoger" soder och "vanster" norr. I denna
  bildas rapport anvande jag `sidor=['vanster']` for att fa innervaggen
  norr om eldstaden, vilket Max beskrev som "hoger (norr)". Resultatet
  ar att PDF:ens text "Innervagg inom 1 m fran eldstaden: vänster."
  stammer med koden, men kan forvirra en lasare som ser innervaggen
  tydligt NORR om eldstaden pa bilden. Overvagande: lagg till
  komplettering i textraden med vaderstreck, tex "Innervagg inom 1 m
  fran eldstaden: vanster (norrut)." eller i stallet for sidonamn,
  anvand kompass-riktning direkt i PDF-raden och markeringarna. Kraver
  spec-godkannande.
- **UI-text i steg 3.** I steg 3 (frontend) heter knapparna
  "Framfor / Vanster / Hoger / Bakom" (per `static/js/eldstad.js:769`
  `_ELD_SIDO_NAMN`). Nar eldstaden ar vriden (rg != 0) blir "hoger" i
  vissa fall rentav "soder". Overvagande: lagg till komplettering per
  knapp i steg 3 som visar aktuell vadersidetikett dynamiskt
  (t.ex. "Hoger (soder)"), eller flippa texten baserat pa rg.
- **Namngivning av genererade exempelfiler.** Filnamnet jag valt per
  spec ar `Planritning_exempel_innervagg_Lahall_12_9.pdf`. Om detta
  blir en exempelbilaga i kommunmejlet bor det ligga under
  en versionerad mapp (t.ex. `output/exempel/vX/`) och ha ett
  etablerat namnmonster — sa att mejlen inte ar beroende av
  session-specifika mappar. Kraver beslut av Max.

HEAD lokalt: 661d711c421429ad272c63f2a44b860c4efb2678
origin/main: 661d711c421429ad272c63f2a44b860c4efb2678
(VPS ej kontrollerad)
