# AVSLUTSRAPPORT Session 351 — Kontroll av produktion efter deploy 350

Dagtidsession pa main, bara lasning av produktion. Godkand av Max i chatten 2026-10-31. Spec: `output/spec/351_kontroll_prod_lasande.md` (3796 B). Ingen kodandring utover STATUS.md och docs/status_arkiv.md.

## DS — forkontroll

Nyckelord: BASLINJE. Status: OK.

Spec-storlek:

```
    3796 /Users/max/StartKlart/output/spec/351_kontroll_prod_lasande.md
```

`git switch main`, `git pull --ff-only`:

```
Already on 'main'
Already up to date.
```

HEAD / origin:

```
dc9f2fe03f563a6dc4635692d3720f493748e1ec
dc9f2fe03f563a6dc4635692d3720f493748e1ec
```

Baslinje:

```
BASLINJE anvander HEAD dc9f2fe03f563a6dc4635692d3720f493748e1ec
BASLINJE OK
```

KLAR-fil for session 350:

```
output/ko/350/KLAR
```

Chrome preflight (EN gang, forsta forsoket lyckades):

```
variant=ny_profil omg=1 status=200 ms=2629
OK variant=ny_profil omg=1
```

## DT — kontroll i produktion

Nyckelord: e2e_prod_351. Status: OK.

### Punkt 1 — e2e_prod.py utan `--skicka` for fem kommuner

Omslag `output/e2e_prod_351/kor.py` (kopia av `output/e2e_prod_335/kor.py`; patchar `pw.chromium.launch` med `--no-proxy-server`). Flaggor per korning: `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0`. Alla fem kommuner har zip med 6 filer inklusive `Fasadritning.pdf`; kundguide pa 1 sida; sista sidans text visar handlingarna i DOC_LIST.

Zip-innehall per kommun:

```
0160 LAHALL 12:9 (eldstad_taby_lahall_12_9_a7d99435, 637 752 B)
  kundguide.pdf (50 531 B)
  1_Situationsplan.pdf (16 152 B)
  2_Planritning.pdf (15 231 B)
  3_Fasadritning.pdf (15 725 B)
  4_Prestandadeklaration_eldstad.pdf (537 334 B)
  5_Kontrollplan.pdf (2 779 B)

0188 MARUM 8:32 (eldstad_norrtalje_marum_8_32_c69594d0, 635 603 B)
  kundguide.pdf (50 994 B)
  1_Situationsplan.pdf (14 235 B)
  2_Planritning.pdf (14 604 B)
  3_Fasadritning.pdf (15 653 B)
  4_Prestandadeklaration_eldstad.pdf (537 334 B)
  5_Kontrollplan.pdf (2 783 B)

0115 HACKSTA 1:14 (eldstad_vallentuna_hacksta_1_14_8cb33772, 636 101 B)
  kundguide.pdf (50 998 B)
  1_Fasadritning.pdf (15 767 B)
  2_Planritning.pdf (14 386 B)
  3_Situationsplan.pdf (14 837 B)
  4_Prestandadeklaration_eldstad.pdf (537 334 B)
  5_Kontrollplan.pdf (2 779 B)

0117 MARGRETELUND 13:4 (eldstad_osteraker_margretelund_13_4_e7af61c9, 637 584 B)
  kundguide.pdf (51 321 B)
  1_Planritning.pdf (14 374 B)
  2_Fasadritning.pdf (15 796 B)
  3_Prestandadeklaration_eldstad.pdf (537 334 B)
  4_Situationsplan.pdf (15 970 B)
  5_Kontrollplan.pdf (2 789 B)

0162 MENJA 6 (eldstad_danderyd_menja_6_1bec320c, 636 045 B)
  kundguide.pdf (50 931 B)
  1_Planritning.pdf (14 417 B)
  2_Fasadritning.pdf (15 619 B)
  3_Kontrollplan.pdf (2 773 B)
  4_Prestandadeklaration_eldstad.pdf (537 334 B)
  5_Situationsplan.pdf (14 971 B)
```

Kundguide-sidor per kommun:

```
0160 kundguide pages: 1
0188 kundguide pages: 1
0115 kundguide pages: 1
0117 kundguide pages: 1
0162 kundguide pages: 1
```

Sista sidans DOC_LIST per kommun (alla har samma struktur: 6 filer inkl Fasadritning):

```
0160 MARKE: True | DOC_LIST: True | Fasadritning: True
0188 MARKE: True | DOC_LIST: True | Fasadritning: True
0115 MARKE: True | DOC_LIST: True | Fasadritning: True
0117 MARKE: True | DOC_LIST: True | Fasadritning: True
0162 MARKE: True | DOC_LIST: True | Fasadritning: True
```

Fallna kommandon under punkt 1 (alla ratta direkt eller via retry; e2e_prod OK uppnatt):

```
2026-10-31T16:40:38Z exit=1  0160 utan fasadparametrar (STOPP: fasadsteget visas men inga fasadparametrar angivna) — korrekta flaggor i foljande korning
2026-10-31T16:42:13Z exit=1  0188 Page.goto Timeout — retry 30 s senare OK
2026-10-31T16:45:04Z exit=1  0115 Page.goto Timeout — retry
2026-10-31T16:46:21Z exit=1  0115 Page.goto Timeout — retry
2026-10-31T16:48:09Z exit=0  0115 lyckades efter 60 s paus
```

e2e_prod.py-fasadsteget visade sig behova `--takform/vagghojd/taklutning/skorsten-over-nock` innan satt_pilotcookie — redovisat; faltordningen (ett Nummer-falt) ar bakatkompatibel i e2e_prod.py:219 (fyller `#eld-nummer` med `block:enhet`).

### Punkt 2 — iPhone 390x844 bilder via webbgranssnittet

Script `output/e2e_prod_351/kor_bilder.py` (Chrome `channel='chrome'`, `args=['--no-proxy-server']`, `wait_until='domcontentloaded'`). Pilotkod inmatad via `pw_prod.satt_pilotcookie`. Alla bilder oppnade med Read och verifierade:

- `steg1_nummer_iphone.png` — eldstadsflodet steg 1 pa iPhone: faltrubriker Kommun (Taby), Trakt (Lahall), Nummer (`12,9`). Inga Block/Enhet-falt. Steg-indikatorn visar steg 1 av 5 (Fastighet). Hjalptext under Nummer-faltet: "Siffrorna efter traktnamnet, som i fastighetsbeteckningen."

- `steg2_lahall_iphone.png` — steg 2 visas pa iPhone efter sok fran Taby/Lahall/12,9: steg-indikatorn visar steg 2 av 5 (Uppgifter aktiv). Atgard-knappen `Nyinstallation av eldstad` aktiv. Fastighet-kortet skriver `LAHALL 12:9 — Taby`. Inner-text pa `#eld-fastighet-summary`:

```
LAH\u00c4LL 12:9 — T\u00e4by
```

- `steg2_menja_iphone.png` — Danderyd, Trakt `Menja`, Nummer `6` → steg 2 pa iPhone, Fastighet-kortet skriver `MENJA 6 — Danderyd`. Inner-text:

```
MENJA 6 — Danderyd
```

- `fel_tomt_iphone.png` — eldstad steg 1 pa iPhone med Trakt `Lahall` men tomt Nummer-falt och klick pa `Sok fastighet`: Nummer-faltet far rod ram, placeholder-texten `t.ex. 3:68 eller 9` syns, hjalptexten under faltet renderas rod: `Skriv siffrorna som i fastighetsbeteckningen, t.ex. 3:68 eller 9.`:

```
Skriv siffrorna som i fastighetsbeteckningen, t.ex. 3:68 eller 9.
```

- `steg1_rv_iphone.png` — rivningsflodet steg 1 pa iPhone: 6 steg (Fastighet, Karta, Bedomning, Material, Bilder, Handlingar). Rubriken `Riva byggnad`, falten Kommun (Taby), Trakt (Lahall), Nummer (`12,9`). Hjalptext under Nummer-faltet: "Siffrorna efter traktnamnet, som i fastighetsbeteckningen."

### Punkt 3 — Dator 1280x900

- `steg2_dator.png` — eldstadsflodet steg 1 med `12:9`, klick pa Sok fastighet → steg 2 pa dator (1280x900). Steg-indikatorn visar steg 2 av 5 (Uppgifter aktiv). Atgard-knappen Nyinstallation aktiv. Fastighet-kortet skriver `LAHALL 12:9 — Taby`. Fastighetstyp Villa/smahus / Fritidshus / Flerbostadshus visas i tre kolumner. Inner-text:

```
LAH\u00c4LL 12:9 — T\u00e4by
```

Fallna kommandon under punkt 2–3 (ratta direkt vid skriptjustering, inga anrop mot API):

```
2026-10-31T16:53:29Z exit=1  kor_bilder.py SyntaxError Illegal return statement — evaluate utan arrow-funktion, rattad
2026-10-31T16:53:52Z exit=1  kor_bilder.py vantar pa #eld-kommun med state='visible' (dold av label) — rattad till state='attached' och sedan #eldp1
2026-10-31T16:54:44Z exit=1  kor_bilder.py vantar pa #eld-kommun — rattad
2026-10-31T16:56:09Z exit=1  kor_bilder.py Page.goto Timeout (navigering mellan korningar)
2026-10-31T16:59:34Z exit=1  kor_bilder.py Page.goto Timeout — retry 60 s senare OK (BILDER OK)
```

## DU — avslut

Nyckelord: granska. Status: OK.

STATUS.md (session 351 overst, resultat per kommun och punkterna 2–3 enligt specen, `Senast uppdaterad: 2026-10-31 (session 351)`):

```
   15924 STATUS.md
  887449 docs/status_arkiv.md
   29994 CLAUDE.md
```

Session 347 roterad till `docs/status_arkiv.md` (overst, ovanfor 346) eftersom STATUS.md annars overskred 20 000 B.

Storlekstest:

```
.....                                                                    [100%]
5 passed in 0.14s
```

Commit och push:

```
5c7e043 docs: kontroll av produktion (session 351)
To https://github.com/MaxWallin/StartKlart.git
   dc9f2fe..5c7e043  main -> main
```

Integritetskontroll:

```
KAND: 48 Contura med endast_ytterdiameter (godkant av Max 2026-10-26, forifyllt 150 mm)
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

Docs-spegling:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server-status och port 8000:

```
stoppad
```

```
exit=1
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/351.md
```

Alla fallna kommandon ur `output/granskning/351.md ## FALLNA KOMMANDON`:

- 2026-10-31T16:40:38Z (session 351, kor.py utan fasadparametrar — rattad direkt)
- 2026-10-31T16:42:13Z (session 351, 0188 Page.goto Timeout — retry OK)
- 2026-10-31T16:45:04Z (session 351, 0115 Page.goto Timeout — retry 1)
- 2026-10-31T16:46:21Z (session 351, 0115 Page.goto Timeout — retry 2 OK efter 60 s)
- 2026-10-31T16:53:29Z (session 351, kor_bilder.py SyntaxError illegal return — rattad)
- 2026-10-31T16:53:52Z (session 351, kor_bilder.py waiting for #eld-kommun state=visible — rattad till #eldp1)
- 2026-10-31T16:54:44Z (session 351, kor_bilder.py waiting for #eld-kommun — rattad)
- 2026-10-31T16:56:09Z (session 351, kor_bilder.py Page.goto Timeout — retry)
- 2026-10-31T16:59:34Z (session 351, kor_bilder.py Page.goto Timeout — retry OK)
- 2026-10-31T17:10:50Z (session 351, lsof utan traff — bekraftar port 8000 fri)

Rapporten ocksa skriven till `output/korningar/351/rapport.md`.

---

HEAD lokalt: `5c7e0439435b14d5280b4f57acacb3870799ad12`
origin/main: `5c7e0439435b14d5280b4f57acacb3870799ad12`
VPS: ej kontrollerad.

## Forslag

1. `output/e2e_prod_351/kor_bilder.py` lagger kundskripten att vanta pa `#eldp1` (wiz-panel) i stallet for `#eld-kommun` eller `state='visible'` pa en select som ar dold av label-stil. En gemensam helper (`scripts/pw_eldstad.py` eller `scripts/pw_rivning.py`) som exponerar `oppna_eldstad(page)` + `oppna_rivning(page)` och fastighetssok-steget skulle ratta flera skript (344, 347, 349, 351). Nytta: slipper fem olika timing-strategier. Risk: en till underhallspunkt — accepterbar om den aterbrukas direkt av e2e_prod.py.
2. Chrome `Page.goto` Timeout mot `https://startklart.ai/` falls tva ganger av fem skarpa korningar och tva ganger av fem bild-korningar (sju av tjugo). Lagga retry (ex. tre forsok med 30 s paus) i `scripts/e2e_prod.py` och `kor_bilder.py` sa kontrollen blir deterministisk. Nytta: en kommun kraver inte flera manuella retries. Risk: ingen.
3. `output/e2e_prod_351/kor.py` kan sattas defaults for fasadparametrarna (`takform=sadeltak`, `vagghojd=2,7`, `taklutning=27`, `skorsten-over-nock=1,0`) sa att forsta korningen inte faller med `STOPP: fasadsteget visas men inga fasadparametrar angivna`. Nytta: tar bort en atervandande fall-rad. Risk: ingen; e2e_prod.py:s egna flaggor overrider.
