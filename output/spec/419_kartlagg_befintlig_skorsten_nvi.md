# Session 419 — Kartlaggning: befintlig skorstens verkliga hojd kontrolleras mot NVI 3000 (gul varning om for lag). Ingen kodandring. Dagtid pa main. Ingen deploy.

Bakgrund: Max 2026-11-06 06:45 Godkanns: 'befintlig skorstens höjd kontrolleras mot NVI 3000 med gul varning om den är för låg'. I dag ritar fasadritningen/fasadsteget skorstenen enligt NVI-berakningen aven nar rokkanalen ar befintlig (startklart/rules/nvi3000.py, 407/408; sneddragning 410/411 skorsten_genomforing.py) — da visar ritningen ett krav, inte den verkliga hojden. Kartlaggning forst (lardom 2026-11-01..11-04), sedan bygg efter Max val.

Las om den har filen efter varje kontextsammanfattning. Rapportera under NF, NG, NH, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). INGEN kod, inga tester och inga data andras. Inga tester kors utom test_docs_storlek. Bara lasning (grep, Read) och lokal server for bilder. Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer. Resultatet skrivs till output/spec/419_kartlaggning_resultat.md (aldrig till befintliga specar).

## NF — baslinje och nulage
Krav output/ko/418/KLAR (deployen klar; arbeta inte samtidigt). git switch main, git pull --ff-only, HEAD = origin/main. Baslinje. Kartlagg med fil:rad: (1) hur rokkanal_typ=befintlig flodar genom steg 2-4, routes/eldstad.py, fasadritning.py, fasad_geometri.py, nvi3000.py, skorsten_genomforing.py, kontrollplan_eldstad.py och kundguiden; (2) vilken hojd som ritas och vilken text som visas for befintlig i dag (bild av fasadsteget + fasadritningen via /api/generate/eldstad, Lahall 12:9, byggnad 12,4 x 8,7 m, trakt 'LAHÄLL', befintlig, mitt och nara takfot -> output/e2e_419/, las bilderna sjalv); (3) sneddras en befintlig skorsten i dag (fel — den finns redan dar den finns)? (4) override-parametern skorsten_over_nock_m och Justera-faltet: kan de bara anvandas for befintlig? (5) vad data/byggr/*.json och e-tjansternas falt sager om befintlig skorsten (hojd, fasadritning) per kommun (0160, 0188, 0115, 0117, 0162). Skriv BASLINJE.

## NG — tester som laser beteendet
grep i tests/ efter 'befintlig' tillsammans med nvi/over_nock/takbel/genomforing/A-punkt/sneddras/'Skorsten över' samt synliga texter i fasadsteget och PDF-text for befintlig (lardom 2026-11-03: aven rubriktexter och PDF-ord). Lista fil:test och vad det laser. Nyckelord: befintlig.

## NH — forslag och avslut
I 419_kartlaggning_resultat.md: tre alternativ for inmatning av den verkliga hojden, vart och ett med falt, text (å/ä/ö), var det visas, vad som ritas, varningens text, vilka tester som maste andras (Tillatna-lista), och uppskattad tid — minst: A 'Skorstenens höjd över taket vid skorstenen (m)', B 'Skorstenens höjd över nock (m)' (som dagens override), C 'Mät inte — rita kravet och skriv att höjden ska kontrolleras på plats'. Ange ocksa om sneddragning ska stangas av for befintlig och om kontrollplanen/guiden ska fa en rad (forslag, inget byggt). Rekommendera ett alternativ med skal. Commit 'docs: kartlaggning befintlig skorsten mot NVI (session 419)' med STATUS.md i SAMMA commit ('## Session 419 (2026-11-06) — Kartläggning: befintlig skorsten mot NVI 3000' overst, 'Senast uppdaterad: 2026-11-06 (session 419)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 419 --bas <HEAD fran NF, alla 40 tecken> sist; rapporten aven till output/korningar/419/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
