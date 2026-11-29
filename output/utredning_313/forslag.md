# Forslag efter session 313 — namngivet rum + ytterv\u00e4ggar 0,3 m p\u00e5 planritningen

## 1. Rekommenderad variant

**Ritning: V2 (innerv\u00e4ggar + rumsnamn, inga rumsm\u00e5tt).**
**UI: A (dra rektangel, tv\u00e5 klick) som prim\u00e4rt l\u00e4ge + C (bara rumsnamn, hela huset) som reservknapp.**

### Varf\u00f6r V2 framf\u00f6r V1 och V3

- **V1 (innerv\u00e4ggar + m\u00e5tt):** M\u00e5tten (t.ex. "5,0 \u00d7 4,0 m") ser exakta ut och kan uppfattas som underlag f\u00f6r installationen. Vi vet dock inte rummet, bara det kunden drar p\u00e5 ritningen \u2014 risken \u00e4r att en handl\u00e4ggare l\u00e4ser m\u00e5ttet som en verklig rumsangivelse. Att plocka bort m\u00e5tten tar bort det anspr\u00e5ket.
- **V2 (innerv\u00e4ggar + bara rumsnamn):** Visar det tv\u00e5 av fem pilotkommuner (Vallentuna i text, Danderyds exempelritning i bild) f\u00f6rv\u00e4ntar sig: rummet namngivet, innerv\u00e4ggarna synliga, och ingen falsk m\u00e5ttangivelse. Resterande tre kommuner (T\u00e4by, Norrt\u00e4lje, \u00d6ster\u00e5ker) kr\u00e4ver bara "eldstadens placering" men blir inte st\u00f6rda av en v\u00e4lmarkerad planritning.
- **V3 (skuggad yta):** Fungerar men ser mindre ut som en planritning och mer som ett tematiskt diagram. Ingen av exempelritningarna i kartl\u00e4ggningen 311 visade rum som skuggad yta.

Se bilder:
- `0117_MARGRETELUND_13_4_V1.png` / `V2.png` / `V3.png` \u2014 fyrsidig villa, 11,3 \u00d7 14 m, rotera 51\u00b0.
- `0160_LAHALL_12_9_V1.png` / `V2.png` / `V3.png` \u2014 oregelbunden villa 11,0 \u00d7 13,7 m med inga rata v\u00e4ggar.
- `ui_skiss.png` \u2014 UI-skiss f\u00f6r tre alternativ att markera rummet.

### Varf\u00f6r UI A + fallback C

- **A (dra rektangel):** 2 fingertryck. Det f\u00f6rsta klickar h\u00f6rn 1, det andra h\u00f6rn 2 \u2014 b\u00e5da fastnar mot ytterv\u00e4ggarnas insida (snap mot `inat_t = 0,3 m`). Ger ritningen det som exempelritningarna visar (innerv\u00e4ggar + rum) utan att kunden beh\u00f6ver skriva in m\u00e5tt. P\u00e5 mobil: fungerar om byggnaden f\u00e5r hela sk\u00e4rmens bredd (idag \u00e4r canvas 560\u00d7400; kr\u00e4ver `canvas` med `width:100%` + omritning vid resize).
- **B (ange bredd + djup + h\u00f6rn):** 3 fingertryck + numerisk inmatning + h\u00f6rnval. P\u00e5 mobil krokigt att skriva meter under den sm\u00e5 planritningen. Ger exaktare m\u00e5tt men vi anv\u00e4nder dem inte i f\u00f6rslag V2.
- **C (hela huset, bara namn):** 1 val. Reservknapp n\u00e4r kunden inte f\u00e5r till rektangeln eller inte vill ange rum. Visas som en lagstadigt godk\u00e4nd l\u00f6sning (fyra av fem pilotkommuner kr\u00e4ver inte rum alls), men \u00e4r sv\u00e5r att l\u00e4sa p\u00e5 ritningen.

### Risker A

- **Ritningen roterar.** F\u00f6r MARGRETELUND 13:4 \u00e4r villan vriden 51\u00b0 mot norr. En rektangel som "fastnar mot ytterv\u00e4ggens insida" m\u00e5ste rotera med byggnaden, inte med canvas-axlarna. Skiss-koden g\u00f6r det (`_axis_normal`), men UI-koden m\u00e5ste g\u00f6ra samma sak \u2014 annars fastnar rektangeln fel.
- **Byggnaden saknas i Lantm\u00e4teriet.** Idag visas texten "Byggnaden saknas i Lantm\u00e4teriets data \u2014 planritning ritas inte och ska bifogas separat." (`static/index.html:960`). Om kunden markerar rum under det l\u00e4get m\u00e5ste UI blockera eller skicka med varning.
- **Oregelbundna byggnader (LAH\u00c4LL 12:9).** Byggnaden \u00e4r 12-h\u00f6rnig med inga rata v\u00e4ggar. En rektangul\u00e4r rumsmarkering ger p\u00e5tagligt \u00f6verskridande kanter mot ytterv\u00e4ggen (synligt i `0160_LAHALL_12_9_V1.png`). F\u00f6rslag: n\u00e4r rummet skulle sticka utanf\u00f6r \u2014 avbryt och be om tv\u00e5 nya h\u00f6rn.

## 2. Ber\u00f6rda filer och tester

**Produktion (startklart/):**
- `startklart/generators/planritning_inomhus.py:40-123` \u2014 `_draw_planritning_content`. L\u00e4gg till parametrar `rum_coords`, `rumsnamn`, `ytterv_tjocklek`, `innerv_tjocklek`. Nya hj\u00e4lpare `_rita_ytterv_dubbel`, `_rita_rum_innervaggar`, `_rita_rumsnamn`.
- `startklart/generators/planritning_inomhus.py:126-165` + `168-214` \u2014 b\u00e5da generate-funktionerna f\u00e5r nya argument.
- `startklart/server.py` (ellanroparen i `/api/generate/eldstad`) \u2014 l\u00e4s nya FormData-f\u00e4lt `rum_h1_x/y`, `rum_h2_x/y`, `rum_namn`, `rum_lage` (`rektangel|hela_huset`).

**Frontend (static/):**
- `static/index.html:942-959` \u2014 rum-pickern finns redan (Vardagsrum/K\u00f6k/Sovrum/Hall/Annat). Ingen \u00e4ndring av val, men "Markera placering"-rutan f\u00e5r en ny toggle: "Markera rum" (A) eller "Hela huset" (C).
- `static/js/eldstad.js:430-460` \u2014 click-handler. Byt till ett tv\u00e5-klicks-l\u00e4ge som fastnar mot ytterv\u00e4gg (ny hj\u00e4lpare `eldSnapTillYttervagg(xm, ym)`). Rita rektangeln med `eldDrawCanvas` (ny `eldRumCoords`).
- `static/js/eldstad.js:700-760 (eldDrawCanvas)` \u2014 rita innerv\u00e4ggar f\u00f6r ytterv\u00e4ggar (dubbel linje 0,3 m) och rums-rektangel (0,1 m).
- `static/js/eldstad.js:861-910` \u2014 l\u00e4gg till FormData-f\u00e4lten.

**Tester (tests/):**
- `tests/test_placering.py:39-94` \u2014 nya k\u00f6rningar med `rum_coords`. Beh\u00e5ller det befintliga placerings-API:t.
- `tests/test_skala_pdf.py:113-139` \u2014 ses till att nya argument har `None`-defaults, A3-fall f\u00f6rblir samma.
- `tests/test_max_justeringar_273.py:106`, `tests/test_montor_tilluft.py:76` \u2014 mockarna f\u00f6r `generate_planritning_inomhus` f\u00e5r kvar sitt mock-returv\u00e4rde.
- Nya tester: `tests/test_planritning_rum_314.py` (~6 tester): rektangel ritas, rumsnamn skrivs, hela-huset-l\u00e4ge rites utan rektangel, snap mot ytterv\u00e4gg h\u00e5ller 0,3 m, V2 skriver inga m\u00e5tt, PDF-utg\u00e5nga passar p\u00e5 A3.

Ingen test *parsar* dagens planritnings-innehall \u2014 bara filstorlek och existens kontrolleras. Nytt test som l\u00e4ser matplotlib-axen beh\u00f6ver ett sm\u00e5tt eget skript (eller PIL-inspektion av PNG), inte ett nytt beroende.

## 3. Uppskattad storlek

- **1 session:** ren backend-\u00e4ndring (nya parametrar i `planritning_inomhus.py` + tester). Default\u00e4ndring: om `rum_coords is None` ritas som idag.
- **1 session:** frontend-\u00e4ndring (click-handler + rendering + FormData + rums-UI med toggle A/C). Inkluderar iPhone-layout.
- **1 session:** regressions + skarp k\u00f6rning i T\u00e4by, Danderyd, \u00d6ster\u00e5ker, Vallentuna, Norrt\u00e4lje \u2014 kontroll att planritningen passerar sj\u00e4lvtest i respektive e-tj\u00e4nst.

Totalt ~3 sessioner. Kan sl\u00e5s samman till en session om Max vill, men riskerar en l\u00e4ng avslutsrapport.

## 4. Vad som beh\u00f6ver Max beslut

| Fr\u00e5ga | Alternativ |
|-|-|
| Obligatoriskt att markera rum? | (a) Ja, "Hela huset" m\u00e5ste ocks\u00e5 best\u00e4mmas aktivt \u2014 (b) Nej, h\u00f6gpa over hela markeringen = i dagens formul\u00e4r blir det "Vardagsrum \u2014 hela huset". |
| Rumsnamn: fritext eller lista? | (a) Fast lista: Vardagsrum, K\u00f6k, Allrum, Sovrum, Hall, K\u00e4llare, Annat (nuv dropdown har Vardagsrum, K\u00f6k, Sovrum, Hall, Annat \u2014 saknar Allrum, K\u00e4llare) \u2014 (b) Fast lista + "Annat" med fritext (som idag). |
| UI-l\u00e4ge C ska finnas direkt eller i andra fas? | (a) Ja i f\u00f6rsta sl\u00e4ppet \u2014 (b) Nej, bara A, l\u00e4gg till C efter f\u00f6rsta sessionens feedback. |
| Namnge rum \u00e4ven n\u00e4r "Byggnaden saknas i Lantm\u00e4teriets data"? | (a) Nej, d\u00f6lj rumsvalet d\u00e5. (b) Ja, kunden ska \u00e4nd\u00e5 skriva in rummet f\u00f6r bifogad ritning. |
| Ritningen ska rita \u00f6verv\u00e5ning n\u00e4r eldstaden st\u00e5r p\u00e5 bottenv\u00e5ningen? | Beslut 2026-10-28: **nej.** Bara det planet d\u00e4r eldstaden st\u00e5r. Vi \u00e4ndrar inte den delen. |

## 5. Vad som INTE \u00e4ndras

- Produktens placerings-API, brandavst\u00e5nd 500 mm, v\u00e4ggvarningen (`_eldUppdateraNaraVagg`).
- Ovriga handlingar (situationsplan, fasad, kontrollplan).
- Rum-pickern s\u00e5som den ser ut idag \u2014 vi flyttar den inte och d\u00f6per inte om alternativen (f\u00f6rrv\u00e4nta Max avg\u00f6r Allrum/K\u00e4llare separat).

## 6. Risker

- `generate_planritning_inomhus` har 7+ argument idag. L\u00e4gga till 3-4 till riskerar att g\u00f6ra funktionen tung. Alternativt: samla rums-info i en dict-paramater `rum=dict(coords=..., namn=..., lage=...)`.
- Dagens tester kollar bara storlek \u2014 ett framtida fel som g\u00f6r att innerv\u00e4ggarna hoppar \u00f6ver ytterv\u00e4ggskanten faller inte ut automatiskt. Nytt test som l\u00e4ser PNG-pixelf\u00e4rgen vid ytterv\u00e4ggen minskar risken men \u00f6kar koden.
