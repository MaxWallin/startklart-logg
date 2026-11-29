# Session 467 — Utredning (ingen kodandring): (B) kan Lantmateriets data forifylla antal vaningar, fastighetstyp (andamal) och vagghojd/nockhojd/takform i eldstadsflodet? (C) fragan om tilluftsintag pa grannhus (Tabys e-tjanst TAB-BYGG-PBL_487) — vad sager regelverket, med kalla, och hur fragan borde stallas lika for ny invändig rökkanal och befintlig skorsten. Dagtid pa main.

Beslut av Max 2026-11-09 12:0x: B-464-B Godkanns (bara utredning), B-464-C Godkanns ('samma kommentar som A': ska stamma overens med befintlig rökkanal). Underlag: output/spec/464_kartlaggning_resultat.md (forslag 2, 5, 6, 9; pastaendena om LM-data ar INTE verifierade).

Las om den har filen efter varje kontextsammanfattning. Rapportera under UH, UI, UJ, exakt de och inga andra.

## Regler
- Ingen kod, inga tester, inga data eller regler andras. Bara output/spec/467_utredning_resultat.md, output/granskning_regel/467.md och STATUS.md. Inga mejl, ingen deploy, inga kommandon mot servern, mot Neon bara SELECT. Mot Lantmateriet bara lasande anrop via projektets befintliga klient och nycklar (visa aldrig nycklar), hogst 20 anrop.
- Claude skriver aldrig en regel ur minnet: (C) gors av underagenten regelexpert (.claude/agents/regelexpert.md) mot kallor i docs/regler/kallor och data/regler; saknas kalla: skriv 'kalla saknas' och vilken (t.ex. BBR 5:4/6:7, NVI, Boverkets handbok) Max maste ta fram. OpenStreetMap far inte anvandas.
- Varje pastaende med fil:rad eller kalla (dokument, sida/rad).

## UH — (B) Lantmateriet
git switch main, git pull --ff-only, HEAD = origin/main. Visa vilka LM-tjanster projektet anvander (startklart/ — fil:rad) och vilka falt de faktiskt returnerar for Taby LAHÄLL 12:9 och en byggnad i var av de fyra andra pilotkommunerna (kodlistan i output/spar/drift/LAGE.md): antal vaningar? andamal (och dess vardelista)? hojd/takform? Ra svar (utan nycklar) sparas under output/utredning_467/. For varje: finns falt (ja/nej), tackning (5/5), kvalitet, foreslagen mappning till vart falt (eld-antal-van, eld-byggnadstyp, vagghojd/nock/takform) och fallback. Om nagot kraver annan LM-produkt (t.ex. hojddata/laserdata): namn, villkor och om den kostar (kostnad = Max).
Nyckelord: BASLINJE.

## UI — (C) tilluft grannhus
Regelexperten: vad galler for avstand mellan skorstensmynning och tilluftsintag/fonster pa grannhus (BBR, NVI 3000, Boverkets allmanna rad, kommunernas egna krav i data/byggr/*.json for alla fem), med citat och kalla. Vad fragar Tabys e-tjanst exakt (data/byggr/0160.json TAB-BYGG-PBL_487: etikett, typ, obligatoriskt)? Har de andra fyra kommunerna motsvarande falt? Forslag pa EN fragetext + svarsalternativ som fungerar lika for ny invändig rökkanal, utanpaliggande och befintlig skorsten (befintlig: kan kunden svara?), var i flodet den ska sta, och vad som skrivs i e-tjansten. Regelexperten sparar output/granskning_regel/467.md.
Nyckelord: tilluft.

## UJ — resultat, avslut
output/spec/467_utredning_resultat.md: (B) tabell + rekommendation (bygg/bygg inte/kraver Max: kostnad), (C) regelunderlag med kallor + forslag till fragetext + 'kraver Max: ny fraga i kundens handlingar och ev. ny regel'. Hogst 3 sidor.
STATUS.md: '## Session 467 (2026-11-09) — Utredning LM-forifyllning och tilluft grannhus' overst (kort), 'Senast uppdaterad: 2026-11-09 (session 467)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: utredning LM och tilluft (session 467)' + push main. granska.py --session 467 --bas <HEAD fran UH, alla 40 tecken> sist; rapporten aven till output/korningar/467/rapport.md. Skriv ordet granska.
Nyckelord: granska.
