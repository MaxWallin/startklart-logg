# Session 311 — Kartlaggning (bara lasning): vad ska planritningen for eldstad visa i de fem pilotkommunerna? Ingen kod, ingen deploy.

Max 2026-10-28: 'Borja med kartlaggningen' (fraga: behovs innervaggar/rummet i planritningen?). Bara offentliga sidor, ingen inloggning, inget BankID, inga formular skickas. Ingen produktkod, ingen deploy, inga mejl, inga kommandon mot servern. Kommunernas krav i startklart/data/byggr/*.json andras INTE.

Las om den har filen efter varje kontextsammanfattning. Rapportera under YT, YU, YV, exakt de och inga andra.

## Regler
Som 252_specmall_regler_baslinje.md ## Regler (las den). Hamta med Python requests (inte Chrome: efter dagens sviter nar Chrome inte natet). Hogst 1 anrop per sekund per kommun, User-Agent 'StartKlart-kartlaggning (info@startklart.ai)'. Kor inte hela sviten. Spara allt under output/kartlaggning_311/.

## YT — hamta kallor
For varje kommun: hamta sidan, foelj lankar pa samma doman vars text eller adress innehaller eldstad, kamin, skorsten, rokkanal, checklista, exempelritning eller ritningskrav (hogst djup 2, hogst 25 sidor per kommun), och ladda ner lankade PDF:er med samma ord.
- Taby 0160: https://www.taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/eldstad-kamin-och-skorsten
- Danderyd 0162: https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-eldstad-och-rokkanal/ (sidan kan vara JS-renderad; prova aven sidans 'Exempelritningar & kontrollplaner')
- Osteraker 0117: https://service.osteraker.se/oversikt/getflowform/5/413 och osteraker.se:s sida om eldstad (sok via sidans lankar)
- Vallentuna 0115 och Norrtalje 0188: borja pa kommunens startsida for bygga/bo (vallentuna.se, norrtalje.se) och folj lankar enligt ovan.
- SKR:s exempelritningar (som Taby hanvisar till): folj Tabys lank; hamta exempelritningen for eldstad/planritning om den finns.
Spara HTML-text (rensad) och PDF:er. Lista varje kalla med adress, datum och storlek.
Nyckelord: kallor.

## YU — utdrag och bilder
1. Per kommun: citera ORDAGRANT varje mening om planritning (och ritningskrav i allmanhet: skala, mattsattning, rum, vaggar, avstand, brannbart, eldstadsplatta/golvskydd, rokkanal genom bjalklag). Ange kalla per citat.
2. Exempelritningar (PDF): rendera forsta sidorna till PNG (pymupdf eller pdftoppm), oppna med Read och beskriv vad planritningen visar: innervaggar ja/nej, mattkedjor, avstand till vagg, rummets namn, skala.
3. Tabell: kommun | kraver rummet/innervaggar (ja / nej / framgar ej) | mattsatt (ja/nej/framgar ej) | avstand till brannbart pa ritningen (ja/nej/framgar ej) | kalla.
Skriv allt till output/kartlaggning_311/sammanstallning.md.
Nyckelord: sammanstallning.

## YV — avslut
Inget committas i startklart/. Commit output/kartlaggning_311/ (bara .md, .txt och PNG under 500 kB; PDF:er over 2 MB committas inte) med STATUS.md i SAMMA commit ('## ⏳ Session 311 (2026-10-28) — ...' overst, 'Senast uppdaterad: 2026-10-28 (session 311)'), under 20000 byte, test_docs_storlek passerar. Commit-rubrik 'feat(session311): ...'. Push main. spegla_docs.py. granska.py --session 311 --bas <HEAD fore> sist; rapporten aven till output/korningar/311/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
