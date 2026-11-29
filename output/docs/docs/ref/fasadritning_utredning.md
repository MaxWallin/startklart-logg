# Utredning: kan StartKlart rita en enkel fasadritning (session 127)

> Bara utredning. Ingen kod. Visar vad varje kommun kräver, vilka uppgifter
> som behövs och var de kan komma ifrån. Beslut 2026-10-12: fasadritning
> krävs i alla fem pilotkommuner, även vid befintlig skorsten.

## a) Vad varje kommun kräver

Texten är ordagrant ur `fasad_text` och `fasad_kalla` i
`startklart/rules/kommunkrav.py`.

- **0115 Vallentuna** — `fasadritning i skala 1:100 med skorstenens
  placering (kommunen kräver oavsett rökkanal-typ)`.
  Källa: `vallentuna.se/.../eldstad--installation-eller-vasentlig-andring/`.
- **0117 Österåker** — `fasadritning som visar skorstenens placering och
  utseende`.
  Källa (citat): `Fasadritning - som visar skorstenens placering och
  utseende` ur `osteraker.se` kaminer-sidan.
- **0160 Täby** — `fasadritning som redovisar skorstenen`.
  Källa: `taby.se/.../eldstad-kamin-och-skorsten`.
- **0162 Danderyd** — `fasadritning som visar alla fasader som påverkas
  av skorstenens placering`.
  Källa (citat): `Redovisa alla fasader som påverkas av skorstenens
  placering` ur `danderyd.se` checklista-sidan.
- **0188 Norrtälje** — `minst 2 fasadritningar (skala 1:100) som visar
  skorstenens placering och utformning`.
  Källa: `anmalan-pbl.pdf` sida 4.

## b) Uppgifter som behövs för en enkel fasadritning i skala 1:100

Minsta mått för att rita byggnaden sedd från fasadhållet med skorstenen
inritad: byggnadens längd och bredd, väggens höjd, takform (sadeltak,
pulpettak, valmat tak m.fl.), taklutning, nockhöjd, skorstenens läge i
plan (var på byggnaden den sticker upp) och skorstenens höjd över tak.

## c) Källa per uppgift

- **Byggnadens längd och bredd** — finns i Lantmäteriets dl1-paket
  `byggnad_kn{kod}.zip`, layer `byggnad` (polygon-geometri i SWEREF 99 TM).
  `startklart/dataservice/building.py` hämtar byggnaden ur paketet via
  `_hamta_byggnad_for_fastighet` (via `startklart/api/lantmateriet.py`
  `find_byggnader_for_fastighet`). Längd/bredd kan läsas som
  bounding-box av polygonen (behöver utvecklas; dagens kod läser
  mittpunkt och geometrin, men inte en explicit bbox-l/b).
- **Vägghöjd** — okänt. Står inte i `docs/ref/lantmateriet.md`. Byggnads-
  tabellens kolumner som nämns i refen är `objekttyp`, `andamal1..5`,
  `geometry` — ingen höjd. Kunden får ange.
- **Takform** — okänt. Finns inte i Lantmäteriet-dokumentationen. Kunden
  anger (välj ur lista: sadeltak, pulpettak, valmat m.fl.).
- **Taklutning** — okänt. Kunden anger (grader eller lutning i °).
- **Nockhöjd** — okänt i rådata. STAC-hojd ger markhöjd (ur refen:
  "Markhöjd Direkt — använd STAC-hojd COG istället"), men inte
  byggnadens nockhöjd. Kan möjligen härledas ur en nationell höjd-
  modell om byggnadsytan är känd — okänt om det görs med rimlig
  precision. Kunden anger.
- **Skorstenens läge i plan** — kunden anger i webbgränssnittet
  (`placement_x`, `placement_y` i `/api/generate/eldstad`, se
  `docs/ref/kommuner_byggr.md` API-endpoints). Hela planritnings-
  rutinen i `startklart/generators/planritning_inomhus.py` använder
  värdet idag.
- **Skorstenens höjd över tak** — Boverkets regel, se (d) nedan. Kunden
  kan antingen bekräfta en standardhöjd eller ange ett eget mått.

## d) Boverkets regler om skorstenens höjd över tak

I koden refereras BBR 6:743 i `startklart/generators/kontrollplan_eldstad.py:73`
med texten `Skorstenshöjd >= 1,0 m över taktäckning/nock`. Boverkets
BBR 6:741–6:743 behandlar skorstenens placering och höjd, bland annat
att skorstenens mynning ska ligga tillräckligt högt över taktäckningen
och ovanför nocken för att hindra återföring av rökgaser. Själva
regeltexten finns inte citerad i koden eller i `docs/ref/`.

## e) Tre möjliga upplägg

**Upplägg 1 — Enkel skiss ur Lantmäteriet och kundens tre mått.**
StartKlart ritar fasaden sedd från den väggen skorstenen står på: läser
byggnadens bbox ur `byggnad_kn{kod}.zip` för längden, låter kunden
ange vägghöjd, taklutning och skorstenens höjd. Nocken och takformen
räknas ur kundens taklutning + bbox. Skorstenen placeras ur kundens
`placement_x/y`. Resultat: en 2D-vy i skala 1:100 med måttsatt
skorsten. Vad kunden måste göra: ange vägghöjd (m), taklutning (°) och
skorstenens höjd över tak (m) + bekräfta takformen är ett rakt
sadeltak. Okänt: om bbox från byggnad räcker som "fasad-längd" när
byggnaden inte är rektangulär (L-form, utbyggnader) — tabellen i
`byggnad`-layern dokumenterar inte sådana fall.

**Upplägg 2 — Montörens eller kundens egen skiss, bekräftelse ur
StartKlart.** Kunden eller montören lämnar in ett foto på fasaden med
skorstenen inritad eller en handskiss, och StartKlart gör en
måttsatt fasadritning utifrån den — kombinerar byggnadens bbox från
Lantmäteriet med en kundangiven väggbild. Vad kunden måste göra:
ladda upp en bild och ange skorstenens höjd över tak. Okänt: hur
mycket av taklutningen och takformen som behöver bekräftas för att
flera kommuner ska godta skissen (Täby, Danderyd och Vallentuna är
sparsamma med formkrav; Norrtälje och Vallentuna kräver skala 1:100
explicit).

**Upplägg 3 — Mall per takform + kundens mått.** StartKlart håller
sju mallar (sadeltak, pulpettak, valmat, mansard m.fl.) och fyller i
mått: byggnadsbredd ur Lantmäteriet, kundangiven vägghöjd, taklutning,
nockhöjd och skorstenens höjd. Skorstenens läge ritas i enlighet med
`placement_x/y` + rum. Vad kunden måste göra: välja takform, ange
vägghöjd, taklutning, nockhöjd och skorstenens höjd över tak. Okänt:
om mallarna räcker för gamla hus med asymmetriska tak eller för
byggnader utanför detaljplan — mallsystemet dokumenterar inte sådana
fall idag.

## Ritmotor, session 131

Upplägg 1 implementerat i `startklart/generators/fasadritning.py` som
en ren ritmotor — inte inkopplad i något flöde. Funktionen
`rita_fasadritning(d)` returnerar `(pdf_bytes, png_bytes, meta)`.
Indata-dicten `d` innehåller: `kommunnamn`, `beteckning`, `langd_m`,
`bredd_m`, `takform` (`sadeltak`, `pulpettak`, `valmat`, `platt`),
`vagghojd_m`, antingen `taklutning_grader` eller `nockhojd_m`,
`skorsten_over_nock_m`, `skorsten_x_m` (längs långsidan),
`skorsten_y_m` (längs gaveln).

Byggnadens mått räknas ur Lantmäteriets polygon via
`startklart/generators/fasad_geometri.py:byggnad_matt(polygon)` som
tar `shapely.geometry.Polygon.minimum_rotated_rectangle` och
returnerar (längd, bredd, vinkel). `skorsten_lage(polygon, placement)`
projicerar skorstenens läge i rektangelns koordinater (långsida och
gavel) räknat från vänster gavel respektive vänster långsida.

Nockhöjden räknas ur taklutningen när `nockhojd_m` saknas: sadeltak
och valmat `vagg + bredd/2 · tan(α)`, pulpettak `vagg + bredd · tan(α)`,
platt `= vagg`. När `nockhojd_m` ges räknas lutningen baklänges.
Skorstenens topp = `nockhöjd + skorsten_over_nock_m`.

Ett blad liggande A4 om byggnaden ryms i skala 1:100 på A4 (dvs.
`(längd + bredd) · 10 mm ≤ 297`), annars liggande A3; passar inte
A3 kastas `ValueError`. Två vyer bredvid varandra: 'Fasad långsida'
och 'Fasad gavel' med marklinje, väggar, takkontur per takform och
skorsten (bredd 0,5 m). Måttsättning per vy: vägghöjd, nockhöjd,
skorsten över nock, totalhöjd och byggnadens längd/bredd. Skalstock
0–5 m. Ritningshuvud nere till höger med 'Fasadritning', kommunnamn,
beteckning utan kommunprefix, 'Skala 1:100 (A4)' eller '(A3)', datum
och 'Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och
angivna mått.'. Typsnitt Inter laddas via
`matplotlib.font_manager.fontManager.addfont` ur
`startklart/generators/fonts/`.

Validering (`ValueError` med svensk text): vägghöjd 2,0–8,0 m,
taklutning 0–60° (platt kräver 0°), nockhöjd större än vägghöjd och
≤ 15 m, skorsten över nock 0,3–3,0 m, skorstenens läge inom byggnaden.

Metan innehåller `sidformat`, `nockhojd_m`, `skorsten_topp_m`,
`langsida_mm`, `gavel_mm` och `taklutning_grader`. PNG renderas ur
samma matplotlib-figur som PDF:en.

Prövat skarpt för de fem pilotkommunerna via `scripts/e2e_131_fasad.py`
(resultat i `output/e2e_131/<kod>/matt.txt`): största huvudbyggnad per
testfastighet ritas med sadeltak, vägg 2,6 m, lutning 27°, skorsten
1,0 m över nock, placerad i polygonens centroid.

## Ritmotor, session 132

Session 131 saknade taket i fasad långsida (väggen slutade på
vägghöjden), skorstenen stod på takfoten även när den satt mitt på
takytan, måtten var lösa texter med decimalpunkt och skalstocken ritades
en gång per vy. Session 132 rättar detta — flödet rör inget annat än
`startklart/generators/fasadritning.py`, `fasad_geometri.py`,
`scripts/e2e_131_fasad.py` och den nya testfilen.

- `fasad_geometri.py:takyta_hojd(takform, bredd, vagghojd, nockhojd, y)`
  ger takytans höjd i meter på avstånd `y` från vänster långsida.
  Sadeltak och valmat: linjärt upp till nocken mitt på bredden och ner
  igen (`v + (n − v) · y/(bredd/2)` på vänstra halvan, speglat på
  högra). Pulpettak: linjärt från vägghöjd till nockhöjd över bredden.
  Platt: alltid vägghöjd.
- Långsidesvyn ritar nu taket. Sadeltak: takfotslinje på vägghöjden +
  nocklinje på nockhöjden över hela längden + lodräta gavelkanter.
  Valmat: nocklinjen är `max(längd − bredd, 0)` lång och centrerad;
  takfallen går från takfotens hörn till nockens ändar. Pulpettak:
  rektangel upp till nockhöjden. Platt: bara väggarna.
- Skorstenen börjar vid `takyta_hojd(skorsten_y_m)` i båda vyerna. I
  gavelvyn är den centrerad på `skorsten_y_m`; i långsidesvyn visas
  dess topp och övre del.
- Måttsättning med riktiga måttlinjer: `Vägg <v> m` och `Nock <n> m` på
  vänster sida från marklinjen, `Skorstenens topp <t> m` och
  `Skorsten över nock <o> m` på höger sida intill skorstenen,
  `<längd> m` eller `<bredd> m` under vyn. Alla tal med decimalkomma
  (`_fmt`/`_fmt1`). En enda skalstock 0–5 m på pappret (ritas i
  figurkoordinater, inte per vy). Marginal ≥ 10 mm.
- Ritningshuvudet: `<kommunnamn> kommun` (`Täby kommun`), beteckningen
  utan kommunprefix (`Lahäll 12:9`) via lokalt `_bet_utan_kommun` som
  följer kundguidens `(kommunnamn, beteckning)`-signatur.
- Meta utökad: `nocklinje_mm_langsida` (= `nockhöjd × 10` mm),
  `nocklinje_m_valmat` (= `max(längd − bredd, 0)` när takform=valmat,
  annars `None`), och skorstenens nederkant/topp i meter + mm för
  båda vyerna.

Skarpa körningar: `scripts/e2e_131_fasad.py --ut output/e2e_132` kör
de fem kommunerna; `--varianter` ritar valmat, pulpettak och
sadeltak-med-skorsten-på-sidan (y = bredd/4) för 0160. Ingen koppling
in i produktflödet.

## Ritmotor, session 133

Granskningen av session 132 visade fyra brister: ritningshuvudet stod
`LAHÄLL 12:9` i den riktiga körningen (testet använde gemener som
indata, men Lantmäteriet ger versaler); vyerna skrev `Fasad långsida`
och `Fasad gavel` utan att visa vilken fasad som ritades;
Danderyds granskare vill veta vilken fasad som påverkas; Österåker
vill se skorstenens utseende; och L-formade hus ritas som sin
omslutande rektangel utan varning.

- `fasad_geometri.py:fasad_vaderstreck(vinkel_grader, sida)` ger
  väderstrecket i åtta steg (`norr`, `nordost`, `öster`, `sydost`,
  `söder`, `sydväst`, `väster`, `nordväst`). Vinkeln är definierad i
  `byggnad_matt` som `math.degrees(math.atan2(lang_dy, lang_dx))`
  normaliserad till `[0, 180°)` — grader från positiva x-axeln
  (öster), motsols. Långsidans normal väljs som den som pekar närmast
  söder; gavelns som den närmast öster/väster.
- `fasad_geometri.py:formavvikelse(polygon)` =
  `1 - polygon.area / polygon.minimum_rotated_rectangle.area`,
  avrundat till två decimaler. `meta['form_varning']` = `formavvikelse
  > 0.15`. Ingen text på ritningen; informationen är i meta för
  framtida gatekeepers.
- `fasadritning.py` importerar nu `full_beteckning` från
  `startklart/utils/beteckning.py`; `_bet_utan_kommun` parsar
  beteckningssträngen (trakt + block + enhet), kör `full_beteckning`
  och strippar kommunprefixet. `'LAHÄLL 12:9'`, `'TÄBY LAHÄLL 12:9'`
  och `'MENJA 6'` ger `'Lahäll 12:9'` respektive `'Menja 6'`.
- `rita_fasadritning(d)` tar valfria `polygon` (lista av hörn i
  SWEREF 99 TM) och `skorsten_punkt` (SWEREF 99 TM). Finns båda ritas
  en planskiss (skala 1:200, märkt `Planskiss 1:200`) i bladets nedre
  del — polygonens riktiga hörn, en norrpil, skorstenens läge som fylld
  kvadrat, A- och B-pilar längs valda fasaders normalvektorer.
  Vyernas rubriker får `(A)` respektive `(B)`. Saknas något ritas
  ingen planskiss och ingen väderstreck.
- `d['skorsten_beskrivning']` (valfri, ≤ 80 tecken, t.ex.
  `'Stålskorsten, svart, Ø 150 mm'`) skrivs under `Skorsten` i båda
  vyerna och i ritningshuvudet.
- `meta` utökad med `fasad_vaderstreck_langsida`,
  `fasad_vaderstreck_gavel`, `formavvikelse`, `form_varning`,
  `skorsten_beskrivning`.

Skarpa körningar: `scripts/e2e_131_fasad.py --ut output/e2e_133` för
alla fem; `--bara-kod 0160 --skorsten-beskrivning '...'` för
`output/e2e_133/0160_beskrivning/`. Ingen koppling in i produktflödet.

## Rättningar i planskissen och inkoppling i API:t, session 134

Granskningen av session 133 visade: planskissen var inte i 1:200,
A/B-pilarna pekade bort från huset, norrpilen och texten
`Planskiss 1:200` låg långt från skissen, och skorstensbeskrivningen i
gavelvyn gick in i måttlinjen `Skorsten över nock` när skorstenen
stod nära högra kanten. Dessutom hade `fasadritning.py` ingen koppling
in i produktflödet.

- Planskissen ritas i exakt 1:200 via konstanten
  `_PLANSKISS_MM_PER_M = 5.0`. `_rita_planskiss` räknar polygonens
  axel-bbox i mm (`bbox_w_m × 5`, `bbox_h_m × 5`) och centrerar den i
  sidbredden. `meta['planskiss_langsida_mm']` ger längsta sidan i mm
  (12,4 m polygon → 62,0 mm). `meta['planskiss_bbox_mm']` ger
  `(minx, miny, maxx, maxy)` i mm.
- Norrpilen placeras vid `max(bbox-minx − 6 mm, 5 mm)` och
  `Planskiss 1:200`-texten vid `max(bbox-miny − 1,5 mm, 2 mm)` —
  båda inom 15 mm av bbox. `meta['planskiss_norrpil_mm']` och
  `meta['planskiss_text_mm']` exponerar positionerna.
- A- och B-pilarna i `_rita_ab_pilar` går nu från utsidan
  (`fasad/2 + 7 mm`) mot mitten (`fasad/2 − 0,5 mm`) med pilspets på
  innerändan och bokstaven 3 mm utanför pilens början. `fasad` är
  `byggnad_bredd_m` för A och `byggnad_langd_m` för B.
- Skorstensbeskrivningen i vyerna skrivs rakt ovanför skorstenens
  topp (`va='bottom'`, `ha='center'`) så att den aldrig krockar med
  höger-sidans måttlinjer. `meta['skorsten_text_langsida_y_m']` och
  `meta['skorsten_text_gavel_y_m']` är båda `sk_topp + 0.2`;
  `meta['matt_overst_*_m']` är `sk_topp`.

Inkoppling i API:t: `/api/generate/eldstad` tar nya valfria fält
`takform`, `vagghojd_m`, `taklutning_grader`, `nockhojd_m`,
`skorsten_over_nock_m` (standard 1,0) och `skorsten_beskrivning`.
Fälten läses i `startklart/routes/eldstad.py:_las_fasad_falt(request)`
ur `request._form` (inte via FastAPIs `Form()` — frontend wire-upen
görs i session 135 och `tests/test_frontend_kontrakt.py` kräver därför
ingen `fd.append`). `_validera_fasad_falt` kastar 400 med svensk text
och fältets namn vid ogiltigt värde. Finns fälten och ingen uppladdad
fasadritning: servern räknar `byggnad_matt(target_poly)` och
`skorsten_lage(target_poly, (bounds[0]+placement_x, bounds[1]+placement_y))`
och sparar `fasadritning_1.pdf` i projektmappen; `_dokument['fasad']`
plockar den. Uppladdad fasad vinner över fälten. Formvarning
(`meta['form_varning']`) läggs i `upload_warnings` och visas på
resultatsidan med befintlig varningsväg.

Skarpa körningar: `scripts/e2e_134_fasad.py` kör mot
`http://localhost:8000` i standardmiljö — fem kommuner med fälten
(`output/e2e_134/<kod>/`) och 0160 utan fälten
(`output/e2e_134/0160_utan/`), jämför zip-listorna.

## Skorstenens läge och utanpåliggande skorsten, session 136

Beslut 2026-10-13: skorstenen ritas där eldstaden placeras på
planritningen (ingen separat punkt för skorstenen). Vid rökkanal
`utanpaliggande` står skorstenen utanför ytterväggen; den ritas från
marken längs väggen upp till toppen (nock + över).

- `fasad_geometri.py:utanpaliggande_lage(polygon, placement)` räknar
  lokala (sx, sy) via `skorsten_lage`, mäter avstånd till alla fyra
  väggar i rektangeln och projicerar placement på närmsta vägg. Namnet
  är `gav_a` eller `gav_b` (kortsidorna) respektive `lang_a` eller
  `lang_b` (långsidorna). Returnerar (projicerad punkt 0,5 m utanför
  väggen i världskoord, väggens namn, (ux, uy) i lokala koord med
  offset).
- `routes/eldstad.py` kallar `utanpaliggande_lage` i stället för
  `skorsten_lage` när `rokkanal_typ=='utanpaliggande'`. `_d_fasad` får
  `rokkanal_typ`, `_utanpa_nearest` och `skorsten_punkt` = projicerad
  punkt. `fasadritning_meta.json` sparas i projektmappen med
  `skorsten_x_m`, `skorsten_y_m`, `rokkanal_typ`, `utanpa_nearest`.
- `fasadritning.py:_rita_vy_langsida` och `_rita_vy_gavel` ritar
  skorstenen från marken (`sk_bot=0`) när `rokkanal_typ=='utanpaliggande'`.
  Är närmsta vägg en gavel ritas skorstenen vid den gaveln i långsid-
  vyn (x=0 eller x=langd); är den en långsida ritas den vid
  långsidekanten i gavelvyn (x=0 eller x=bredd). Validatorn tillåter
  `sx`/`sy` utanför byggnadens dimensioner när rokkanal är
  utanpaliggande.
- Planskissen ritar den svarta kvadraten vid `skorsten_punkt`, som för
  utanpåliggande ligger utanför polygonen vid närmsta vägg (0,5 m
  offset i väggens normalriktning).

Kommunnamn fullt (session 136): `startklart/utils/beteckning.py` har
tabellen `_KOMMUN_FULLT_NAMN` och funktionen `kommunnamn_fullt(kn)`
som ger `T\u00e4by kommun`, `Norrt\u00e4lje kommun`, `Vallentuna
kommun`, `\u00d6ster\u00e5kers kommun`, `Danderyds kommun`.
`fasadritning.py:_rita_huvud` och `kundguide.py:_undertext` använder
samma funktion — ingen kopia.

Skarpa körningar: `scripts/e2e_136.py` kör 0160 och 0162 default,
samt 0160 med eldstaden i hörnet (`horn`) och 0160 med rökkanal
`utanpaliggande` (`utanp`). Fasadritning renderas till PNG via
`pypdfium2` för granskning.

## Regel för vyer, session 138

En fasad ritas sedd utifrån mot fasaden. Betraktarens vänster är
vänster på ritningen.

- Mot söder: väster till vänster, öster till höger.
- Mot väster: norr till vänster, söder till höger.
- Mot norr: öster till vänster, väster till höger.
- Mot öster: söder till vänster, norr till höger.

Session 132–136 renderade båda vyerna i lokal (sx, sy) utan att
spegla när den valda fasaden pekade åt ett håll där den lokala
axeln pekade motsatt betraktarens höger. 0160\_horn visade
skorstenen till höger i båda vyerna fastän eldstaden låg i husets
sydvästra hörn (söder är viewer's left i mot söder-vyn).

Session 138 rättar detta:

- `fasad_geometri.py:wall_info(polygon)` ger per vägg (`lang_a`,
  `lang_b`, `gav_a`, `gav_b`) en dict med `normal` (ytterriktning i
  världskoord), `axis_m` (väggens längd), `flip` och `vaderstreck`.
  `flip=True` betyder att den lokala axeln längs väggen pekar
  motsatt betraktarens höger-vektor. Beräknas ur korsprodukten mellan
  lang- och kort-riktning.
- `fasad_geometri.py:valj_vyer(polygon, nearest=None)` returnerar
  `(wall_A, wall_B, walls)`. Utan `nearest`: A = långsida mot söder,
  B = gavel mot öster (som tidigare). Vid `nearest in ('lang_a',
  'lang_b')` väljs chimney-väggen som A och B blir default-gaveln.
  Vid `nearest in ('gav_a', 'gav_b')` väljs chimney-väggen som B
  och A blir default-långsidan. Så en av vyerna är alltid väggen
  skorstenen sitter på vid utanpåliggande.
- `fasadritning.py:_rita_vy_langsida` och `_rita_vy_gavel` tar ett
  `flip`-argument. När `flip=True` byter funktionen `sx_vy =
  langd - sx_vy` resp. `sy_vy = bredd - sy_vy` just innan skorstenen
  ritas, så den hamnar på rätt sida i betraktarens perspektiv.
- Meta har nya nycklar `vy_langsida_vagg`, `vy_gavel_vagg`,
  `vy_langsida_flip`, `vy_gavel_flip`, `skorsten_x_m_i_langsida_vy`
  och `skorsten_x_m_i_gavel_vy`.

Skarpa körningar: `scripts/e2e_138.py` kör 0160 (mitten), 0160\_horn
(SV-hörn) och 0160\_utanp\_n/\_o/\_s/\_v (skorsten vid norra, östra,
södra, västra väggen) till `output/e2e_138/`. Fasadritningarna
visar skorstenen på rätt sida enligt regeln ovan och planskissens
A/B-pilar pekar mot de ritade fasaderna.

Knapptexter i 390 px (`static/css/main.css`): `.seg-btn` fick
`white-space: normal; overflow-wrap: anywhere; word-break:
break-word; line-height: 1.2`. `#eld-atgard.seg .seg-btn` och
`#eld-tak-val.seg .seg-btn` har `flex: 1 1 calc((100% - 6px) / 2)`
så två-knappars segmentgrupper får halv bredd per knapp i stället
för 1/5 som gäller 10-knappars rökrör-segmentet.

## Pulpettaket i spegelvänd gavelvy, session 140

Session 138 rättade skorstenens x-position i spegelvända vyer men lät
takfallet för pulpettaket ritas åt samma håll som utan spegling —
skorstenen flyttades men pulpettakets höga sida pekade åt fel håll.

- `fasadritning.py:_rita_tak_gavel(ax, bredd, vagg, nock, takform,
  flip=False)` tar nu ett `flip`-argument. När takform är `pulpettak`
  och `flip=True` ritas sluttningen från `(0, nock)` till `(bredd,
  vagg)` i stället för `(0, vagg)` till `(bredd, nock)`, och den
  lodräta väggförlängningen flyttas från höger (`x=bredd`) till
  vänster (`x=0`). Övriga takformer är oförändrade i gavelvyn.
- `_rita_vy_gavel` passerar sitt redan beräknade `flip`-värde vidare
  till `_rita_tak_gavel`.
- Meta har ny nyckel `pulpettak_hogsida_gavel`: `hoger` när
  `vy_gavel_flip=False` (lokal y-axel pekar åt betraktarens höger,
  pulpettaks höga sida vid y=bredd hamnar till höger), `vanster` när
  `vy_gavel_flip=True`. För annan takform än `pulpettak` är värdet
  `None`.

Tester (`tests/test_ag3_pulpettak_gavel.py`): rektangel 12×8 i öst-väst-
och nord-sud-orientering med skorstenen i varje hörn — förväntad hög
sida räknas ur `wall_info(polygon)['gav_x']['flip']` utan att anropa
ritkoden. Utanpaliggande skorsten på öster/väster-vägg väljer den
gaveln som B och förväntad hög sida räknas med `nearest=gav_a/gav_b`.
Sadeltak ger `pulpettak_hogsida_gavel is None`.
