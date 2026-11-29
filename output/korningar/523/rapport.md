# Rapport session 523

## ADB — exempel-planritning
Status: OK

Spec-storlek:
```
    3125 /Users/max/StartKlart/output/spec/523_exempel_planritning.md
```

HEAD lokalt och origin/main (vid ADB-start):
```
a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a  (HEAD)
a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a  (origin/main)
```

Val: NVI 3000 invandig rokkanal (sk_produkt_id 5d2268ef-2d06-467a-b86d-269decc8b6a1).
Motivering: samma skorsten som produktionens e2e_prod_520-paket; renast ritning
med en vaning, invandig kanal och ingen innervagg.

Lokal server startad med KUNDFLODE=1:
```
SERVER OK
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

Sokning av placement via shapely + startklart.rules.placering_zoner
(output/exempel_523/sim_placering.py). Forsta forsoket (placement_x=1,40,
placement_y=10,00) traffade intervallet 0,6-1,0 m direkt — inga ytterligare
forsok behovdes.

Lokal generate mot /api/generate/eldstad (kor_lokalt.py), 1 forsok:
```
placement_x=1.40 placement_y=10.00
login ok
generate: status=200 tid=6.93s zip=eldstad_taby_lahall_12_9_d58dd7b7/taby_lahall_12_9_eldstad.zip
skrev /Users/max/StartKlart/output/exempel_523/paket.zip 173842 bytes
zip-medlemmar: ['1_Situationsplan.pdf', '2_Planritning.pdf', '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf', '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf', 'kundguide.pdf']
skrev /Users/max/StartKlart/output/exempel_523/Planritning_exempel_Lahall_12_9.pdf 19390 bytes
```

PDF sida 1, textinnehall efter rendering 150 dpi PNG:
```
'Planritning – Eldstad (skala 1:100)'
'Täby Lahäll 12:9'
'Ingen innervägg inom 1 m från eldstaden.'
'Ytterväggens insida'
'Brandavstånd 500 mm'
'0,7 m'
'0,7 m'
'Skala 1:100 (A4)'
rend 150 dpi: /Users/max/StartKlart/output/exempel_523/Planritning_exempel_Lahall_12_9_sida1.png
```

Kontroll mot specens krav:
- Matt pa avstanden i intervallet 0,6-1,0 m: 0,7 m / 0,7 m (OK).
- Brandavstandscirkeln (500 mm) korsar ingen vagg: eldstadens kortaste
  avstand till vagg ar 0,7 m; brandavstand 0,5 m fran kanten av eldstaden
  lamnar 0,2 m marginal till Ytterväggens insida. (OK).
- Titel "Planritning – Eldstad (skala 1:100)" syns. (OK).
- Skala "Skala 1:100 (A4)" syns. (OK).
- Fastighetsbeteckning med a: "Täby Lahäll 12:9" (med a med prick). (OK).

Nyckelord: Planritning_exempel_Lahall_12_9

## ADC — 522 genom riktigt flode
Status: OK

Playwright-skript (output/exempel_523/pw_523.py) mot lokal server med
KUNDFLODE=1, pilotkod laddad fran lokal_hemligt/pilotkod_e2e.txt.
Mockade rutter: unpkg.com, *.tile.openstreetmap.*, nominatim.openstreetmap.*.

Flodet gar genom riktiga Nasta-knappar:
- Steg 1: eldSearch() + klickar #eld-steg1-nasta.
- Steg 2: fyller manuell eldstad utan vikt (tomt fallt eld-vikt), rokkanal
  invandig, skorsten NVI 3000, DoP-eldstad uppladdad; klickar #eldp2
  button.btn-primary (Nasta) (anropar eldGoToPlacering).
- Steg 3: eldPlacement satt till (1,40, 10,00) med auto-riktning;
  innervagg_finns=nej; klickar #eld-btn-gen (anropar eldStep3Next).
- Steg 4f (fasad): sadeltak, vagghojd 2,7 m, taklutning 27°; klickar
  #eld-btn-fasad-next (anropar eldFasadStegNext → eldGenerate).
- Vantar pa att #eldp4 blir aktivt och #eld-banner-konstruktion syns.

Playwright-korning, slutliga rader:
```
skrev banner_dator.png
skrev banner_iphone.png
skrev steg2_dator.png
```

Bildkontroll via Read-verktyg:

banner_dator.png (1440x900):
- Steg 5 "Handlingar" ar aktivt (steg 1-4 bockade av, steg 5 markerat).
- Gul text synlig: "Om eldstaden väger mer än 400 kg måste du bifoga en
  konstruktionshandling till din ansökan till kommunen."
- Inga steg 1-falt (Kommun/Trakt/Nummer) pa sidan.
- Genererade handlingar listade: Situationsplan, Planritning (Skala 1:100),
  Fasadritning, Prestandadeklaration eldstad, Prestandadeklaration skorsten,
  Kontrollplan, Kundguide.
- Ingen "Ladda upp konstruktionshandling"-knapp — Observera-blocket visar
  bara "Stosvärde (anslutningstemperatur) saknas — rökgastemperatur för
  skorstensberäkning okänd".

banner_iphone.png (390x844):
- Samma steg 5 ("Handlingar" aktivt).
- Gul text synlig med samma formulering.
- Inga steg 1-falt.
- Samma 7 genererade handlingar listade.
- Ingen konstruktionshandling-uppladdningsknapp.

steg2_dator.png (1440x900, steg 2 pa dator utan generering):
- Steg 2 "Uppgifter" aktivt.
- Sektioner: ÅTGÄRD, ELDSTAD, RÖKKANAL, ENTREPRENÖR.
- Ingen sektion/sektionsrubrik for konstruktionshandling och inget
  file-input for konstruktionshandling — #eld-konstruktionshandling-sec
  ar dold i KUNDFLODE=1 (test_kh_kundflode_522 (a) och (c)).
- Vikt-faltet ar tomt (placeholder "120" visas men varde ar '').

Granskning (scripts/granska.py --session 523 --bas a9bf157):
```
SKREV /Users/max/StartKlart/output/granskning/523.md
```

Rad ur granskningen:
```
Bas: a9bf157
HEAD: a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a
Commits sedan a9bf157: (inga)
Diff --stat a9bf157..HEAD: (ingen diff)
NYA OCH BORTTAGNA FILER: (inga)
PRODUKTIONSKOMMANDON: (inga)
SAKERHET: (inga)
```

Lokal server stoppad efter sista Playwright-korningen:
```
stoppad
```

Nyckelord: granska

## Forslag

- Pw_523.py anvander ett direktsatt eldPlacement + _eldSetInnervFinns('nej')
  for att komma forbi canvas-klick i steg 3. Om Max vill ha en 100 % UI-klickad
  session skulle en session for att ritverktyget tar emot `click`-event pa
  canvas:en i eldp3 vara rimlig (kraver pixel-koordinater fran localbounds).
- Bannerbilden visar "Ladda ner allt (zip) ↓" i botten pa resultatsidan.
  Om Max vill kan vi lagga till sessionsbestamd sista Observera-rad som visar
  stos-vardet som kand (nu syns Observera-radet eftersom skorstens-DoP for
  NVI 3000 inte har stosvarde — inte nagot bannerproblem for 522).
- Exempel-planritningen ar en bild av Lahäll 12:9 genererad med NVI 3000
  (skorsten-DoP:en kommer med i paketet). Om en annan fastighet vill anvandas
  som exempel-illustration behover polygon + byggnader (coords_sweref) fran
  Lantmateriet hamtas pa nytt.

## Avslutning

HEAD lokalt och origin/main efter avslutad session:
```
a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a  (HEAD lokalt)
a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a  (origin/main)
```
VPS ej kontrollerad (sessionen har inte rort servern).
