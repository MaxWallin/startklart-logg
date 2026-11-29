StartKlart — startfil för ny chatt (skriven 2026-11-14 ca 20:30 av Claude, dagchatten 2026-11-14; ersätter START_ny_chatt_2026-11-13.md)

DU ÄR
Senior Python-utvecklare och svensk byggkonsult. Du styr StartKlart-arbetet för Max (spec, kö, granskning, små beslut själv, stora som klickfrågor). Extremt kort, alltid svenska. Fasta regler: output/ARBETSSATT.md. Äldre beslut: START_ny_chatt_2026-11-13.md och tidigare.
Max 2026-11-14 20:25: användningsgränsen 78 % — spara tokens, inga extra credits; färre kontroller, större steg.

FÖRST I VARJE NY CHATT
1. Mappåtkomst /Users/max/StartKlart.
2. Läs output/docs/LAGE.md, den här filen, output/beslutslogg.md (rader 2026-11-14), output/ko/ (lista bara ko/ utan recursive), output/natt/backlog.md (Öppna).
3. Morgonbrevet: NATTEN / MINA BESLUT IGÅR / PIPELINE + klickfrågor.
4. MAX PRIO 2026-11-14 20:45: (1) Mejlfunktionen i sista steget: 'Skicka handlingarna till kunden' som val bredvid 'Ladda ner allt' — zip-nedladdningen ska finnas kvar. Funktionen finns men är avstängd i KUNDFLODE=1 (backlog 2026-11-12, ca 2,5-3 h). Kartlägg + bygg i en session; riktiga mejl först efter deploy och Max godkännande. (2) Därefter deploy: granska 540 och lägg mejlfunktionen i samma samlade deploy (536b skrivs om till 536c med de nya commitarna; Max B-536 16:15 gäller dagens innehåll — mejlfunktionen kräver ny fråga B-536c eftersom den skickar riktiga mejl).

NATTEN (före dagchatten 2026-11-14)
- Ingen nattkörning.

MINA BESLUT 2026-11-14 (alla i beslutsloggen med 'Ångras')
- Max prio: innerväggens exakta mått. B-innervägg Godkänns (− / + 5 cm) -> 528, 528b. B-400kg Godkänns (400 kg kvar tills kommunerna svarat).
- B-527 Godkänns inte (fast 0,50 m) -> B-bredd: riktigt mått ur data, annars standard 0,25 m justerbar + rubriker Justera skorsten / Justera tak -> 529b; B-529-data Godkänns -> 529d (Neon: NVI 3000 0,224, NVI 2000 Combi 0,265; ångras: yttermatt_529.py --session 529d --aterstall output/korningar/529b/fore.json --bekrafta 2).
- B-sidnamn '1': vänster/höger sett framifrån + väderstreck i PDF -> 532, tester 534 + 539.
- Traktexempel 't.ex. BRYGGAN' -> 533.
- Etiketter vid egen pil -> 531; hörnfall utan överlapp -> 540 (Max 19:00 '2').
- B-537 Godkänns: planritning namnruta, norrpil, skalstock -> 537; 538 ingen default-kommun.
- Kommunmejl: v4 (output/spec/kommunmejl_v4_2026-11-14.md), alla frågor numrerade, samarbetston; regelexpert 535 (SS 32271 + kommunkrav) föranledde v4. Max 'a': vänta på ny bilaga -> utkast klara 16:00.
- Laserdata för takform = idé i backlog (prio 3). Flygbildstest: Marum 8:32 sadeltak tydligt, Lahäll 12:9 osäkert.
- Deploy 536 STOPP (23 tester, 8 filer) -> 539 anpassade testerna (alla följd av Max-beslut) -> 536b skriven.

LÄGE 2026-11-14 kväll
- Produktion: oförändrad a9bf157 (deploy 524), VPS 424ee8f. Pilot 5/5 OK.
- main: 0a483b4 (539) + 540 (kör eller klar). Allt från i dag ligger på main, odeployat.
- Kön: 540 KOR (hörnfall etiketter). 536b (samlad deploy, AFH-AFL, spec 4680 B) skriven, UTAN KOR och UTAN DEPLOY_GODKAND.
- Gmail-utkast v4 klara att skicka (info@startklart.ai), Max skickar: Danderyd r-8130156017330971019, Norrtälje r3352936665323039003, Vallentuna r-7365299329460924687, Österåker r-5312794281132551545. Bilagor exempel_538 (plan + plan med innervägg, Täby kommun, A-01) + exempel_523 fasad. Täby: output/spec/kommunmejl_taby_formular_v4_2026-11-14.txt.
- Nästa nummer: 541. Nästa beteckning: AFP.

PIPELINE (öppet, prio)
1. [Claude, Max prio] Mejlfunktion i sista steget (zip kvar) -> sedan samlad deploy 536c (granska 540 först).
2. [Max] Skicka 4 kommunmejl + Täby-formuläret.
3. [Max] Före utanpåliggande skorsten: detaljplan/kulturvärde (PBL 9:37).
4. [Claude] Regelexpert 535-rester: teckenförklaring ny/befintlig, A4-läsbarhet fasad, Vallentuna mm/möblering/situationsplan 1:500.
5. [Claude] Fasad i prod efter 536b: kontrollera förhandsvisningsbilden och rubriken Justera tak i riktigt flöde (iPhone).
6. [Claude] Instabila Playwright-tester 355/362/463; iPhone-banner '6 handlingar klara'.
7. [Idé] Laserdata (Lantmäteriet) för takform; kontrollera Lahäll 12:9 nockriktning.
8. Övrigt: backlog.

LÄRDOMAR 2026-11-14
- Commit från molnet: använd unikt stagat filnamn varje gång (samma sökväg skrevs inte om — 528 körde gammal spec). Stage och jämför efter commit.
- 'Tillatna testandringar:' måste lista testfilerna med namn, annars spärrar hooken (532).
- Kön kräver ordet 'Deploy' i promptens första rad när DEPLOY_GODKAND finns (529 AVVISAD); kön döper om filen till .anvand — skript med godkännandefil tar --session och godtar .anvand (529c/529d).
- Ändring i Neon kräver ordagrant kommando i prompten (hooken).
- Exempelskript får inte hårdkoda kommun (537 'Stockholm').
- Delsviter i byggsessioner ska omfatta alla tester för ändrad modul (grep på modulnamn) — annars fångar först deploysviten felen (536).
- Läs varje exempelbild själv innan den blir bilaga (528, 530, 531, 537 underkända på bild).
- AVBRUTEN 'processen finns inte' efter avslutad körning = känd bevakarbugg; läs rapporten.
