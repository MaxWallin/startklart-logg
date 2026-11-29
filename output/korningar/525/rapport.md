# Session 525 — rapport

## ADI — exempel med innervägg

Status: AVVIKELSE

Specen kräver "0,8 m" som utsatt avstånd till innerväggen. Generatorn
(`startklart/rules/placering_zoner.py:299`) använder fast etikett
`INNERVAGG_PIL_LABEL = '< 1 m'` när `innervagg_finns='ja'` sätts via
kundflödesfälten. Övriga kriterier uppfyllda. Inget försök att ändra kod
gjordes (kodändring ej tillåten i 525).

Körning:
```
placement_x=1.40 placement_y=10.00 innervagg_sidor=framfor bran=nej
login ok
generate: status=200 tid=6.09s zip=eldstad_taby_lahall_12_9_9cce4644/taby_lahall_12_9_eldstad.zip
skrev /Users/max/StartKlart/output/exempel_525/paket.zip 174282 bytes
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
skrev /Users/max/StartKlart/output/exempel_525/Planritning_exempel_innervagg_Lahall_12_9.pdf 20100 bytes
sha256(PDF): 7edc75ac825a446da74359eab720b8e8fae97f5b9efdf6ae559de60a7c77f5ea
```

Textlager i PDF:en (pymupdf, sida 1):
```
'Planritning – Eldstad (skala 1:100)'
'Täby Lahäll 12:9'
'Innervägg inom 1 m från eldstaden: framför.'
'Ytterväggens insida'
'Brandavstånd 500 mm'
'< 1 m'
'0,7 m'
'Skala 1:100 (A4)'
```

Checklista ur spec:
- innerväggen inom 1 m ritad — OK (lila segment framför eldstaden)
- avstandet 0,8 m utsatt — **Förväntat "0,8 m", fick "< 1 m"** (fast etikett)
- det markerade omradet synligt — OK (lila zon runt eldstaden)
- brandavstandscirkeln korsar ingen vägg — OK (röd streckad cirkel inom lila zonen)
- texten om innervägg är rätt — OK ("Innervägg inom 1 m från eldstaden: framför.")
- titel/skala/fastighetsbeteckning — OK ("Planritning – Eldstad (skala 1:100)", "Täby Lahäll 12:9", "Skala 1:100 (A4)")

Not: Kundflödesfälten (`innervagg_finns`, `innervagg_sidor`, `innervagg_brannbar`)
stödjer endast innerväggar inom 1 m (via `sidor`). Den andra väggen i specen
(vinkelrät, 1,5–2 m bort) kan inte representeras via kundflödet, och är därför
inte med i PDF:en.

PDF: `output/exempel_525/Planritning_exempel_innervagg_Lahall_12_9.pdf`
sha256: `7edc75ac825a446da74359eab720b8e8fae97f5b9efdf6ae559de60a7c77f5ea`

Nyckelord: Planritning_exempel_innervagg_Lahall_12_9

## ADJ — avslut

Status: OK

Server stoppad:
```
stoppad
```

sha256 av PDF:en:
```
7edc75ac825a446da74359eab720b8e8fae97f5b9efdf6ae559de60a7c77f5ea  /Users/max/StartKlart/output/exempel_525/Planritning_exempel_innervagg_Lahall_12_9.pdf
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/525.md
```

Nyckelord: granska

## Förslag

- Spec säger "0,8 m" men generatorn renderar alltid etiketten `< 1 m` för
  innerväggar (`INNERVAGG_PIL_LABEL`). Om Max vill ha utsatt decimalvärde
  behöver generatorn ändras så att den visar faktiskt avstånd (eller så
  behöver specen anpassas till nuvarande beteende).
- Kundflödet kan inte representera en innervägg > 1 m från eldstaden. Om
  det behövs krävs nytt fält (t.ex. `innervagg_utanfor_sidor`) eller
  kundanpassad uppladdning av egen planritning.

HEAD lokalt: 424ee8f9efab3d1b19e175d1b8569f82cbab321b
origin/main: 424ee8f9efab3d1b19e175d1b8569f82cbab321b
(VPS ej kontrollerad)
