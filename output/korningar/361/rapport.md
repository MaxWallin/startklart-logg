# AVSLUTSRAPPORT — Session 361

## FF — rättningar

RATTAT.

(a) Canvas-etiketten `Innervägg` hamnade i övre vänstra hörnet eftersom klassen `.eld-innerv-label` saknade CSS. Utan `position: absolute` följde `left`/`top`-värdena i inline-stilen inte alls — etiketten renderades statiskt vid overlayns ursprung.

Fix i `static/css/main.css`:

```
.eld-innerv-label { position: absolute; transform: translate(-50%, -50%); font-weight: 600; font-size: 12px; line-height: 1; background: rgba(255,255,255,0.95); border: 1px solid #d6c7eb; border-radius: 4px; padding: 2px 5px; white-space: nowrap; color: #7c3aed; pointer-events: none; }
@media (max-width: 390px) { .eld-pil-label { font-size: 11px; } .eld-innerv-label { font-size: 11px; } }
```

`static/js/eldstad.js:_eldRitaInnervaggarUrSvar` offsetar nu etiketten 0,22 m utåt från linjen (`labM = 0.22`, `labCX = ex + v[0] * labM`) och faller tillbaka till linjens mittpunkt om offseten hamnar utanför byggnaden (`eldPtInPoly(labCX, labCY)`). Canvaslinjen är nu `lineWidth = 4` i stället för `3` — bevisar fixen i oinzoomat läge.

(b) `startklart/generators/planritning_inomhus.py` flyttar innervaggraden från `(bw / 2, bh * 1.03)` ovanför ritningen till `(bw / 2, -bh * 0.08)` under ritningen med `va='top'`. Legendrutan `upper right` blir då aldrig i konflikt med raden. `rum_overvaning`-raden hamnar på `-bh * 0.15` när innervaggraden finns, annars kvar på `-bh * 0.06`. `set_ylim` ändras från `-bh * 0.22` till `-bh * 0.26` i båda PNG- och PDF-vägen.

(c) `_rumslabel_pos` tar nu en valfri `avoid_pt`. Fyra kandidatriktningar (ursprunglig + två perpendikulära + motsatt) prövas; den som ligger inom inre polygonen och är längst från `A` väljs. Anropet i `_draw_planritning_content` skickar `avoid_pt=ax_pos`. Resultat: `VARDAGSRUM` placeras i motsatt hörn mot `A` när det går.

(d) Pilvärdena härleds från samma kod på skärm och i PDF — `eldTvaNarmastaVaggar(cx, cy)` (JS) och `tva_narmasta_m(poly, cx, cy)` (Python) räknar båda eldstadens mitt vinkelrätt till närmaste punkt på inre polygonens kant.

Rotorsaken till att `0,9 m`-etiketten verkade saknas i produktionsbilden var samma CSS-brist som (a) — `.eld-innerv-label`-divarna renderades i övre vänstra hörnet och täckte pilarnas labeltext där. Efter (a) ligger etiketterna vid sina linjer och pilarna är synliga. Lokalt visar `output/e2e_361/steg3_mitt_iphone.png` `3,4 m` + `3,8 m` i canvas, och `output/e2e_361/planritning_0160_mitt.png` visar `3,4 m` + `3,8 m` i PDF:en — samma två värden.

Text-raden `Yttervägg inom 1 m: bakom 66 cm` på skärmen är ett helt annat mått: ytteravstånd från eldstadens kant (`eldStralavstand` längs sidovektorn från sidomittpunkten), inte pilarnas center-till-vägg. De skiljer sig med halva eldstadsdjupet — 0,66 m + 0,24 m ≈ 0,9 m stämmer. Max beslut: mätningsregeln rörs inte, bara visningen.

Status: OK.

## FG — tester och bilder

BILDER.

Nya tester:

```
tests/test_innervagg_etikett_361.py
```

Innehåll: PDF-bounding boxes via `pymupdf.get_text('dict')` kontrollerar att innervaggraden inte överlappar legendboxarna (`Yttervaggens insida`, `Brandavstand 500 mm`) för två placeringar (nära västra väggen och mitt i rummet), och att `A` inte överlappar rumsnamnet för 0160 (10,6 × 13,7) och 0117 (12 × 9). Två tester verifierar `.eld-innerv-label`-CSS respektive JS-offset. Två tester visar att `tva_narmasta_m` ger symmetriska värden från centrum.

Körning av berörda tester med lokal server:

```
bash scripts/k.sh python3 -m pytest tests/test_innervagg_etikett_361.py tests/test_innervagg_356.py tests/test_innervagg_server_356.py tests/test_planritning_pilar_355.py tests/test_steg3_355.py tests/test_iphone_steg3_329.py tests/test_mobilzoom_331.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py -q -rs
65 passed, 6 warnings in 379.47s (0:06:19)
```

Bilder i `output/e2e_361/`:

```
       11506  bilder.py
       22223  planritning_0117.pdf
      214216  planritning_0117.png
       22356  planritning_0117_mitt.pdf
      232937  planritning_0117_mitt.png
       22761  planritning_0160.pdf
      137658  planritning_0160.png
       23322  planritning_0160_mitt.pdf
      144230  planritning_0160_mitt.png
         755  poly.json
      408425  steg3_ja_iphone.png
      362441  steg3_mitt_iphone.png
```

Beskrivning (öppnade med Read):

- `steg3_ja_iphone.png`: eldstad placerad nära nordvästra hörnet i 0160 LAHÄLL 12:9; `A`-området lila med etiketten `A` i hörnet; två `Innervägg`-etiketter sitter på de lila linjerna (en vid topplinjen, en vid sidolinjen); pilarna `0,5 m` + `0,5 m` syns till vänster om eldstaden; frågan `Finns det en innervägg inom område A?` med Ja + Framför + Vänster + Ja (brännbar) markerade. Ingen etikett ligger utanför byggnaden eller canvasen.
- `steg3_mitt_iphone.png`: eldstaden mitt i rummet; `A`-området lila med `A` i nedre högra hörnet; `Innervägg`-etiketterna sitter rakt på de lila linjerna (ovan och höger om eldstaden); pilarna `3,4 m` + `3,8 m`; frågan med Ja + Framför + Vänster + Ja synliga.
- `planritning_0160.png`: `VARDAGSRUM` i övre delen av bufferområdet, `A` i nedre vänstra hörnet, pilarna `1,6 m` + `0,9 m`, raden `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).` är placerad UNDER ritningen (inte över) och ligger inte alls i närheten av legendrutan.
- `planritning_0160_mitt.png`: `VARDAGSRUM` ovanför eldstaden, `A` i nedre högra hörnet, pilarna `3,4 m` + `3,8 m`, innervaggraden under ritningen.
- `planritning_0117.png`/`_mitt.png`: motsvarande för MARGRETELUND 13:4 — `A` i övre vänstra hörnet, `VARDAGSRUM` till höger om eldstaden; ingen överlapp.

Jämfört med produktionsbilden `output/e2e_prod_360/extra/steg3_ja_iphone.png` sitter `Innervägg`-etiketterna nu vid sina linjer i stället för uppe till vänster, och jämfört med `output/e2e_prod_360/extra/planritning_0160.png` är innervaggraden flyttad från topp (där den delvis doldes av `Brandavstånd 500 mm`-boxen) till en rad under ritningen.

Status: OK.

## FH — avslut

granska.

Lokal server stoppad; port 8000 fri. `scripts/granska.py` kördes med `--bas 07a6cffcd0c3cd23a3d2ebd30e4c80909cd46c28` och skrev `output/granskning/361.md`.

Fallna kommandon från `output/granskning/361.md`:

```
- 2026-11-02T17:11:54Z  exit=2  grep -n ha='bottom' (startklart/ är katalog, inte fil)
- 2026-11-02T17:13:20Z  exit=2  grep -n PILOTSPARR (saknad fil startklart/config.py)
- 2026-11-02T17:14:44Z  exit=1  python3 output/e2e_361/bilder.py (page.fill #eld-block, hidden efter 347)
- 2026-11-02T17:15:40Z  exit=1  python3 output/e2e_361/bilder.py (väntar #eldp2.active innan byggnadsval)
- 2026-11-02T17:16:53Z  exit=1  python3 output/e2e_361/bilder.py (eldPlaceraPaKoord saknas som namn)
- 2026-11-02T17:23:15Z  exit=1  python3 output/e2e_361/bilder.py (_KUNDFLODE=false, question container hidden)
- 2026-11-02T17:27:38Z  exit=1  python3 output/e2e_361/bilder.py (sys.path saknar ROT)
```

Alla fallna är steg under utvecklingen av `output/e2e_361/bilder.py` — scriptet skrivs färdigt och slutkörningen är OK (`OK steg3_ja_iphone.png` ... `OK planritning_0117_mitt.pdf planritning_0117_mitt.png`).

HEAD lokalt och origin/main (VPS ej kontrollerad):

```
88af5cbae708390df1567b6ef7733ff742a63ebc  HEAD
88af5cbae708390df1567b6ef7733ff742a63ebc  origin/main
```

Status: OK.

## Förslag

1. En Playwright-rendering av `.eld-innerv-label` i `test_frontend_kontrakt.py` skulle ha fångat (a) utan att vänta på en produktionsbild — en liten CSS-regression-smoke för alla aktiva etikett-klasser (eld-pil-label, eld-innerv-label, eld-zbl, eld-eldbl) skulle räcka. Nytta: fångar `.className` som saknar CSS. Risk: smal, lätt att hoppa över.
2. `output/e2e_361/bilder.py` sätter `_KUNDFLODE = true` i browsern för att få innerväggsfrågan att rendera lokalt. En flagga `STARTKLART_LOCAL_KUNDFLODE=1` till `server.sh start` som sätter `KUNDFLODE=1` skulle göra lokala e2e-bilder enklare utan att behöva mocka från klienten. Nytta: ingen klientside-override, bilderna blir närmare produktionen. Risk: hela sviten körs fortfarande i standardmiljön enligt CLAUDE.md — flaggan styrs explicit per anrop.
3. `_bygg_textrad` behåller fortfarande legacy-koden från session 356 som konverterar `bak/vanster/hoger`-dicten. Nu när session 356 är deployad kan den tas bort tillsammans med `tests/test_placering_zoner_319.py`-kallvägen `_bygg_textrad` när nästa städning sker. Nytta: färre förgreningar att resonera om. Risk: ingen omedelbar effekt — ren upprensning.
