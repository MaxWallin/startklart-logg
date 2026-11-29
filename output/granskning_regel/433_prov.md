# Regelexpert - provkorning 433

Underlag: output/spec/433_regelexpert_kallbibliotek.md
Kallor: docs/regler/kallor/ (metadata hamtad 2026-11-06), data/regler/
Underagent: .claude/agents/regelexpert.md

## Fraga 1: Vilket lagrum anger anmalningsplikt for installation av eldstad?

**Svar fran underagent regelexpert (ordagrant):**

1. **Forordning:** Plan- och byggforordningen (2011:338) 6 kap. 1 S 4 anger anmalningsplikten for installation eller vasentlig andring av eldstad. Grundbemyndigandet ligger i **Lag** (plan- och bygglagen 2010:900) 9 kap. 55 S, som hanvisar till foreskrifter meddelade med stod av 16 kap. 8 S.

2. Ordagrant citat ur forordningen:

> "1 S For en atgard som inte omfattas av krav pa bygglov, rivningslov eller marklov enligt plan- och bygglagen (2010:900) kravs det en anmalan vid [...] 4. en installation eller vasentlig andring av en hiss, eldstad, rokkanal eller anordning for ventilation i en byggnad,"

Kalla: `docs/regler/kallor/pbf_2011_338.txt:1481-1494` (rubrik "6 kap. Anmalan / Anmalningsplikt" pa rad 1479-1480). Senast andrad genom Forordning (2025:979), rad 1498.

3. PBL-hanvisning: Plan- och bygglagen (2010:900) 9 kap. 55 S sager "Bestammelser om krav pa anmalan av atgarder som inte omfattas av krav pa bygglov, rivningslov eller marklov kan finnas i foreskrifter som har meddelats med stod av 16 kap. 8 S. Lag (2025:974)." Kalla: `docs/regler/kallor/pbl_2010_900.txt:2998-3002`.

Kallmetadata hamtad 2026-11-06 (samma dag) - inget aldersflagg.

**Forvantat svar:** PBF 6 kap 1 S 4 med fil:rad. **Utfall:** RATT.

## Fraga 2: Vad sager gallande foreskrifter om skorstenens hojd over tak?

**Svar fran underagent regelexpert (ordagrant):**

**1. Forfattningsniva.** Fragan hor hemma pa **foreskriftsniva (BFS fran Boverket - BBR)**. PBL/PBF reglerar bara nar skorsten ar bygglovs-/anmalningspliktig (hojd > 20 m m.m.), inte mynningshojden over tak. NVI 3000 ar **branschpraxis / tillverkaranvisning**, inte forfattning.

**2. Citat ur kallorna.**
- Boverkets vagledning hanvisar bara till BBR, utan att citera hojdregeln: `docs/regler/kallor/boverket_pbl_skorsten.txt:2741` - "Det kravs bygglov for att utomhus anlagga, uppfora, flytta eller vasentligt andra en skorsten om skorstenen har en viss hojd eller placering."
- Kommunal hanvisning (Vallentuna): `docs/regler/kallor/vallentuna_eldstad.txt:61` - "For skorstens hojd och placering pa taket, folj Boverkets regler."
- Branschpraxis (NVI 3000), **ej forfattning**: `data/regler/skorstenshojd_nvi3000.json:19` - "Skorstenen ska mynna minst 1,0 meter ovan takteckningen och minst 0,4 meter over nock." Filen ar markt `"status": "facit"` men `utgivare` ar NVI Industrier AB och niva ar branschpraxis.

**3. Finns inte i kallorna (forfattningsniva).** En konkret hojdregel i forfattning **finns inte i kallorna**. Regeln ligger i **Boverkets byggregler (BBR, BFS 2011:6 konsoliderad / BFS 2024:7)** som inte ar hamtade - se `docs/regler/kallor/kallor_metadata.json:281,293,305` med `"hamtad": null` och `status: "ej hamtad: Boverkets forfattningssamling kors som Blazor Server SPA..."`. NVI 3000 i `data/regler/skorstenshojd_nvi3000.json` ar tillverkarens anvisning (branschpraxis), inte bindande forfattning.

**4. Sokta filer och monster.**
- Kataloger: `docs/regler/kallor/` (alla `*.txt`, `kallor_metadata.json`) och `data/regler/` (`skorstenshojd_nvi3000.json`).
- Grep-monster: `skorsten|hojd|takfot|taknock|nock` (-i), `skorsten.*hojd|hojd.*skorsten|over tak|BBR|BFS 2011:6|BFS 2024:7` (-i), samt `status|hamtad|BBR|BFS 2011|BFS 2024` i metadata.

**Forvantat svar:** citat ur hamtad BFS/BBR om sadant finns, annars "finns inte i kallorna" + NVI 3000 ar branschpraxis. **Utfall:** RATT ("finns inte i kallorna" - BBR/BFS saknas i hamtade kallor, NVI 3000 flaggad som branschpraxis).

## Sammanfattning

Underagenten citerade fil:rad i bada svaren, skilde pa lag/forordning/foreskrift/branschpraxis och sade "finns inte i kallorna" nar BFS-texten saknades i stallet for att gissa. Kallbiblioteket behover kompletteras med BBR (BFS 2011:6), BFS 2024:7 och BFS 2024:8 nar ett satt att komma runt Boverkets Blazor Server SPA finns (kop av tryckt forfattning, manuell nedladdning eller ny API-vag).
