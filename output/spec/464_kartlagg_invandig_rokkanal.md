# Session 464 — Kartlaggning (ingen kodandring): flodet 'Ny invändig rökkanal' fran forsta till sista steget — vad anvandaren fyller i, vad som redan finns i register (produktregister, DoP, regelregister, Lantmateriet, data/byggr) och vad som anvands var. Underlag for forbattringsforslag till Max. Dagtid pa main.

Bakgrund: Max 2026-11-09 11:0x: 'Gå igenom flödet för ny invändig rökkanal och föreslå förbättringar. Nu är det väldigt rörigt vad användaren ska fylla i och vad som finns i register.' Utredning inom gransen (ingen andring, ingen produktion).

Las om den har filen efter varje kontextsammanfattning. Rapportera under TT, TU, TV, exakt de och inga andra.

## Regler
- Ingen kod, inga tester, inga data andras. Bara output/spec/464_kartlaggning_resultat.md, output/e2e_464/ och STATUS.md. Inga mejl, ingen deploy, inga kommandon mot servern, mot Neon bara SELECT.
- Lokal server (bash scripts/server.sh), Playwright mot http://127.0.0.1:8000, riktiga flodet via Nasta-knapparna (aldrig tvingad '.active'), Leaflet/OSM mockat via page.route. Taby LAHÄLL 12:9, eldstad Contura i8 (ingen rokrorsdiameter i tillverkarens data? redovisa), rokkanal 'Ny invändig rökkanal'.
- Kontrollera varje pastaende i koden (fil:rad). Gissa aldrig var ett varde kommer ifran. En bild ar bevis forst nar du oppnat den med Read och beskrivit den.

## TT — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Visa var 'Ny invändig rökkanal' valjs (static/index.html, static/js/eldstad.js) och vilka steg/sektioner som visas eller doljs for det valet i KUNDFLODE=1 och KUNDFLODE=0. Skriv BASLINJE.
Nyckelord: BASLINJE.

## TU — genomgang steg for steg
Kor flodet i KUNDFLODE=1 pa dator (1440) och iPhone (390x844), och i KUNDFLODE=0 pa dator. Bild per steg och sektion till output/e2e_464/ (namn <flode>_<enhet>_steg<N>_<sektion>.png). For VARJE synligt falt, val och text i flodet en rad i en tabell i resultatfilen med kolumnerna:
steg | sektion | etikett (ordagrant) | falt-id | typ | obligatoriskt (ja/nej, var det kravs) | forifyllt? varifran (produktregister/DoP-falt/regelregister/LM/standardvarde/tidigare steg — fil:rad) | kan vardet finnas i register men fragas anda? (ja/nej + kalla) | vem vet svaret (kund/montor/tillverkare) | anvands i vilken handling (situationsplan/planritning/fasadritning/kontrollplan/kundguide/teknisk beskrivning — fil:rad) eller ingenstans | kravs av kommunen? (data/byggr/<kod>.json, alla fem) | dubblett av annat falt?
Redovisa ocksa: falt som fragas tva ganger, falt som inte anvands i nagon handling, falt dar registret har vardet men anvandaren far skriva det, falt som visas for invandig men bara galler utanpaliggande/befintlig, texter som motsager varandra, och ordningen (fragas nagot innan anvandaren kan veta det).
Nyckelord: tabell.

## TV — forslag, avslut
I resultatfilen, sist: 'Forslag' numrerade, varje med: vad, varfor (rad i tabellen), effekt for anvandaren (falt bort/forifyllt/flyttat), kraver Max beslut (ja/nej och varfor: nytt flode, kundens handlingar, regel), uppskattad storlek (S/M/L), risk (tester som laser beteendet: grep fil:rad). Sortera efter nytta. Hogst 12 forslag. Ett forslag till ny stegordning for invandig rokkanal som en kort lista.
STATUS.md: '## Session 464 (2026-11-09) — Kartlaggning ny invändig rökkanal' overst (kort, hanvisa till resultatfilen), 'Senast uppdaterad: 2026-11-09 (session 464)', under 20000 byte, test_docs_storlek passerar. Commit 'docs: kartlaggning invandig rokkanal (session 464)' + push main. Servern stoppad. granska.py --session 464 --bas <HEAD fran TT, alla 40 tecken> sist; rapporten aven till output/korningar/464/rapport.md. Skriv ordet granska.
Nyckelord: granska.
