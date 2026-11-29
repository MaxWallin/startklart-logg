# AVSLUTSRAPPORT session 475 (2026-11-10)

Spec `/Users/max/StartKlart/output/spec/475_skorsten_over_nock.md` (3626 B). Dagsession pa main. Ingen deploy.

## VM — baslinje

Status: OK

HEAD lokalt och origin/main vid start:

```
99e0465c89cd1e637bd68460fb0cd27ecbe85da6
99e0465c89cd1e637bd68460fb0cd27ecbe85da6
```

Reproducerade vardet lokalt (LAHALL L-form, invandig, eldstad nara yttervagg):

```
skorsten_over_nock_m: -1.32
nvi_fall: 2
nvi_min_over_taktackning_m: 1.2
nvi_min_over_nock_m: None
uppfyllt: True
avstand_cc_nock_m: 5.2
nockhojd_m: 5.45
skorsten_beraknad: True
bygg: 13.7 10.6
sx,sy: 12.0 10.5
```

Kartlaggning:
- Vardet berakas i `startklart/generators/fasadritning.py:113-135` i `_berakna_nvi_info`: `over = round((takbel + min_tb) - nock_ref, 2)`. For fall 2 (lutning > 25 grader, avst_cc > 2,3 m) och invandig skorsten nara yttervagg (dar takbel << nock) blir `over` negativt.
- Tilldelas `d['skorsten_over_nock_m']` pa rad 859, returneras i meta pa rad 1077.
- Klienten speglar in `d.meta.skorsten_over_nock_m` i `#eld-skorsten-over-nock-m` pa `static/js/eldstad.js:2547-2550` utan intervallkontroll.
- Falt som paverkas: dolt textfalt (-0,3), reglage/range (klampat till 0,3 - desynkat), serverns meta och PDF (korrekt -0,3). Payload till `/api/generate/eldstad` skickar INTE skorsten_over_nock_m nar `_eldFasadJust.skorsten=false` (`eldstad.js:2000, 2504`); servern berak nar samma varde internt. Kundens las-rad `#eld-skorsten-rad` anvander `nvi_min_over_taktackning_m` (1,2 m, positivt).

Underagenten regelexpert granskade mot `data/regler/skorstenshojd_nvi3000.json` och `docs/regler/skorstenshojd_nvi3000.md` + foto `nvi3000_skorstenshojd_foto_2026-11-05.jpg`. Granskningen sparad i `/Users/max/StartKlart/output/granskning_regel/475.md`:

```
Slutsats: -0,3 m ar inget raknefel. krav() i nvi3000.py foljer NVI 3000 fall 2:
ingen nock-referens, bara max(1,0 m, H) over taktackningen vid skorstenen.
_berakna_nvi_info beraknar over = topp − nock korrekt som geometrisk differens;
negativt varde betyder bara att mynningen ligger under nocken, vilket NVI 3000
tillater i fall 2 och fall 3.
```

Vardet ar riktigt (negativt tillatet enligt NVI 3000 fall 2).

Nyckelord: BASLINJE

## VN — rattning

Status: OK

Kodandring i `static/js/eldstad.js:2547-2554`: vid spegling av `meta.skorsten_over_nock_m` kontrolleras nu att vardet ligger i [0,3; 3,0]. Utanfor intervallet ror vi inte textfaltet eller reglaget (de forblir vid defaultvarde 1,0).

Minsta andring enligt spec-alternativ (b): hall isar "beraknat (server/PDF)" fran "kundens reglage".

- Serverberaknad PDF/meta oforandrade — skorstensritningen visas fortfarande korrekt (skorsten topp under nock i fall 2).
- Payload till `/api/generate/eldstad` oforandrad (reglagets varde skickas bara nar `_eldFasadJust.skorsten=true`; defaultvardet 1,0 skickas inte heller eftersom justera-flaggan ar false).
- E-tjanstfalt oforandrade.
- Ingen regelandring, ingen regeltextandring.

Diff:

```
         if (soEl && !_eldFasadJust.skorsten && typeof d.meta.skorsten_over_nock_m === 'number'
             && d.meta.skorsten_over_nock_m >= 0.3 && d.meta.skorsten_over_nock_m <= 3.0) {
           soEl.value = _eldFmtKomma(d.meta.skorsten_over_nock_m, 1);
           if (soR) soR.value = String(d.meta.skorsten_over_nock_m);
         }
```

Nyckelord: skorsten

## VO — tester, bilder, avslut

Status: OK

Nytt `tests/test_skorsten_nock_475.py` (3 tester):
1. Enhetstest pa `rita_fasadritning` for LAHALL L-form invandig nara yttervagg: assertar `meta['skorsten_over_nock_m'] < 0.3`, `nvi_fall == 2`, `nvi_min_over_taktackning_m >= 1.0`, `uppfyllt is True`.
2. Playwright dator 1440x900 riktiga /api/eldstad/* (bara unpkg/OSM mockas): aktivt steg `eldp4f` kontrolleras, dolt textfalt och reglage ligger i [0,3; 3,0], las-raden innehaller `taktackningen`.
3. Playwright iPhone 390x844 motsvarande.

Pytest fil-slutrad:

```
3 passed in 57.79s
```

Samlad korning (lokal server KUNDFLODE=1): `test_skorsten_nock_475 + test_befintlig_skorsten_424 + test_hojdreglage_449 + test_steg4_rader_414 + test_rattning_416 + test_frontend_kontrakt + test_docs_storlek + test_fasadritning_skorsten_bas_langsida + test_fasadritning_skorsten_langsida + test_fasadritning_skorsten_tak`:

```
66 passed, 6 warnings in 258.98s (0:04:18)
```

0 failed, 0 skipped.

Bild via riktiga flodet -> `/Users/max/StartKlart/output/e2e_475/steg4_invandig_dator.png` (1440x900, Taby LAHALL 12:9, Contura i8 Cosi, invandig, eldstad nara yttervagg). Bilden visar aktivt steg `4 Fasad` (grön), skorstensraden ordagrant:

```
Skorstenens höjd över taket beräknas enligt branschstandard: 1,2 m över taktäckningen (fall 2).
```

Justera-lanken synlig till höger. Fasadens forhandsvisning (PDF) i höger kolumn visar skorstens topp som ligger UNDER nocken i langsidan — det ar precis vad NVI 3000 fall 2 tillater nar skorstenen star langt fran nocken (cc=3,11 m som visas i raden `Avstånd cc skorsten–nock 3,11 m`).

Reglagetillstandet efter steg 4 (via playwright):

```
aktivt_steg: eldp4f
rad_text: Skorstenens höjd över taket beräknas enligt branschstandard: 1,2 m över taktäckningen (fall 2).
dolt_text: 1,0
reglage: 1
```

Dolda faltets varde (1,0) ligger inom [0,3; 3,0] — den gamla desynken (-0,3) ar borta.

STATUS.md uppdaterad: Session 475 overst, 'Senast uppdaterad: 2026-11-10 (session 475)'. Session 470 flyttad till `docs/status_arkiv.md`. STATUS.md 18061 B (< 20000 B).

Commit (STATUS.md + static/js/eldstad.js + tests/test_skorsten_nock_475.py + docs/status_arkiv.md i samma commit):

```
79548a3 475: dolt faltet speglas inte nar skorsten_over_nock_m ar utanfor [0,3; 3,0] (KUNDFLODE=1)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   99e0465..79548a3  main -> main
```

spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad.

granska.py --session 475 --bas 99e0465c89cd1e637bd68460fb0cd27ecbe85da6:

```
SKREV /Users/max/StartKlart/output/granskning/475.md
```

Nyckelord: granska

## Forslag

- Vid framtida rattning i denna del: overvag att doljer Justera-lanken `#eld-skorsten-justera-lank` nar NVI-fallet ar 2 eller 3 (dvs serverns beraknade `over` ar negativt). Idag fungerar reglaget men ger 1,0 m som startpunkt om kunden klickar Justera — vilket är inkonsekvent med "visa det vi har, kunden ska inte justera"-principen fran 15:00. Inte en bugg nu, men kan rensas i egen rattning.
- `data/regler/skorstenshojd_nvi3000.json:11` har `"version": "okänd utgåva"` och `"ikraft": "okant"`. Komplettera med NVI 3000-utgavan nar den gar att verifiera med leverantoren.
- Max veckograns nasten slut — jag har inte deployat, vilket spec kraver ("Ingen deploy"). Nar fönstret oppnar rekommenderas att 475 bakas in i nasta samlade deploy.

## HEAD sist

```
HEAD lokalt: 79548a360c5532879bbcc6257c39dcf78c3fd447
origin/main: 79548a360c5532879bbcc6257c39dcf78c3fd447
VPS       : ej kontrollerad (ingen deploy i session 475)
```
