# Session 429 — Regelinventering: all regeltext, alla hanvisningar och gransvarden som ligger utanfor regelregistret. Kartlaggning, ingen kodandring. Ingen deploy.

Beslut av Max 2026-11-06 kvall (ny arbetsstruktur, Claude-doc 'StartKlart — ny arbetsstruktur'): fyra spar (Drift, Produkt, Fakta, Affar) och regelgaranti — ingen handling som kunden far far innehalla en regel, hanvisning eller ett gransvarde som inte finns i data/regler/ med verifierad kalla. Steg 1 av inforandet = denna inventering. Bakgrund: kontrollplanen hanvisade till fel BBR/PBL fram till 2026-11-05 (regeln skrevs ur minnet). Kanda rester enligt output/spec/405_kartlaggning_resultat.md LC: PBL-hanvisningar i resolver.py/actions, 4,5 m-regeln (attefall/rivning), DoP-standardordning, kontrollplan_rivning.py.

Las om den har filen efter varje kontextsammanfattning. Rapportera under OT, OU, OV, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). INGEN kod, inga tester och inga data andras. Inga tester kors utom test_docs_storlek. Bara lasning (grep, Read). Resultatet skrivs till output/spec/429_regelinventering_resultat.md och som maskinlasbar lista output/spar/fakta/regelinventering.json (skapa mapparna). Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## OT — baslinje och sokning
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Las data/regler/*.json, startklart/regelregister.py och 405_kartlaggning_resultat.md (LC). Sok i startklart/, static/, scripts/ (utom tester) och startklart/data/byggr/*.json efter: 'PBL', 'plan- och bygg', 'BBR', 'BFS', 'EKS', 'Boverket', 'kap', '§' (§), 'NVI', 'EN 1', 'EN 13', 'EN 15', 'EN 16', 'SS-EN', 'lovfri', 'bygglov', 'anmalan'/'anmälan' i regelbetydelse, 'attefall', 'friggebod', '4,5', '4.5', '25 kvm', '30 kvm', '400 kg', meterangivelser i text som visas for kund eller kommun, och avstandskrav. Tag med generators (PDF-texter), kundguide- och mejltexter, resolver/rules, routes och static/index.html + js. Skriv BASLINJE.

## OU — klassning
For varje traff: fil:rad, citat (kort), vad den paverkar (vilken handling/text/beslut kunden far), typ (hanvisning / gransvarde / kravlogik / kommunkrav), finns i registret (ja/nej, vilket id), kalla vi har i dag (dokument i docs/regler, inbox/, kommunens sida i data/byggr) eller 'saknas', risk (hog = syns i handling till kommun eller styr lov/anmalan; medel = guide/text; lag = intern), forslag (flytta till befintlig regel / ny regel med kalla X / ta bort / fraga Max). Gruppera per amne (eldstad, rivning, attefall/komplement, kontrollplan, NVI/skorsten, kommunkrav, DoP/standarder). Nyckelord: regelregister.

## OV — sammanstallning och avslut
I 429_regelinventering_resultat.md: tabell per amne sorterad pa risk, summering (antal traffar per risk, antal utan kalla), och lista 'Kallor som behovs' (vilket dokument, fran vem — Boverket, kommun, bransch, tillverkare). JSON-filen: en post per traff med falten ovan. Inga andringar i kod. Commit 'docs: regelinventering (session 429)' med STATUS.md i SAMMA commit ('## Session 429 (2026-11-06) — Regelinventering' overst, 'Senast uppdaterad: 2026-11-06 (session 429)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 429 --bas <HEAD fran OT, alla 40 tecken> sist; rapporten aven till output/korningar/429/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
