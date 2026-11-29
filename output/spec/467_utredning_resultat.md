# Session 467 — Utredning: LM-forifyllning och tilluftsintag pa grannhus

Datum: 2026-11-09. Ingen kodandring, ingen deploy. Underlag: `output/spec/464_kartlaggning_resultat.md` (forslag 2, 5, 6, 9) + `output/utredning_467/lm_byggnad_ra.json` + `output/granskning_regel/467.md`.

## B. Lantmateriets forifyllning

Projektets LM-anrop sker via `startklart/api/lantmateriet.py`. Byggnader hamtas som GPKG via `DL1_BYGGNAD_URL` (`startklart/config/__init__.py:21`), lager `byggnad`. Falten i produktens GPKG for alla fem pilotkommuner (0115, 0117, 0160, 0162, 0188) ar identiska: `objektidentitet`, `versiongiltigfran`, `lagesosakerhetplan`, `lagesosakerhethojd`, `ursprunglig_organisation`, `objektversion`, `objekttypnr`, `objekttyp`, `insamlingslage`, `byggnadsnamn1..3`, `husnummer`, `huvudbyggnad`, `andamal1..5`, `geometry`. Prov mot en byggnad i var kommun:

| Kommun | Fastighet | Byggnader | andamal1 (byggnad 0) | objekttyp (byggnad 0) |
| --- | --- | --- | --- | --- |
| 0160 Taby | LAHALL 12:9 | 2 | `Bostad;Smahus friliggande` | `Bostad` |
| 0188 Norrtalje | MARUM 8:32 | 1 | `Bostad;Smahus friliggande` | `Bostad` |
| 0115 Vallentuna | HACKSTA 1:14 | 6 | `Ovrig byggnad;` | `Ovrig byggnad` |
| 0117 Osteraker | MARGRETELUND 13:4 | 6 | `Komplementbyggnad;` | `Komplementbyggnad` |
| 0162 Danderyd | MENJA :6 | 2 | `Bostad;Smahus friliggande` | `Bostad` |

Tackning 5/5 for samtliga fem fall. Ravärden: `output/utredning_467/lm_byggnad_ra.json`.

Falt i LM:s byggnads-GPKG matchade mot fragestallningen:

| Fragestalt till kunden | Finns i LM? | Kvalitet | Foreslagen mappning till vart falt | Fallback |
| --- | --- | --- | --- | --- |
| Byggnadstyp (bostad/komplement/ovrig) | JA — `andamal1` (+ `andamal2..5`) + `objekttyp` | Full tackning i de fem proven. Vardelista fran objekttypnr; vanliga: `Bostad`, `Industri`, `Samhallsfunktion`, `Verksamhet`, `Ekonomibyggnad`, `Komplementbyggnad`, `Ovrig byggnad`. | `eld-byggnadstyp` kan forifyllas med huvudbyggnadens (`huvudbyggnad='Ja'`) `andamal1`-vardet. | Dropdown som i dag. |
| Antal vaningar | NEJ | — | — | Kunden fyller i (som i dag). |
| Vagghojd / Nockhojd | NEJ (fallet `lagesosakerhethojd` ar en osakerhet, inte byggnadshojd) | — | — | Reglage i fasadsteget (som i dag). |
| Takform (sadeltak/pulpet/valm/platt) | NEJ | — | — | Kunden valjer (som i dag). |

Rekommendation:
- **Bygg forifyllning av byggnadstyp (`andamal1`)**. Falt finns, tackning 5/5, kostar inget extra — redan betalt LM-anrop i eldstadsflodet (`startklart/routes/eldstad.py:89` `find_byggnader_within`). Mappningen: valj byggnaden med `huvudbyggnad='Ja'` som skar fastighetsgransen; lager bostad -> 'enbostadshus', komplement -> 'komplementbyggnad', ovrig -> 'annan byggnad'.
- **Bygg INTE forifyllning av antal vaningar, vagghojd, nockhojd, takform.** Ingen av dessa finns i Byggnadsverk-GPKG. En ny LM-produkt kravs: `Hojddata, Laserdata Skog 2 / Markmodell+Ytmodell` (STAC_HOJD_URL finns i `config/__init__.py:18`) + egen bearbetning (segmentering, takplan-detektion). Det ar en kostnad och en flera veckors insats — kraver Max.

## C. Tilluftsintag pa grannhus

### Regelkallor (underlag: `output/granskning_regel/467.md`, regelexpert)

- Anmalanspliktighet enligt PBF 6:5 omfattar bade installation och vasentlig andring av eldstad/rokkanal: `docs/regler/kallor/pbf_2011_338.txt:1492-1497`.
- Vasentlig andring omfattar byte som ger andrade eldningsforhallanden/rokgastemperaturer: `docs/regler/kallor/taby_eldstad.txt:118`, `docs/regler/kallor/vallentuna_eldstad.txt:58`.
- NVI 3000 i `data/regler/skorstenshojd_nvi3000.json` + `startklart/rules/nvi3000.py` reglerar bara skorstenshojd over taktackning/nock och 10 m-linjen till hogre byggnad. Grannens tilluftsintag ingar inte.
- BBR 6:741 (rokgasutslapp) och BFS 2024:8 (hygien/halsa/miljo) ar INTE hamtade i projektets kallor (`docs/regler/kallor/kallor_metadata.json:280-302, 304-314` — `fil: null`, Blazor-SPA blockerade hamtning). Kalla saknas for den principregel som i praktiken anvands i kommunernas handlaggning ('rokgasutslapp sa placerat att olagenhet inte uppkommer').
- Inga konkreta meter-matt for avstand skorstensmynning <-> grannens tilluftsintag finns i nagon kommunal kalla (0115, 0117, 0160, 0162, 0188) eller i Boverkets hamtade sidor. Enda meter-regeln pa bygglovssidan galler PBL 9:8 p. 3 om skorsten >20 m / narmare grans an hojden (`docs/regler/kallor/boverket_pbl_skorsten.txt:2760`), inte tilluftsintag.

### Kommunfaltet idag

Alla fem kommuner har ett motsvarande falt, valfri textarea (`startklart/data/byggr/*.json`):

| Kod | field_def_id | Etikett | Hjalptext |
| --- | --- | --- | --- |
| 0115 Vallentuna | `VA-PBL_487_field` | 'Tilluftsintag pa grannhus' | (saknas) |
| 0117 Osteraker | `OST-BYGG-PBL_487_field` | 'Tilluftsintag pa grannhus' | 'Ange om det finns nagra narliggande grannar som har tilluftsintag i narheten av tankt placering av rokror.' |
| 0160 Taby | `TAB-BYGG-PBL_487_field` | 'Om det finns nagra tilluftsintag pa grannhus som kan storas av roken' | (saknas) |
| 0162 Danderyd | `DAN_PBL_487_field` | 'Tilluftsintag pa grannhus' | (saknas) |
| 0188 Norrtalje | `PBL_487_field` | 'Om det finns nagra tilluftsintag pa grannhus som kan storas av roken' | (saknas) |

### Forslag: en gemensam fraga, lika for alla tre rokkanal-lagen

Beslut B-464-C ('samma kommentar som A'): fragan ska stamma overens for ny invandig rokkanal, ny utanpaliggande och befintlig skorsten.

Fragetext (tre svarsalternativ + kompletteringsfalt):

> **Finns det kanda tilluftsintag pa grannhusen i narheten av skorstensmynningen?**
>
> ( ) Nej, inte vad jag kanner till.
> ( ) Ja — beskriv kort var:
>   `[textfalt, 0-400 tecken]`
> ( ) Jag vet inte.

Placering i flodet: i steg 2 (Uppgifter), som sista falt under sektionen **Rokkanal** direkt efter varumarke/modell, for alla tre lagen. Svaret skrivs ordagrant in i kommunens `PBL_487`-falt (via `startklart/mejl/upload.py` eller motsvarande e-tjanstbrygga). Nar kunden svarar 'Nej' skickas 'Nej, inga kanda tilluftsintag pa grannhus i narheten av skorstensmynningen.' Nar kunden svarar 'Jag vet inte' skickas 'Fastighetsagaren kanner inte till om det finns tilluftsintag pa grannhusen i narheten.'

Motivering:
- Fragan ar lika for nytt och befintligt, eftersom vasentlig andring av eldstaden kan ge andrade rokgastemperaturer och byggregelns principkrav galler aven da (kalla: `docs/regler/kallor/taby_eldstad.txt:118`, `docs/regler/kallor/vallentuna_eldstad.txt:58`).
- Kunden kan svara pa en befintlig skorsten lika sa — de narliggande grannarnas intag ar samma oavsett om skorstenen ar ny eller gammal.
- Svaret 'Jag vet inte' ar tillatet eftersom fragan i kommunernas e-tjanster idag ar valfri och ingen regelkalla sager att svaret maste innehalla meter-matt.

Kraver Max:
- (a) Godkannande av att fragan laggs in i kundflodet (ny fraga = ny regelpost i `data/regler/` + eventuell post i `_sparrar/undantag.json` om den ar utkast; se regelgaranti 434 i CLAUDE.md).
- (b) Vald fragetext (ovan ar ett forslag; alternativet 'Jag vet inte' ingar sa att textarean kan vara tom).
- (c) Oversyn av BBR 6:741 + BFS 2024:8 nar Blazor-blockeringen kan undkommas (Boverket), sa att en principformulering kan citeras.

## Rekommendationer

| Punkt | Rekommendation | Beroende |
| --- | --- | --- |
| B1 | Bygg forifyllning av byggnadstyp fran `andamal1` i eldstadsflodets steg 1. | Ingen extra LM-produkt. Ingen kostnad. |
| B2 | Bygg INTE antal vaningar / hojd / takform fran LM. | Kraver Hojddata + bearbetning. Kostnad: Max. |
| C1 | Infor gemensam fraga om tilluftsintag pa grannhus i steg 2, samma for alla tre rokkanal-lagen. | Max godkanner fragetexten + ny regelpost under `data/regler/`. |
| C2 | Hamta BBR 6:741 + BFS 2024:8 nar det gar (idag blockerat av Blazor). | Kraver att Max/manuell hamtning tar fram texten. |

Slut.
