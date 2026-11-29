# 613 — Kartlaggning: tillverkarnas regler for skorstenshojd och taklutning mot NVI 3000

Dagsession 2026-11-23. Bara kartlaggning, ingen kodandring, ingen deploy.

Nuvarande regel i repot: `data/regler/skorstenshojd_nvi3000.json` + `docs/regler/skorstenshojd_nvi3000.md` (fall 1-3 med 2,3 m horisontellt, 0,4 m over nock, 25-graderstrosklen). Dessa rors inte.

## AUG — Leta

Verktyg: `pdftotext` (poppler) finns ej installerat lokalt. `/usr/local/bin/pdf2txt.py` (pdfminer.six) anvandes i stallet — detta aterger samma brodtext men bevarar inte alltid radbrytningar perfekt.

Lokala PDF:er under `output/produktinfo/` som har en explicit skorstensregel (Contura kaminer och Jotul-datablad hanvisar bara till "skorstensleverantoren" / "nationella regler" och citeras ej):

```
output/produktinfo/contura/iav_Premodul__C3_98130__C3_98130_20AIR_SE.pdf  (Premodul 130/130 AIR)
output/produktinfo/contura/iav_Premodul__C3_98200_SE.pdf                  (Premodul 200)
output/produktinfo/contura/iav_Premodul__C3_98200_AIR_SE.pdf              (Premodul 200 AIR)
output/produktinfo/contura/iav_Premodul_skorstenssystem_se.pdf            (Premodul skorstenssystem)
output/produktinfo/contura/iav_Premodul_skorstenssystem_TL_se.pdf         (Premodul TL)
output/produktinfo/contura/iav_Premodul_skorstenssystem_TL_C800_se.pdf    (Premodul TL C800)
output/produktinfo/schiedel/Schiedel_Monteringsanvisningar_Permeter_Permeter_20Air__20v1.1_2026_11_01.pdf
```

Ovriga Schiedel-anvisningar lokalt (Isokern DM, Fornax, Proteus, Hekla, Polaris) saknar explicit mynningshojdsregel — de hanvisar till "svenska byggregler, brandskyddskrav och branschpraxis" generellt.

Kompletterande publika anvisningar (GET, 1 s mellan anrop, sparade under `output/korningar/613/kallor/`):

```
kallor/Montageanvisning_NVI3000.pdf   7,4 MB  https://backoffice.brasvarmegruppen.se/.../Montageanvisning_NVI3000.pdf
kallor/Montageanvisning_NVI2000.pdf   4,9 MB  https://backoffice.brasvarmegruppen.se/.../Montageanvisning_NVI2000_210202.pdf
kallor/Jeremias_Stal_skorsten_SWE_v3.1.pdf  3,1 MB  https://cdn.abicart.com/.../Jeremias_Stal_skorsten_SWE_v3.1.pdf
```

Ordagranna citat (max 3 rader), fil + sida:

**Premodul 130 / 130 AIR SE (sida 6)** — `iav_Premodul__C3_98130__C3_98130_20AIR_SE.pdf`
```
SKORSTENSHOJD OVER TAK
Allmant rad i byggreglerna ar att skorstenen bor mynna minst 1 m over taktackning
och alltid over taknocken.
```

**Premodul 200 SE och 200 AIR SE (sida 6)** — identisk formulering: "bor mynna minst 1 m over taktackning och alltid over taknocken".

**Premodul skorstenssystem / TL / TL C800 SE (sida 4)** — `iav_Premodul_skorstenssystem_se.pdf` m.fl.
```
Skorstenshojd over tak
Enligt rekommendation i byggreglerna bor skorstenen mynna 1 m over taktackningen.
Om sarskilda forhallanden foreligger kan hojden aven faststallas genom en
skorstensberakning.
```
(Ingen explicit "alltid over nocken"-formulering i dessa tre dokument.)

**Schiedel Permeter v1.1 2026-11-01 (sida 7)** — `Schiedel_Monteringsanvisningar_Permeter_Permeter_20Air__20v1.1_2026_11_01.pdf`
```
Enligt rekommendation i byggreglerna bor skorstenen mynna 1 meter over
taktackningen. Om sarskilda forhallanden foreligger kan hojden aven
faststallas genom en skorstensberakning.
```
(Identisk med Premodul skorstenssystem — ordagrant samma mening.)

**Schiedel Isokern DM Dubbelmodul v2.1 2026-08-01** — ingen hojdregel, bara: "Skorstenen maste armeras om den har en fri hojd pa mer an 2 meter over tak eller fristaende." Inga krav pa mynning, nock eller taklutning.

**Schiedel Fornax 10.2025 (sida 2)** och **Proteus 10.2025 (sida 1)** — endast generellt: `Gallande svenska byggregler, brandskyddskrav och branschpraxis for installation av eldstader, skorstenar och tilluftssystem ska alltid foljas.` Ingen matt-regel.

**Schiedel Polaris (EN) / Hekla** — ingen mynningshojd/nock-regel pa svenska eller engelska.

**NVI 3000 montageanvisning (sida 6)** — `kallor/Montageanvisning_NVI3000.pdf`, utgivare NVI - Naldens Varmeindustri AB, www.nvi.se
```
Skorstenshojd over tak
Enligt Boverkets byggregler skall takhuven na en meter over takytan och alltid over nocken.
Detta om inte sarskilda forhallanden foreligger t. ex. intilliggande byggnader m.m.
```
(Figurtext: "Over nock / Minst 1 meter over taktackning / >1,2 meter".)

**NVI 2000 montageanvisning (sida 6)** — `kallor/Montageanvisning_NVI2000.pdf`
```
SKORSTENSHOJD OVER TAK
Ar avstandet fran nock <2,3 meter rekommenderas en monteringshojd over nock pa 0,4 meter.
```
(Detta ar den enda hittade kallan i det lokala/publika materialet som explicit sager 2,3 m / 0,4 m over nock. NVI 3000-anvisningen innehaller alltsa INTE denna detaljregel — den lyder enbart "en meter over takytan och alltid over nocken".)

**Jeremias Stal skorsten SWE v3.1 (sida 7)** — `kallor/Jeremias_Stal_skorsten_SWE_v3.1.pdf`
```
Byggbestammelser angaende skorstenens hojd i forhallande till takets hogsta punkt
(Miljoministeriet)
1,0m = brandsakert tak, 1,5m = flis- eller spantak
```
(Ref. till FINLANDS Miljoministeriet, inte Boverket — oversatt dokument. Ej direkt tillamplig i Sverige.)

**Boverket BBR 5:4 / ny BBR 2025** — ej hamtad som PDF (ingen publik PDF i spec-listan), men formuleringen ar entydigt citerad pa Schiedels och Varmekoncepts guide-sidor samt pa utkiken.net:
- taklutning <= 5 grader: skorsten mynnar minst 1 m over takytan;
- taklutning 5-20 grader: minst 0,4 m over nock ELLER minst 1 m fran takytan;
- taklutning > 20 grader: minst 0,4 m over nock ELLER horisontellt avstand minst 2,3 m till takytan.
Enligt flera kallor galler denna detaljerade BBR 5:4-regel aldre BBR (fram till 2026-06-30). Fran 2026-07-01 galler nya Boverkets byggregler 2025:4 dar kravet forenklats till "minst 1,0 m over taktackningen" — kravet att mynna over nock finns inte langre i foreskriftstext.

## AUH — Jamfor

Jamforelse mot `data/regler/skorstenshojd_nvi3000.json` (NVI 3000-dokumentet enligt foton 2026-11-05):
- Nuvarande regel har tre fall: horisontellt avstand till nock < 2,3 m -> >=0,4 m over nock + >=1 m over taktackning; taklutning > 25 grader + avstand >= 2,3 m -> H = 2,3*tan(lutning); ovrigt >=1 m over taktackning. Grundkrav alltid >=1,0 m over taktackning.

Tabell per kalla (kap-tabell/gradmall for hal-storlek vid taklutningar listas separat och jamfors ej med hojdregeln):

| Kalla (dokument, utgava, sida) | <=25° | >25° | Horisontellt avstand till nock | Minsta hojd over tak | Over nock | Hanvisar till | Skillnad mot NVI 3000 i repot |
|---|---|---|---|---|---|---|---|
| NVI 3000 montageanvisning, u.d. (filnamn utan datum), sida 6 | samma regel for alla lutningar | samma | ingen matt-regel | 1 m over takytan | ALLTID over nock | Boverkets byggregler | **Mildare** (ingen 0,4 m over nock, ingen 2,3 m-check). Explicit "alltid over nocken" men utan avstand. |
| NVI 2000 montageanvisning 2021-02-02, sida 6 | ej fallsatt | ej fallsatt | < 2,3 m -> rek. 0,4 m over nock | ej angivet i citerat avsnitt (grundkravet 1 m anges i NVI 3000) | Rekommendation vid narhet | Boverkets byggregler (implicit) | **Likvardig** med nuvarande regel for fall 1 (<2,3 m). Saknar fall for > 25°. |
| Premodul 130/130 AIR 2023 (CE-ar), sida 6 | bor >=1 m over taktackning + over nock | samma | ingen | 1 m over taktackning | ALLTID over nock | Byggreglerna (allmant rad) | **Stricter** an NVI 3000 (alltid over nock oavsett avstand), **mildare** an nuvarande regel (ingen 2,3 m/0,4 m-specifikation). |
| Premodul 200 och 200 AIR SE, sida 6 | samma som 130 | samma | ingen | 1 m | ALLTID over nock | Byggreglerna | Som ovan. |
| Premodul skorstenssystem / TL / TL C800 SE, sida 4 | bor mynna 1 m over taktackningen | samma | ingen | 1 m | ej uttryckligen | Byggreglerna (rekommendation) | **Mildast** — namner ej nock. Darmed svagare an nuvarande regel. |
| Schiedel Permeter v1.1 2026-11-01, sida 7 | samma som Premodul skorstenssystem | samma | ingen | 1 m | ej uttryckligen | Byggreglerna | **Mildast**, identisk formulering med Premodul skorstenssystem. |
| Schiedel Isokern DM v2.1 2026-08-01 | ingen | ingen | ingen | ingen | ingen | - | Ingen regel i citerat material. |
| Schiedel Fornax 10.2025 / Proteus 10.2025 | ingen | ingen | ingen | ingen | ingen | svenska byggregler + branschpraxis (generellt) | Ingen matt-regel. |
| Jeremias Stal skorsten SWE v3.1, sida 7 | - | - | - | 1,0 m brandsakert tak; 1,5 m flis/span | - | Miljoministeriet (FINLAND) | **Ej Sverige-regel**; mildare for standardtak, strangare for spantak. |
| Boverket BBR 5:4 (aldre BBR, enligt webb-citat Schiedel/Varmekoncept/Utkiken) | 5-20°: 0,4 m over nock eller 1 m fran takyta; > 20°: 0,4 m over nock eller 2,3 m horisontellt | > 20°: samma som ovan | 2,3 m horisontellt | 1 m (<=5°) | 0,4 m (5-20° och >20°, alternativt) | BBR 5:4 | **Likvardig/identisk** med nuvarande regel for 2,3 m och 0,4 m, men gransen gar vid 5°/20°, inte 25°. Daremot forsta fallet (<2,3 m) matchar. |
| Nya BBR 2025:4 (obligatorisk 2026-07-01, enligt webb-citat) | 1 m over taktackningen | samma | ingen | 1 m | **nock-kravet borttaget** | Boverket | **Mildast** av alla — identisk med Premodul skorstenssystem / Schiedel Permeter-formuleringen. |

Sotarens/SSR:s och Boverkets formuleringar citeras i kallorna enbart indirekt (ingen SSR-pamflett hittad i de hamtade PDF:erna; endast "Skorstensfejarmastaren kan i regel formedla denna tjanst" / "vid tveksamhet radgor med din Skorstensfejarmastare"). BBR citeras enbart via tredjehandskallor pa webben (Schiedel inspiration-sidor, Varmekoncept, Utkiken).

Slutsats — finns en gemensam "branschstandard"?

- Alla hittade svenska tillverkar-anvisningar (Premodul, Schiedel Permeter, NVI 3000) hanvisar till **Boverkets byggregler/byggreglerna**, aldrig "NVI 3000" som egen standard. Formuleringen ar i praktiken **antingen** "minst 1 m over taktackningen" (Premodul skorstenssystem, Schiedel Permeter, nya BBR 2025:4) **eller** "minst 1 m over taktackningen OCH alltid over nocken" (Premodul 130/200, publicerade NVI 3000). Ingen tillverkare skriver ut fall 1-3 med 2,3 m / 0,4 m — den detaljerade regeln ligger pa Boverket (aldre BBR 5:4) och i NVI 2000-anvisningen.
- Den nuvarande regeln i `data/regler/skorstenshojd_nvi3000.json` (fall 1-3 med 2,3 m och 0,4 m) ar **inte NVI 3000**: den matchar NVI 2000-anvisningen (for det forsta fallet) och gamla BBR 5:4 (for alla tre fallen, forutom 25°-tvasket som BBR anger 20°). NVI 3000-anvisningen som NVI sjalvt publicerar innehaller **endast** den enkla regeln.
- Gemensam branschstandard: "Skorstenen bor mynna minst 1 m over taktackningen." Darefter spretar texten — Premodul 130/200 och NVI 3000 lagger till "och alltid over nocken", medan Schiedel Permeter och Premodul skorstenssystem/TL/C800 stannar vid 1 m.

Forslag pa formulering i handlingarna (Max beslutar, ingen andring gjord):

> `Skorstenens mynning ska na minst 1,0 meter over taktackningen. Enligt flera tillverkares anvisningar (Premodul, Schiedel Permeter, NVI 3000) ska mynningen aven na over taknocken. Fran 2026-07-01 krav Boverkets byggregler (BBR 2025:4) endast att mynningen gar minst 1,0 m over taktackningen.`

Alternativ (neutralare, utan tillverkarnamn):

> `Skorstenens mynning ska na minst 1,0 meter over taktackningen (Boverkets byggregler). Vid sarskilda forhallanden — t.ex. kort horisontellt avstand till nock, intilliggande byggnad eller brant taklutning — bor skorstensfejarmastaren konsulteras och vid behov en skorstensberakning goras.`

Noteringar till Max:
- Fotot fran 2026-11-05 som ligger till grund for nuvarande fall 1-3 i `skorstenshojd_nvi3000.md` kommer formodligen fran **NVI 2000** (eller aldre BBR 5:4-tryck), inte NVI 3000. Facit-flaggan `status: "facit"` bor granskas.
- Den publicerade NVI 3000-anvisningen (lankad fran brasvarmegruppen.se) ar den enda kand NVI-skriften som oppet lyder "NVI 3000" och den innehaller inte 2,3 m-regeln.
- Pa 2026-07-01 blev nya BBR 2025:4 obligatorisk. Nock-kravet forsvann i foreskriftstext. Skorstensfejarmastare och flera tillverkare fortsatter dock citera det aldre kravet som "branschpraxis".

## AUI — Avslut

Inga commits gjorda. Inga filer under `startklart/`, `static/`, `tests/`, `scripts/`, `data/`, `config/`, `docs/regler/` rorda. Endast skrivningar under `output/korningar/613/` (rapport, extraherad text, nedladdade PDF:er).

HEAD (main) och branch verifieras i avslutsrapporten nedan.

SAMLAT: OK
