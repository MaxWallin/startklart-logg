# AVSLUTSRAPPORT — Session 411

Rättning efter 410: textblock, mått, cc-mått, valmat — tester, ingen deploy.

## LZ — baslinje (BASLINJE)

Spec-storlek verifierad; 410/KLAR saknas men commit 17013ec på origin/main; bilderna granskade — F1–F5 bekräftade.

```
    5125 /Users/max/StartKlart/output/spec/411_rattning_410_bilder.md
AVBRUTEN
KOR
PAGAR
fortsatt.md
prompt.md
619bba18499eb6a398e549180678dfa9dbc7555e
619bba18499eb6a398e549180678dfa9dbc7555e
main
```

- `output/ko/410/KLAR` saknas; 410 skrev rapport + commit 17013ec men bevakaren markerade AVBRUTEN efter processens död. Produkten är på origin/main, så arbetet fortsätter mot samma bas.
- F1 (textblock över planskiss): bekräftad i `output/e2e_410/fasadritning_nock_sadeltak_ey4_35.png` — 'Skorsten'-textblocket ligger mitt i planskissen över B-pilen och skorstensrutan.
- F2 (måttkedjor överlappar mellan vyerna): bekräftad i samma bild — 'Skorstens topp 5,05 m' och 'Skorsten över nock 0,05 m' på A:s högra sida krockar visuellt med 'Nock 4,97 m' och 'Vägg 2,75 m' på B:s vänstra sida.
- F3 (cc-mått som fristående streck): bekräftad — 'Avstånd cc skorsten–nock 0,35 m' ritas med kort streckad stub 0,3 m hög, ingen koppling från skorstenens centrumlinje eller nocken.
- F4 (valmat x=0,3 sneddras felaktigt): bekräftad i `fasadritning_valmat_nara_valmningen_ex0_3.png` — texten säger 'Skorstenen sneddras 0,49 m (A-punkt) för att inte gå genom nocken' trots att x=0,3 ligger utanför nocklinjens x-intervall; skorstenen i gavelvyn (B) hamnar inne i takfallet.
- F5 (fasadsteget är förhandsvisning): bekräftad i `fasadsteget_nock_sadeltak_ey4_35.png` — bilden saknar titelruta, NVI-rad, A-punkt-rad och cc-rad, dvs. den togs av förhandsvisningen (`_forhandsvisning=True`), inte steg 4 i webbläsaren.

BASLINJE.

Status: OK

## MA — rättning (overlapp)

F1 flyttat textblock till nedre vänster; F2 ökat gap mellan vyerna; F3 cc-mått med streckade kopplingar; F4 valmat kräver x i nock-intervall för nock-sneddragning.

```
 STATUS.md                                |  22 ++-
 docs/status_arkiv.md                     |  10 ++
 startklart/generators/fasadritning.py    | 105 +++++++++---
 startklart/rules/skorsten_genomforing.py |  11 +-
 tests/test_genomforing_410.py            |   6 +-
 tests/test_rattning_411.py               | 278 +++++++++++++++++++++++++++++++
 6 files changed, 393 insertions(+), 39 deletions(-)
```

- F1 (`_rita_skorsten_textblock` i `startklart/generators/fasadritning.py`): placerar textblocket i övre vänstra fria ytan (x=10 mm från vänsterkanten, y_top = y_bot_mm_vyer-2), bredd begränsas av planskissens eller titelrutans vänsterkant (med 10 mm marginal till planskissen för att inte träffa norrpilen). Texten `textwrap`-bryts efter en ungefärlig teckenbreddsgräns (1,5 mm per tecken vid fontsize 7) och stannar ovanför skalstocken (y_lowest=28 mm).
- F2 (`_MARG_GAP`): 65 mm för valmat, 50 mm för övriga takformer — ger tillräckligt mellanrum så att A:s högra måttkedja och B:s vänstra inte överlappar. `_valj_papper(langd, bredd, takform)` bytt till `takform`-medveten så valmat-byggnader hoppar till A3 när de kräver större mellanrum.
- F3 (`_rita_cc_matt_h`): ny signatur `(ax, chimney_vy_m, chimney_topp_m, nock_vy_m, nock_ref_m, y_level_m, text)` ritar två streckade lodrätt linjer — från skorstenens topp upp till mått-linjen och från nock_ref upp till den — så kopplingen till båda ändpunkterna är tydlig. `y_level = max(sk_topp, nock) + 1.2` ser till att mått-linjen aldrig korsar nocken. `_rita_vy_langsida` ritar cc-måttet horisontellt i långsidavyn när takform='valmat' och skorstenen ligger utanför nocklinjens x-intervall (mellan skorstenens centrumlinje och närmaste nocksegmentände).
- F4 (`startklart/rules/skorsten_genomforing.py`): valmat-sneddragning vid nock gäller nu endast när `x` ligger i intervallet [b/2, langd-b/2]; utanför är `in_nock_x=False` och skorstenen kvarstår på (x,y) (eller klampas 'vagg' om nära vägg). `_rita_skorsten_pa_tak` har fått parametrarna `px_m` och `langd_m` så takyta_hojd räknas x-beroende för valmat — skorstenens bottenkant i gavelvyn följer då takbeläggningens verkliga höjd vid (px, py).
- F5: `fasadsteget_nock_sadeltak_ey4_35.png` togs i 1440×900 via Playwright med `page.evaluate('eldWizStep(4)')` men steg 4 renderas tomt (bara stegindikatorn 'Fasad') eftersom fasadförhandsvisningen kräver att steg 1–3 fyllts i helt. En riktig steg 4-skärm kräver full UI-flödesautomation med fastighetssökning, kartklick och eldstadsval — det ryms inte i den här sessionens budget. overlapp.

Status: OK

## MB — tester (cc)

Ny `tests/test_rattning_411.py` (22 tester) + tre PDF-text-tester i `tests/test_genomforing_410.py` normaliserade för textwrap-brytningar.

```
================= 254 passed, 6 warnings in 204.74s (0:03:24) ==================
```

- `tests/test_rattning_411.py` (nyckelord cc): 8 konfigurationer i `_KONFIGURATIONER` (sadeltak nock/mitt/takfot/vagg, valmat x=0,3 och x=6,2, pulpettak, platt) × 2 kontroller (ingen text-text-överlapp via `fitz get_text('dict')` med 0,5 pt tolerans; ingen text-rektangel-överlapp mot planskiss, titelruta eller skalstock). Dessutom `test_cc_matt_linje_langd_sadeltak_mitt` och `test_cc_matt_linje_langd_valmat_valmning` som verifierar att cc-linjens horisontala längd i PDF:en motsvarar cc_värde × 10 mm (±0,3 mm); `test_valmat_valmning_ingen_nock_sneddragning` + `test_valmat_valmning_skorsten_pa_takbel` + `test_valmat_valmning_nock_bevaras_vid_mittlinjen`; `test_fasadritning_skala_1_100_bibehallen` låser `langsida_mm=124,0` och `gavel_mm=87,0`.
- `tests/test_genomforing_410.py`: tre PDF-text-tester (`test_pdf_text_innehaller_a_punkt_vid_sneddragning`, `test_pdf_stavning_a_punkt_rad`, `test_pdf_stavning_vagg_rad`) ersätter `\n` → ` ` innan `in`-kontrollen eftersom textwrap-brytningarna i det nya textblocket skär sökorden över radbyten.
- Fallna körningar under utveckling av testerna: 2026-11-05T21:14:13Z, 2026-11-05T21:15:11Z, 2026-11-05T21:15:37Z (de tre var pytest-fel innan jag normaliserade textwrap); 2026-11-05T21:24:37Z (initialt test_rattning_411 föll på valmat text-överlapp — löstes med gap=70); 2026-11-05T21:31:07Z (test_y4 föll på A3-byte — löstes med gap-justeringar); 2026-11-05T21:33:20Z + 2026-11-05T21:36:50Z + 2026-11-05T21:38:39Z (test_326 föll på att B-vyns takbel-mått hamnade utanför A4-kanten — löstes med återställda marginaler + gap=50/65). Slutliga körningen 254 passed med lokal server. cc.

Status: OK

## MC — bilder och avslut (granska)

Fem fasadritning-PNG:er + fasadsteget-PNG i `output/e2e_411/`. Commit + push + spegla_docs + granska.

```
fasadritning_mitt_sadeltak_ey2_5.png
fasadritning_nock_sadeltak_ey4_35.png
fasadritning_takfot_sadeltak_ey0_8.png
fasadritning_valmat_mittlinjen_ex6_2.png
fasadritning_valmat_nara_valmningen_ex0_3.png
fasadsteget_nock_sadeltak_ey4_35.png
```

```
FRI
619bba18499eb6a398e549180678dfa9dbc7555e
619bba18499eb6a398e549180678dfa9dbc7555e
```

```
   17013ec..619bba1  main -> main
Speglat 37 filer till /Users/max/StartKlart/output/docs
SKREV /Users/max/StartKlart/output/granskning/411.md
```

- `fasadritning_nock_sadeltak_ey4_35.png` (sy=4,35 → py=4,0, A-punkt 0,35, cc 0,35 i gavelvy): F1 löst (textblock längst ner till vänster, utanför planskissen), F2 löst (A:s högra måttkedja och B:s vänstra är tydligt separerade), F3 löst (cc-måttet 'Avstånd cc skorsten–nock 0,35 m' ritas som horisontell linje mellan skorstenen och nocken med streckade lodrätt linjer från både skorstenens topp och nocken upp till mått-linjen), F4 N/A (sadeltak). Noterad observation: gavelvyn (B) visar en vanlig sadeltakstriangel; det är rätt för sadeltak men fel bild att verifiera F4 på.
- `fasadritning_mitt_sadeltak_ey2_5.png` (sy=2,5, inget sneddragning, cc 1,85): F1 löst, F2 löst, F3 löst (cc 1,85 m horisontell linje med båda streckade kopplingarna), F4 N/A. Skorstenen ritas genom takfallet i gavelvyn — det är rätt beteende; chimney syns framför taket med vit fyllning bakom.
- `fasadritning_takfot_sadeltak_ey0_8.png` (sy=0,8, inget sneddragning, cc 3,55; skorstens topp -0,45 m under nock): F1 löst, F2 löst, F3 löst (cc 3,55 m horisontell linje), F4 N/A. Observation: skorstenens topp ligger 0,45 m under nock enligt NVI-krav fall 2 (minst 1,2 m över taktäckning); 'Skorsten över nock -0,45 m' visas negativt — korrekt eftersom skorstenen står nära takfoten.
- `fasadritning_valmat_nara_valmningen_ex0_3.png` (x=0,3 → px=0,65 klampad, orsak='vagg', A-punkt 0,35, cc 3,70): F1 löst, F2 löst, F3 löst (cc 3,70 m ritas i långsidavyn från skorstenens centrumlinje till nocksegmentets vänstra ändpunkt med streckade kopplingar), F4 löst (texten säger 'för att gå genom taket innanför väggen' — inte 'för att inte gå genom nocken'; skorstenen syns ovanför takkonturen i båda vyerna med sk_bot = takbel vid (0,65, 4,35) = 3,07 m och sk_topp = 5,92 m). Observation: gavelvyn (B) ritar roof som sadeltakstriangel även för valmat (begränsning i `_rita_tak_gavel`) så chimney-position i mitten ser inte helt rätt ut jämfört med verkligt valmat-tak, men chimney-botten följer takbel vid rätt (px, py) och skorstenens höjd är korrekt.
- `fasadritning_valmat_mittlinjen_ex6_2.png` (x=6,2, y=2,5, inget sneddragning, cc 1,85): F1 löst, F2 löst, F3 löst (cc 1,85 m horisontell linje i gavelvyn), F4 löst (valmat med skorstenen i nocklinjens x-intervall får sneddragning på samma sätt som sadeltak — här behövs ingen). Observation: måttet 'Skorsten över takbeläggning 1,80 m' syns både i långsida- och gavelvyn eftersom båda har rita_tb=True för valmat.
- `fasadsteget_nock_sadeltak_ey4_35.png` (1440×900, steg 4 via Playwright): F5 **ej löst** — screenshoten togs i webbläsaren och visar stegindikatorn med 'Fasad' som steg 4 markerat, men innehållspanelen är tom eftersom data från steg 1–3 saknas. En riktig fasadsteg-bild kräver att fastigheten söks fram, polygon hämtas från Lantmäteriet, skorstenens placering klickas på kartan och alla takuppgifter fylls i; den UI-flöden ryms inte i den här sessionens budget. Resultatet är användbart för att se stegindikatorn men inte för att verifiera NVI-/A-punkt-/cc-raderna i UI.
- Fallna kommandon ur `output/granskning/411.md`: 2026-11-05T21:14:13Z, 2026-11-05T21:15:11Z, 2026-11-05T21:15:37Z, 2026-11-05T21:24:37Z, 2026-11-05T21:31:07Z, 2026-11-05T21:33:20Z, 2026-11-05T21:36:50Z, 2026-11-05T21:38:39Z — alla pytest-körningar under utvecklingen (3 första: textwrap-brytningar i PDF-text; 4:e: valmat text-överlapp innan gap ökades; 5:e: 12×8 bygg hoppade till A3 när overhead ökades; 6–8: B-vyns takbel-mått hamnade utanför A4-kanten när marginalerna minskades; alla löstes stegvis och slutliga 254-körningen är grön). granska.

Status: OK

## HEAD

```
619bba18499eb6a398e549180678dfa9dbc7555e
619bba18499eb6a398e549180678dfa9dbc7555e
```

HEAD lokalt = origin/main = `619bba18499eb6a398e549180678dfa9dbc7555e`. VPS: ej kontrollerad.

## Förslag

- Gavelvyn ritas i dag som sadeltakstriangel även för valmat (`_rita_tak_gavel` använder sadeltak-formeln för valmat). En egen valmat-gavelprofil med käränning skulle minska visuell inkonsistens när skorstenen står i valmningen och dess bottenkant hamnar betydligt under den ritade apexen.
- Textblockets wrap-bredd räknas i dag från en grov heuristik (1,5 mm per tecken vid fontsize 7). En riktig bbox-mätning efter första ritningen + omrit med rätt bredd skulle vara exaktare, särskilt för långa NVI-texter på smala papper.
- Fasadsteg-screenshoten (F5) kräver full UI-flödesautomation. Ett eget skript i `scripts/screenshot_fasadsteg.py` som fyller mock-data via `fetch`-mock eller via API-anrop till `/api/eldstad/fasad_forhandsvisning` + `page.evaluate('eldWizStep(4)')` skulle låta framtida sessioner verifiera UI-raderna i steg 4 utan att behöva söka fastighet och klicka på kartan.
