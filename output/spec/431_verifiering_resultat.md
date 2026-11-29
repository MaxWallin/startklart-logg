# Session 431 - Verifiering av lagrum fran regelinventering (429)

Datum: 2026-11-06
Baslinje HEAD: b71db816b67ef62c858fe0f98f0aa33cfd785319
Kallor: docs/regler/kallor/ (metadata i kallor_metadata.json)

## Kallor hamtade

| Namn | URL | Hamtad | Storlek | sha256 |
|------|-----|--------|---------|--------|
| pbl_2010_900 | https://rkrattsbaser.gov.se/sfst?bet=2010:900 | 2026-11-06T19:48:40Z | 384615 | 46a147b3... |
| pbf_2011_338 | https://rkrattsbaser.gov.se/sfst?bet=2011:338 | 2026-11-06T19:48:42Z | 175674 | c7c7ee7c... |
| sfs_2025_974 | https://rkrattsbaser.gov.se/sfst?bet=2025:974 | 2026-11-06T19:48:44Z | 9275 | 2c03fc9d... (0 traffar - ej standalone) |
| avfallsforordning_2020_614 | https://rkrattsbaser.gov.se/sfst?bet=2020:614 | 2026-11-06T19:48:46Z | 282654 | f6a853b3... |
| lag_2000_832 | https://rkrattsbaser.gov.se/sfst?bet=2000:832 | 2026-11-06T19:48:49Z | 27249 | 8fca210e... |
| boverket_eldstad | https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/ | 2026-11-06T19:50:04Z | 810699 | 77934e72... (allm. anmalningsplikt-sida) |
| prop_2024_25_169 | https://data.riksdagen.se/dokument/HC03169.html | 2026-11-06T19:54:54Z | 3467816 | ec808e9c... |
| bet_2025_26_CU2 | https://data.riksdagen.se/dokument/HD01CU2.html | 2026-11-06T19:54:56Z | 230390 | 27f22cfd... |
| boverket_friggebod | - | - | 0 | EJ HAMTAD (404 pa alla provade URL:er) |
| boverket_attefall | - | - | 0 | EJ HAMTAD (404 pa alla provade URL:er) |
| boverket_solceller | - | - | 0 | EJ HAMTAD (404 pa alla provade URL:er) |

## Not om Lag 2025:974

Lag 2025:974 (andringslag) finns INTE som fristaende text i rkrattsbaser.gov.se - sokning med bet=2025:974 ger 0 traffar. Dock finns `Lag (2025:974)` som andringshanvisning 147 ggr i konsoliderad PBL (docs/regler/kallor/pbl_2010_900.txt). Andringslagen kommer fran Prop. 2024/25:169 "Ett nytt regelverk for bygglov" och Bet. 2025/26:CU2. Ikrafttradande i regeringens forslag var 1 december 2025 (motion S/V om 1 juli 2026 avslogs enligt bet. CU2). Lagens innehall ar helt inarbetat i konsoliderad PBL. Darfor har vi arbetat mot konsoliderad PBL i stallet for fristaende 2025:974.

Tidigare 9 kap 4a-4c §§ (attefall) finns INTE langre i konsoliderad PBL - de ersatts av nya 9 kap 4-5, 10-14 §§ (med delvis andra granser). Se detaljer nedan.

## Verifieringstabell

| Nr | Fil:rad | Kodens text | Utfall | Ratt lagrum / text enligt kalla | Kalla fil:rad |
|----|---------|-------------|--------|-------------------------------|---------------|
| 1 | startklart/actions/__init__.py:57 | "Anmalan kravs enligt PBL 6 kap 5 § vid installation/vasentlig andring av eldstad" | FEL LAGRUM | PBL 6 kap handlar om *genomforande av detaljplaner*, inte anmalan. Anmalningsplikten for eldstad finns i **PBF 6 kap 1 § 4** ("en installation eller vasentlig andring av en hiss, eldstad, rokkanal eller anordning for ventilation i en byggnad"). | docs/regler/kallor/pbf_2011_338.txt:1479-1498 |
| 2 | startklart/actions/resolver.py:118 | "Anmalan kravs vid installation av eldstad med ny rokkanal (PBL 6 kap 5 §). Sotarbesiktning..." | FEL LAGRUM | Samma som #1. Ratt: PBF 6 kap 1 § 4. Sotarbesiktning styrs av LSO (2003:778) 3 kap 4 § + BBR, inte PBL. | docs/regler/kallor/pbf_2011_338.txt:1479-1498 |
| 3 | startklart/actions/resolver.py:129 | "Anmalan kravs vid installation/andring av eldstad (PBL 6 kap 5 §)..." | FEL LAGRUM | Samma som #1. Ratt: PBF 6 kap 1 § 4. | docs/regler/kallor/pbf_2011_338.txt:1479-1498 |
| 4 | startklart/actions/resolver.py:108 | "Utanpaliggande skorsten inom detaljplan kraver bygglov som vasentlig fasadandring (PBL 9 kap 2 §)." | FEL LAGRUM | PBL 9 kap 2 § sager bara "En atgard kraver lov om det foljer av bestammelserna i detta kapitel". Fasadandring ligger i **PBL 9 kap 15 § 3** ("det i ett omrade som omfattas av en detaljplan gors en fasadandring pa en byggnad som inte ar ett en- eller tvabostadshus, en komplementbyggnad eller ett komplementbostadshus och andringen sker pa en fasad eller pa ett tak som vetter mot en allman plats"). OBS: fasadandring pa en- eller tvabostadshus kraver INTE bygglov enligt denna lydelse. | docs/regler/kallor/pbl_2010_900.txt:2583-2586, 2688-2700 |
| 5 | startklart/actions/resolver.py:142 | "Bygglov kravs - byggnaden ar kulturhistoriskt vardefull eller ligger inom skyddsomrade (PBL 9 kap 2 §)." | FEL LAGRUM | Skydd for vardefulla byggnader/omraden ligger i **PBL 9 kap 37-38 §§**, inte 9 kap 2 §. | docs/regler/kallor/pbl_2010_900.txt:2855-2860 |
| 6 | startklart/actions/resolver.py:153 | "Anmalan kravs nar installationen vasentligen paverkar barande konstruktion eller brandskydd (PBL 6 kap 5 §)." | FEL LAGRUM | Ratt: **PBF 6 kap 1 § 2** (barande delar) och **PBF 6 kap 1 § 3** (brandskydd), inte PBL 6 kap 5 §. | docs/regler/kallor/pbf_2011_338.txt:1487-1491 |
| 7 | static/index.html:1262 | "Anmalan kravs (PBL 6 kap 5 §) - kontrollplan maste lamnas in." | FEL LAGRUM | Anmalan: PBF 6 kap 1 §. Kontrollplan: PBL 10 kap 6 § (giltigt). | docs/regler/kallor/pbf_2011_338.txt:1479-1498, pbl_2010_900.txt:3744-3755 |
| 8 | scripts/e2e_201.py:69 | speglar #2 | FEL LAGRUM | Samma som #2. | - |
| 9-18 | fasadritning.py / routes/eldstad.py / kundguide.py / eldstad.js | "Krav enligt NVI 3000..." (0,4-1,0 m over nock/taktackning) | EJ I LAG | NVI 3000 ar en branschstandard (Skorstensfejarnas riksforbund), inte lag/foreskrift. Tidigare BBR 5:425 om skorstenshojd finns inte som allman regel i konsoliderad PBL/PBF. BBR/BFS 2024:7 kunde inte hamtas - EJ HAMTAD som direkt kalla, men anvandes i registret. | docs/regler/skorstenshojd_nvi3000.md |
| 19 | startklart/routes/attefall.py:156 | "Avstand till allman vag ... (krav >= 4.5 m enligt PBL 9 kap 4a)." | FEL LAGRUM + FEL INNEHALL | 1) PBL 9 kap 4a § finns INTE langre i konsoliderad PBL efter Lag 2025:974 (rubriken "5 a §" osv finns men inte 9 kap 4a §). 2) Ratt lagrum ar **PBL 9 kap 34 §**: "Det kravs bygglov narmare gransen an 4,5 meter eller inom ett omrade narmare an 30,0 meter fran ett jarnvagsspars mitt..." - OBS: *gransen* (tomtgrans), INTE "allman vag". | docs/regler/kallor/pbl_2010_900.txt:2807-2817 |
| 20 | startklart/routes/rivning.py:317 | samma text | FEL LAGRUM + FEL INNEHALL | Samma som #19. | docs/regler/kallor/pbl_2010_900.txt:2807-2817 |
| 21 | startklart/rules/attefall.py:42 | "Avstand till grans ... < 4.5 m - grannmedgivande kravs" | RATT (gransen), FEL LAGRUM (saknas) | PBL 9 kap 34-35 §§: 4,5 m fran gransen, grannarna kan medge skriftligen enligt 35 § 3. | docs/regler/kallor/pbl_2010_900.txt:2807-2833 |
| 22 | startklart/rules/attefall.py:6-14 | "max_single=30/50, max_ridge=4.0/4.5, pott=45.0/65.0 inom/utanfor detaljplan" | RATT INNEHALL, OTYDLIG KALLA | Ratta siffror enligt **PBL 9 kap 4 §** (inom detaljplan: 30/4,0/45) och **PBL 9 kap 5 §** (utanfor detaljplan: 50/4,5/65), bada "Lag (2025:974)". Kallan "Lag 2025:974" ar tekniskt korrekt som andringslag men den konsoliderade texten ar i PBL 9 kap 4-5 §§. | docs/regler/kallor/pbl_2010_900.txt:2589-2622 |
| 23 | startklart/actions/__init__.py:10 | "Max 15 kvm BYA, nockhojd max 4,0 m, min 4,5 m till grans" (attefall) | FEL INNEHALL | 15 kvm ar INTE attefall - det ar frigebodsstandard. Attefall efter Lag 2025:974 ar 30 kvm (inom detaljplan) enligt PBL 9 kap 4 §. 4,5 m till gransen stammer med PBL 9 kap 34 §. Koden blandar friggebod och attefall. | docs/regler/kallor/pbl_2010_900.txt:2589-2605, 2807-2817 |
| 24 | startklart/actions/__init__.py:188 | "Max 15 kvm, max 3 m nockhojd, bakom huvudbyggnaden, min 4,5 m till grans (friggebod)" | EJ I LAG (specifikt) + DELVIS RATT | "Friggebod" som begrepp finns INTE i PBL eller PBF (0 traffar). Innan Lag 2025:974 fanns en 15 kvm-regel i gamla PBL 9 kap 4 § - den ar nu ersatt av 30 kvm-regeln. Max 3 m nockhojd och "bakom huvudbyggnaden" finns inte som lagkrav i konsoliderad PBL efter reformen. 4,5 m till grans finns i PBL 9 kap 34 §. Boverkets friggebodssida EJ HAMTAD. | docs/regler/kallor/pbl_2010_900.txt:2589-2622 (saknar explicit "friggebod") |
| 25 | startklart/actions/__init__.py:121 | "Max 15 kvm, max 1,8 m over mark, direkt ansluten till en- eller tvabostadshus, inom 3,6 m fran huset" (altan) | EJ I LAG (siffrorna delvis), FEL INNEHALL | PBL 9 kap 19-20 §§ (Lag 2025:974): bygglov fors altan >1,8 m hojd inom 3,6 m fran byggnad eller >1,2 m i ovrigt. 15 kvm-granser finns INTE i lagen for altan; 50 kvm-pott finns i 10 kap 2 a § 5. Det "altan"-lovfria 15 kvm 1,8 m-regeln kom fran Prop. 2018/19:112 (gamla 9 kap 5 a §) - behover verifieras i konsoliderad PBL som nu har annan text. | docs/regler/kallor/pbl_2010_900.txt:2721-2728, 3693-3695 |
| 26 | startklart/actions/resolver.py:27-37 | "Max 30 kvm per byggnad (Lag 2025:974), totalt max 45 kvm, fr.o.m. 1 dec 2025" | RATT (inom detaljplan) | PBL 9 kap 4 § (inom detaljplan): 30,0 kvm per byggnad, 45,0 kvm sammanlagt. 1 dec 2025 ar ikrafttradedatum enligt regeringens forslag (bet CU2 avslog 1 juli 2026-motionen). | docs/regler/kallor/pbl_2010_900.txt:2589-2605 + bet_2025_26_CU2.txt:27,2560 |
| 27 | startklart/actions/resolver.py:162 | "Lovfri atgard for en- och tvabostadshus sedan 1 dec 2025 (Lag 2025:974)." (solceller) | FEL LAGRUM | Solceller-lovfriheten styrs av **PBL 9 kap 17 a §** som har kallan **Lag (2026:406)**, inte Lag 2025:974. Lydelse: "Trots 15 § 3 kravs det inte bygglov for en fasadandring som innebar att en solenergianlaggning satts upp eller vasentligen andras, om anlaggningen har en effekt om hogst elva kilowatt." Ingen egen lovfri-regel for *alla* en- och tvabostadshus utan enbart solenergianlaggningar upp till 11 kW. | docs/regler/kallor/pbl_2010_900.txt:2715-2718 |
| 28 | startklart/actions/__init__.py:83 | "Normalt lovfritt for en- och tvabostadshus sedan 1 dec 2025." (solceller) | FEL LAGRUM + FEL INNEHALL | Samma som #27. "Normalt lovfritt" overdriver - endast anlaggningar <= 11 kW; dessutom finns undantag for riksintresse totalforsvaret (9 kap 36 § 2) och vardefulla byggnader (9 kap 37-38 §§). | docs/regler/kallor/pbl_2010_900.txt:2715-2718, 2834-2852 |
| 29 | static/js/ui.js:180-194 | "Utan bygglov upp till 30 kvm x3, Utan bygglov sedan 1 dec 2025 (solceller)" | RATT (30 kvm), FEL LAGRUM (solceller) | 30 kvm x 3 (dvs 90 kvm) stammer inte med PBL 9 kap 4 § som har *sammanlagt* 45 kvm. 30 kvm x3 = 90 kvm kan avse en missforstadd tillbyggnad, komplementbyggnad OCH tillbyggnad-pott (30+30+30), men lagen sager 45 kvm sammanlagt for komplement och 30 kvm sammanlagt for tillbyggnad. Solceller - se #27. | docs/regler/kallor/pbl_2010_900.txt:2589-2605 |
| 30 | startklart/generators/kontrollplan_rivning.py:124 | "Enligt PBL 10 kap. 6-8 §§" | RATT | PBL 10 kap 6 § (kontrollplan: innehall), 7 § (anpassad till omstandigheterna), 8 § (egenkontroll/sakkunnig). | docs/regler/kallor/pbl_2010_900.txt:3744-3779 |
| 31 | startklart/generators/kontrollplan.py:37 | "Enligt PBL 10 kap. 6-8 §§ (komplementbyggnad)" | RATT | Samma som #30. | docs/regler/kallor/pbl_2010_900.txt:3744-3779 |
| 32 | startklart/generators/kontrollplan_rivning.py:8-81 | "12 kontrollpunkter hardkodade (Inventering farligt avfall, Asbest, PCB, ...)" | EJ I LAG | Konkret 12-punktslista finns INTE som sadan i avfallsforordning 2020:614. Forordningen (19 §) kraver utsortering av tra/mineral/metall/glas/plast/gips. 12-punktslistan ar branschstandard (sannolikt Sveriges Byggindustrier/Byggkontroll), inte lagkrav. | docs/regler/kallor/avfallsforordning_2020_614.txt:834-855 |
| 33 | startklart/generators/kontrollplan.py:40-61 | "10 kontrollpunkter hardkodade (Utsattning, Grundlaggning, Stomme, ...)" | EJ I LAG | Inte uttryckligt lagkrav - BBR-rutiner/branschstandard. | - |
| 34 | startklart/generators/kontrollplan_rivning.py:130 | "legend BH = Byggherre, E = Entreprenor, KA = Kontrollansvarig" | EJ I LAG (ej avsedd som lagrum) | Intern konvention. | - |
| 35 | startklart/rules/dop_val.py:13-15 | "('EN 16510', 3), ('EN 13229', 2), ('EN 13240', 1)" | EJ I LAG | EN-standarder - inte lagrum. EN 16510 ar modernast (2018), EN 13240 fran 2001. Ordningen ar branschpraxis. | - |
| 36 | startklart/dop/katalog.py:153,156 | "sektion = 'EN 16510' / 'EN 13240'" | EJ I LAG | Rubrik fran tillverkarens webbplats. | - |
| 37 | startklart/rules/produktdata.py:3-4 | "TUNG_ELDSTAD_KG = 400.0, GRANNHUS_TILLUFT_M = 10.0" | EJ I LAG | 400 kg: branschstandard (Boverkets allmanna rad tidigare). 10 m: branschstandard for tilluft/skorsten. Inget specifikt lagrum. | - |
| 38 | startklart/rules/produktdata.py:10 | "en_standard.startswith('EN 15250') -> tung_eldstad" | EJ I LAG | EN 15250 - europeisk standard for varmeagrande eldstader. Inte lagrum. | - |
| 39 | static/js/eldstad.js:2027,2031-2032 | "eldstadens vikt ar over 400 kg + ... varmelagrande (EN 15250)" | EJ I LAG | Samma som #37-38. | - |
| 40 | static/index.html:894 | "Kravs vid utanpaliggande skorsten, nar eldstaden vager mer an 400 kg eller kakelugn utan viktuppgift" | EJ I LAG | Samma som #37-38. | - |
| 41 | startklart/routes/admin.py:714 | "utanfor_scope: EN 1856-2 stods ej" | EJ I LAG | Internt produktscope-beslut. | - |
| 42 | static/js/admin_dop.js:432 | "EN 1856-2 (rokrorsanslutning) stods ej" | EJ I LAG | Samma. | - |
| 43 | startklart/rules/avstand_yttervagg.py:12 | "INRE_LINJE_M = 0.3 (yttervaggens tjocklek)" | EJ I LAG | Branschstandard / register-parameter. | - |
| 44 | startklart/rules/placering_zoner.py | "INRE_LINJE_M samma, duplicering" | EJ I LAG | Samma. | - |
| 45 | startklart/generators/kontrollplan.py:269 | "enligt lag (2000:832) om kvalificerade elektroniska signaturer" (fullmakt) | FEL LAGRUM (UPPHAVD) | Lag 2000:832 ar **UPPHAVD 2016-07-01 genom SFS 2016:561**. Fullmaktens hanvisning till lag 2000:832 stammer inte 2026. Ratt lagrum: **eIDAS-forordningen (EU) 910/2014** art. 3 och 25, kompletterad av **lag (2016:561) med kompletterande bestammelser till EU:s forordning om elektronisk identifiering**. | docs/regler/kallor/lag_2000_832.txt:191 "Forfattningen har upphavts genom: SFS 2016:561" |
| 46 | startklart/generators/kontrollplan.py:277 | "Information om personuppgiftsbehandling lamnas separat enligt GDPR art. 13." | EJ HAMTAD | GDPR-forordningen (EU) 2016/679 art. 13 inte hamtad i session 431. Hanvisningen ar sannolikt korrekt, men ej verifierad mot kallan. | - |
| 47 | startklart/rules/kommunkrav.py | "Fem pilotkommuner kravs-dict (lage, lage_kalla.url/citat, samlad_etikett, filtyper, max_mb)" | EJ I LAG (lokal) | Kommunens krav styrs av riktlinjer/e-tjanstsidor per kommun, inte generellt lagrum. Varje kommunkrav-rad bor darfor markeras med URL+hamtdatum per kommun (register-falt). | - |

## Summering

- **RATT**: 30, 31, 22 (innehall), 26, 29 (30 kvm): 5 st
- **FEL LAGRUM**: 1, 2, 3, 4, 5, 6, 7, 8, 19, 20, 27, 45: 12 st
- **FEL INNEHALL** (eller FEL LAGRUM+FEL INNEHALL): 23, 25, 28, 29, 19, 20: 6 st (nagra overlappar med FEL LAGRUM)
- **EJ I LAG** (branschstandard/intern): 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 24 (delvis), 25 (delvis), 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 47: ca 26 st
- **EJ HAMTAD** (direkt kalla): 21 (lagrum RATT men inte "PBL 9 kap 4a"), 46 (GDPR): 2 st
- Boverkets friggebod-, attefall- och solcellersidor: EJ HAMTAD (404 pa alla provade URL:er)

## Fel som syns for kund i produktion i dag (hog risk + fel)

1. **"PBL 6 kap 5 §" for eldstadsanmalan** (#1, 2, 3, 6, 7, 8) - felaktigt lagrum visas i resultatsida, mejl, kundguide, resolver-reason, UI-warnbox. Ratt lagrum ar **PBF 6 kap 1 § 4**. Produktpaverkan: varje eldstadsarende visar fel lagrum.
2. **"PBL 9 kap 2 §" for fasadandring/skorsten** (#4, 5) - fasadandring styrs av **PBL 9 kap 15 § 3**; skydd av vardefulla byggnader av **PBL 9 kap 37-38 §§**.
3. **"PBL 9 kap 4a §" for 4,5 m-regeln** (#19, 20) - lagrummet finns inte langre efter Lag 2025:974. Ratt: **PBL 9 kap 34 §**. Dessutom talar koden om "allman vag" medan lagen enbart namner "gransen" och 30 m fran jarnvagsspar.
4. **"Lovfri sedan 1 dec 2025" for alla solceller** (#27, 28) - bara solenergianlaggningar <= 11 kW enligt **PBL 9 kap 17 a § (Lag 2026:406)**, inte Lag 2025:974. Undantag for totalforsvarets riksintresse och vardefulla byggnader kvarstar.
5. **"Lag 2000:832" i fullmakt-PDF** (#45) - UPPHAVD 2016-07-01. Hanvisningen ar felaktig och forsvagar fullmaktens autenticitet. Ratt: **eIDAS (EU) 910/2014** + **lag 2016:561**.
6. **Friggebod-reglerna 15 kvm/3 m/4,5 m** (#24) - inte langre lagstadgat efter Lag 2025:974. 30 kvm/4,0 m galler nu. Om kunden skriver "friggebod 18 kvm" skulle appen troligen fortfarande tvinga bygglov trots att det ar lovfritt enligt nya 9 kap 4 §.
7. **"30 kvm x3" for lovfria komplement** (#29) - 90 kvm overdriver pottens 45 kvm. Risk att kunden bygger over lovgransen.

## Slutsats

Av 47 forekomster speglar 7 (hog risk) direkt felaktiga lagrum eller felaktigt innehall i det kunden ser. De skorstenshojdsreglerna (9-18) ar inte lagrum alls - de ar branschstandard och bor markeras som sadana. Lag 2025:974 ar en andringslag som inarbetats i PBL; direkt hanvisning till konsoliderad PBL 9 kap 4-5, 15, 17 a, 34 §§ ar mer precist an att hanvisa till andringslagen som sadan.

Nasta steg (forslag, ej utfort): uppdatera koden sa att hanvisningar gar till konsoliderad PBL/PBF, infor registerradstext i stallet for hardkodade citat, uppdatera fullmakt-PDF till eIDAS-ref.
