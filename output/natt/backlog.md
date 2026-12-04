# Nattbacklog — StartKlart

Sådant som kan vänta till nattkörningen. Fylls på under dagen av Claude i chatten. Nattchatten tar de översta punkterna som ryms före 05:00, och stryker dem när de är granskade och ihopslagna.
Format: - [prio 1–3] rubrik — vad som ska göras — skäl — tillagd <datum>

Regler för nattarbete: gren natt/<datum> (aldrig main), ingen deploy, inga mejl, inga ändrade flöden eller texter som Max ska se, kommunernas krav ändras inte, inga ändrade testförväntningar.

Stadad 2026-11-25 (Max Godkanns i StartKlart OS, beslut b-2026-11-25-backlog): ca 370 rader -> 37. Allt aldre ligger i output/arkiv/backlog_klara.md (avsnitt Arkiverat 2026-11-25); klassning med bevis i output/backlog_634/klassning.json. Samma lista visas i StartKlart OS (fliken Backlog).

## Aktiv
- [1 HOGST UPP 2026-12-03 (Max 1B), Claude, Ritmotor] Ritmotor del b: sektionsritning for eldstad - regelrunda BBR/NVI forst, sedan 3-4 sessioner; laser upp 0114 Upplands Vasby, 0136 Haninge, 0138 Tyreso och Nacka-intyget (Max 5 Godkanns: Nacka vantar pa del b) — 2026-12-03
- [KLAR 2026-12-03] 760 exempelpaket (eldstad mitt emellan nock och yttervagg) + 7 nya Gmail-utkast, gamla raderade; utkast demo till Eldabutiken Stockholm — 2026-12-03
- [KLAR 2026-12-03] 754c PRODUKTION 78e2d5f; 761 88ba5cb; 763 Fas C 0127/0138 33a4619 (pilot false); 764 taktackning + regelpost 0114 05fd818. Pagar: 765b ratta test 746 (forsvagat av 763) — 2026-12-03
- [1 HOGST UPP, Claude, Ritmotor] Ritmotor del b sektionsritning: regelrunda KLAR (output/spec/regelrunda_sektion_eldstad_2026-12-03.md); Max B: behall NVI 3000-regeln; nasta = spec + regelexpert + ko. Kvar Fas C: 0136, 0125, 0126 (Huddinge auto-beslut Ja), 0182, 0120 (Varmdo en eldstad/arende utelamnas) — 2026-12-03
- [2, Claude, Kundguide] 0380 Uppsala: ordet DoP i guiden (EU-forsakran) flaggat av 754c (bj); Migration 006 okord sedan 730 — 2026-12-03
- [2, Claude, Kommunprofiler] Fas C resten: 0136, 0125, 0126, 0182, 0120. Max 2026-12-03: Huddinge auto-beslut visas i guiden (Ja); Varmdo 'en eldstad per arende' utelamnas (B) — 2026-12-03
- [1 HOGST UPP 2026-12-02 (Max 1A, ordning Godkanns), Claude, Kommunprofiler] (742 KLAR b1861ff 0184+0380; 743 KLAR 3d31e8a 0183/0139/0187; 744 KLAR ce7caf8 0191; 745 KLAR 35d528c 0114 = ALLA 7 PROFILER KLARA; 746 KLAR 6b87438 pilotkontroll 11/18 PASS + 7 kand lucka (Fas B ej pilot -> generering oprovad); Max 4A: de 7 valbara -> 747/748 KLAR a521acf (17/18 PASS riktig generering) efter regelgranskning (fasadritning 0380/0139, citat, vikt-text) efter 747; 0184/0183/0139 KARTLAGDA till sista sidan 18:10 -> 749/749b KLAR fac9d6c; sedan rattning + deploy med Max Godkanns; sedan 0183/0139/0187 -> 0191 -> 0114, pilotkontroll MATRIS, deploy med Max) (737 natt KLAR: diff + profilutkast i output/kartlaggning_737/, forslag ordning 0184 -> 0380 -> 0183/0139/0187 -> 0191 -> 0114; kvar genomforande dag) Fas B: profiler + kundguide for 0380, 0191, 0184, 0183, 0139, 0187, 0114 ur kartlaggningarna 2026-12-01 (som 716/717: diff forst, sedan profiler, pilotkontroll MATRIS, deploy med Max). Kontrollera skalor (Uppsala sit 1:400, Sigtuna 1:500/1:1000), sektionsritning (Vasby), kontrollplan-falt saknas (Sigtuna), sista knappar (Slutfor / Ga till signering / Ansok) — 2026-12-01
- [1 HOGST UPP 2026-12-01 (Max 1A), Claude] (726b KLAR, PRODUKTION 422daa2; 727 efterkontroll KLAR OK; 728 ihopslagning KLAR main 91ecfd6; 729b KLAR 1c779ba men faltnamn forkortade -> Max 13:00 A: 729c KLAR c56428e (alla 10 en sida, exakta faltnamn); KLAR deploy 730, PRODUKTION c56428e) -> 731 KLAR -> 732 KLAR (server 4729/1: bara test 463 bild inom 5 s) -> 734 KLAR 2df5d6c (test 463 mockar renderingen) -> 736 KLAR: svit gron pa servern 4735/0 (15 min) = ETAPP 1 KLAR; nasta etapp 2 (Max /login, systemd, GitHub-skrivratt - Max beslutar) -> sedan server: 444/507/timeout gront, etapp 2 — 2026-12-01
- [1, Max + Claude, Kö och arbetssätt] (2026-12-02 Max Godkanns forslag etapp 2: output/spec/plan_ko_server_etapp2.md; steg 1 ssh-prompt efter Fas B) (Max 2026-11-29; 2026-11-30 1a hogst upp; bestalld, startklart-ko 37.27.46.167; 711c etapp 1a KLAR: server installerad, Python 3.12, test 63/63; 714: svit pa servern 4585/3 pa ca 14 min; 715 testsokvagar KLAR 6648d08; kvar 444/507/timeout, sedan etapp 2 kon pa servern) Kon och testerna pa egen server: Hetzner CCX13 (A, Godkanns), hemligheter far kopieras (Godkanns). Plan output/spec/plan_ko_server.md. 2026-11-30: Max bestaller servern, Claude etapp 1 — 2026-11-29
- [1, Claude, natt, Backup] (Max 2026-11-29 Godkanns) Nattlig text-backup av output/ till privat repo startklart-logg: nattchatten lagger jobb enligt output/spec/mall_backup_natt.md varje natt (forsta backup 34eafdb 2026-11-29) — 2026-11-29
- [1, Du, Backup] Full kopia av Macen (binart 2,5 GB + .env + lokal_hemligt/) till extern disk/iCloud; hemligheterna i losenordshanterare; paminnelse fore token gar ut — 2026-11-29
- [1, Max + Claude, Kommunprofiler] (Max 2026-11-29) Inloggad kartlaggning: forst de 11 helt klara, sedan norra Sthlm + Uppsala (0191, 0139, 0184, 0183, 0114, 0187, 0380), sedan efter smahus/storlek, 0180 exkluderad — plan output/spec/plan_kartlaggning_inloggad.md; 694 forberedelse KOR; kvall med Max BankID — 2026-11-29
- [1, Claude, Server och drift] (Max 2026-11-29 prio 1 i dag, 1c) A-matt hogst 6,0 m valideras pa servern — KLAR, PRODUKTION b7752e0 (699); deploy separat med Max Godkanns — 2026-11-29
- [1 AVVAKTAR (Max 2026-11-30: varningstext Godkanns inte, avvakta), Claude, deploy du, Formular] (Max 2026-11-29 Godkanns: de 120 niva 1-kandidaterna ur 685 far niva 1, ovriga 170 niva 0 med varning) Alla 290 i formularet — Max valjer varningstext; deploy med Godkanns — 2026-11-29
- [1, Claude, deploy du, Kopieringsskydd] HOGST PRIO (Max 2026-11-26, bekraftat 11-27: samla deploy) Skydd del C2 (C1 klar 639d): regellogiken från webbläsaren till servern + minifierad kod — Det sista stora skyddssteget; ritmotorn och reglerna blir då osynliga för testare. — 2026-11-25 649 kartlaggning i kvall.
  - 2026-11-27: Max Godkanns testandringar C2a + 647/648. 658 STOPP (21 fler tester) -> Max Godkanns 08:35 -> 647/648 KLAR 664 main d65af5a. C2a KLAR 663 main d74fe11 (svit 4501/0). C2a + 647/648 i PRODUKTION d65af5a (deploy 665b). C2a + C2c i PRODUKTION 73badda (deploy 669). C2a + C2b + C2c i PRODUKTION bec139b (deploy 672). Kvar (Max 2026-11-28: 1a hogst upp, C2f Godkanns, C2d/C2e utgar): C2f I PRODUKTION 08e81a3 (deploy 679). Kvar: minifiering (Max Godkanns 2026-11-28) minifiering I PRODUKTION 353c876 (deploy 682), larm. A-matt-servervalidering prio 2 (eget facit).
- [1, Claude, natt, Skördare 290] (Max 2026-11-28 Godkanns: 0117 'fasadritning' raknas aven som sektionsritning i kalibrera.py skord_ord) Skördaren: rätt sida för Luleå och Sollentuna, bilagerubriker per kommun — Mål: 11 av 11 i kalibreringen innan vi kör alla 290. — 2026-11-25
  - 640 natt 2026-11-26 (natt/2026-11-26, ej ihopslagen): 9/10 eldstadsspecifik, bilagetraff 69,4 %. Kvar: 0186 sektionsritning under h2 Fasadandring utanfor sektionen; 2380 ingen eldstadssida (guide-sidans h3 Eldstad och kamin har 1 handlingsord) - troskelval; sok_ostersund.py kan generaliseras till sok_<kommun>.py. — 2026-11-26
  - 653 natt 2026-11-27 (ihopslagen 656, main 3b1769e): sok_kommun.py klar; komplettering ur sidan; bilagetraff fortfarande 69,4 % - saknade bilagor finns inte pa sidorna. Kvar (forslag): PDF-filnamn som bilageindikation (0123 Kontrollplan_installation_eldstad.pdf), 2380 kandidat via sok_kommun.py, malet 70 % kan behova omprovas. — 2026-11-27
  - 673 natt 2026-11-28 (ihopslagen 675, main 4f4bf8c): PDF-filnamn som indikation + 2380 BAST/CITAT. Fortfarande 69,4 %. Kvar (forslag 673): PDF-lankar pa mellansidor (0123/0160), 0117 fasad- och sektionsritning (regelbeslut), 2380 folj 'Las mer har' en niva djupare, omprova malet 70 %. — 2026-11-28
- [1, Claude natt + dig, Skördare 290] (KLAR 685 natt/2026-11-29: 290 skordade, 153 eldstadsspecifika, 120 niva 1-kandidater, 273 avvikelser i output/kartlaggning_685/rapport.md - Max granskar avvikelser) (Max 2026-11-28 Godkanns START: kor skordaren for alla 290 i natt, gren natt/<datum>, rapport med avvikelser till Max; mal 70 % ersatt av 'inget samre + avvikelser') Nivå 1 för alla 290: skördaren läser kommunernas checklistor, du granskar bara avvikelser — Plan 290 steg 3. Det som snabbast ökar antalet kommuner. — 2026-11-25
- [1, Claude, deploy du, Formulär] Alla 290 kommuner valbara i formuläret med nivåvarning — Plan 290 steg 4. Du väljer ordalydelsen i varningen. — 2026-11-25
- [1, Claude, deploy du, Formulär] (BYA-text + Vald byggnad KLAR i produktion 665b) Ändringar från Kommentera sajten in i sajten — Godkända texter samlas och går ut med nästa deploy. — 2026-11-25
- [1, Claude, deploy du, Kopieringsskydd] (KLAR 683, PRODUKTION a743ab7 (684); mottagare LARM_MEJL_TILL i mejl.env; otestat mot riktig leverans) Larm till dig vid onormal användning (många kommuner eller hög takt från en pilotkod) — Bygger på den nya spårloggen. — 2026-11-25
- [2, Claude via chatten, Kopieringsskydd] Dolt id även i kundguiden — Filen får bara ändras från chatten enligt projektreglerna. — 2026-11-25
- [2, Claude, Översikt] Användning per testare och vecka i StartKlart OS — Kommer när spårloggen har data efter deployen. — 2026-11-25
- [PARKERAD Max 2026-11-30] Produktblad från Schiedel, Nordpeis och Jøtul + migration 006 — behovs inte med DoP-regeln; tas upp om en kommun kraver produktblad — 2026-11-25
- [2, Claude, Kommunprofiler] Pilotkontrollen saknar Östersund och Luleå — Testverktyget visar 5 av 10. — 2026-11-25
  - 657 KLAR main (11 kommuner i listan; 6 saknar detaljkrav i MATRIS -> 5/11 PASS)
- [2, Claude, deploy du, Server och drift] Reservlänken överlever inte omstart (beständig lagring på servern) — Ändring i serverns docker-compose kräver ditt godkännande. — 2026-11-25
- [2, Claude, Server och drift] Ett återkommande fel i serverloggen efter varje deploy — Läses i nästa deploy; troligen ofarligt men okänt. — 2026-11-25
- [2, Claude, Regler] Kontroll av detaljplanens skyddsbestämmelser innan utanpåliggande skorsten öppnas — Risk för fel besked om anmälan räcker. — 2026-11-25
- [3, Claude, Ritmotor] Planskissen: två markeringar när eldstad och skorsten ligger långt isär — Du ser resultatet före deploy. — 2026-11-25
- [3, Claude, Ritmotor] Skorsten på motsatt takfall under nock ska ritas dold — Du ser resultatet före deploy. — 2026-11-25
- [3, Claude, Ritmotor] Planritningens teckenförklaring klipps i Luleås format — 2026-11-25
- [3, Claude, natt, Ritmotor] Fastighetsnamn från Lantmäteriet även i rivning och fullmakt — 2026-11-25
- [3, Claude, natt, Kö och arbetssätt] Instabila webbläsartester (fyra filer) körs för sig — 2026-11-25
- [3, Claude, Regler] BBR och BFS 2024:7 in i källbiblioteket — 2026-11-25

- [3, Claude, natt, Skördare 290] 108 kommuner utan eldstadssida efter pass2 (.gjort-markor i output/kartlaggning_706/andra/): plattformsspecifik gang (byggr/open_eplatform) — 2026-11-30
- [3, Claude, Kommunprofiler] Pilot 0163 0/4 bilagetraff (inga bilaga_rader pa sidan) — 2026-11-30
- [3, Claude, natt, Backup] backup_icloud.sh: kontrollera att iCloud-roten finns fore spegling (forslag 705; nattspecen kontrollerar redan med ls -ld, 724 OK) — 2026-11-30
- [3, Claude, natt, Skördare 290] 17 kommuner med webbplats som inte nas (robots/fel) + 6 utan webbplats i kommun_register.csv (0114, 0821, 1256, 1292, 1438, 1863) — config rors bara med beslut — 2026-11-29

- [1, Claude, Kommunprofiler] (2026-11-30) Fas A3: profiler + kundguide for alla 10 e-tjanstkommuner [716 diff KLAR; 717+717b pa main c9de884; PRODUKTION 584a414 (deploy 718); efterkontroll 719 vantar Max; kvar: 2380 en sida + _KODER alla 10, Skicka in-text] mot kartlaggningarna 2026-11-30 (sex eldstadsfalt, fritext, Paverkas fasad, bilagerubriker, en ritning per PDF i 0162, byggstartsdatum) — 2026-11-30
- [1, Max + Claude, Kommunprofiler] (Fas B KARTLAGD 2026-12-01: 0380, 0191, 0184, 0183, 0139, 0187, 0114) Inloggad kartlaggning kvar fas A: 2321 Are (e-post, blankett) — 2026-11-30

- [2, Claude, natt, Ko och arbetssatt] Svit pa ko-servern helt gron: test_os_kvalitet_444 + test_nvi_kandidat_507 (AssertionError pa Linux) + en Playwright-timeout 5000 ms (714) - sedan etapp 2 (kon pa servern) — 2026-11-30

- [1, Claude, Produktregister] (Max 2026-11-30 BESLUT) Produktblad = DoP i produktbladsfaltet om inget separat DoP-falt; Lidingo monteringsanvisning i Produktinformation -> 720 KLAR 422daa2; 720b verifiering KOR; deploy 721 fragas i morgonchatten — 2026-11-30


- [1, Claude, morgon] (KLAR 726b 2026-12-01, PRODUKTION 422daa2) Deploy av 720 (422daa2) som nummer 726: 720c-felen omkorda grona i 721 (natt 2026-12-01); prompt fran 718 men env-raden med \$ som 701, (a)-(bg)+(bj) obligatoriska; Max Godkanns. Darefter ff natt/2026-12-01 -> e07793a — 2026-12-01
- [2, Claude, natt, Ko och arbetssatt] Utoka kanda instabila i deployspecar/svit: test_rokror_stos150_282, test_rattning_425, test_rivning_ui_439 (live_server 30 s), test_admin vid Neon 'No route to host' (720c; grona seriellt i 721) — 2026-12-01
- [3, Claude, Kundguide] 0162 noten: skriv ut prestandadeklaration i stallet for DoP; svit.sh STOPP-grans skipped>10 for lag efter 729c (21 legitima) — 2026-12-01
- [3, Claude, Kopieringsskydd] Servern tar emot rokkanal=utanpaliggande via API fast formularet sparrar det (733) - avvisa pa servern — 2026-12-01
- [3, Claude, Kommunprofiler] (KLAR 746) Pilotkontrollens MATRIS saknar fas B-kommunerna 0191/0139/0184/0183/0114/0187/0380 (laggs nar de kartlagts) — 2026-12-01
- [2, Claude, Server och drift] Mat fasadforhandsvisningens svarstid i produktion (riktig rendering 1,3 s Mac, >5 s ko-servern; test 463 mockar nu) — 2026-12-01
- [2, Claude, Ko och arbetssatt] (KLAR 741/741b, main 9487b52) (738 rotorsak: /api/produkter/eldstad/varumarken omockad -> Neon under xdist; forslag mocka i _mock, testandring = dag) test_ordning_steg3_284 instabilt under parallellism (ELD_VARUMARKEN 30 s) — 2026-12-01
- [2, Claude, Ko och arbetssatt] (KLAR 741/741b, main 9487b52) (738 rotorsak: wait_for_timeout(400) rad 77; forslag wait_for_function pa eld-pilot-info, testandring = dag) test_ag2_pilotrutan foll i 729c-sviten (Playwright, pilotrutan steg 1) - granska stabilitet — 2026-12-01
- [3, Claude, natt, Skördare 290] 0163 bilaga_rader (forslag 725); shutil.move i omprova_pass2 kraschar om namnet redan finns i .avvisad/ (forslag 757) — 2026-12-01
- [3, Claude, Kommunprofiler] Nya plattformsvarden sokigo_medborgarservice (0183/0139/0187) och open_eplatform (0191) i innehall.py::steg_lista - overvag plattform-dispatch (forslag 737) — 2026-12-02
- [3, Claude, Ritmotor] 0114 Upplands Vasby: sektionsritning + gavelfasad med skorstenens hojd (N) och 0114 saknas i kommun_register.csv (737) — 2026-12-02

- [1, Claude, Ko och arbetssatt] KONUMMERKOLLISION 2026-12-03: dagchattens Fas C-jobb (spec 757_fasC_profiler_0127_0138.md) skrevs over ko/757 medan nattens 757 korde; KLAR i ko/757 = nattens. Lagg Fas C-jobbet under nytt nummer (760+). Regel: kontrollera att ko/<NNN>/ inte finns innan prompt skrivs — 2026-12-03
- [3, Claude, natt, Backup] backup_icloud.sh: veckozip saknas 11-30 och 12-01 (759) - kontrollera veckologiken mot 'spegel varje natt + veckozip, 4 veckor' — 2026-12-03
- [3, Claude, natt, Ko och arbetssatt] server.sh: rensa gammal logs/server.pid* vid start (forslag 757) — 2026-12-03

## Kraver Max
- [KLAR Max 2026-12-01: igang, enstaka anmalningar] Pilotstart: två firmor (Täby, Norrtälje) börjar använda tjänsten — Användningen i loggen visar bara våra egna tester. Utan riktiga användare vet vi inte vad som saknas. — 2026-11-25
- [1, Du: ett klick, Kö och arbetssätt] Gör repot startklart-logg privat (i kväll), sedan nattlig backup — Macen har ingen backup i dag. — 2026-11-25
- [KLAR Max 2026-11-29, se Aktiv] Vilka kommuner ska upp till nivå 2 (inloggad kartläggning) först? — Förslag: de största per plattform, så en kartläggning täcker många kommuner. — 2026-11-25
- [2, Du: pengar, Server och drift] Testserver + GitHub som nav (automatiska tester, deploy-knapp), högst 500 kr/mån — Plan steg 4. Gör oss oberoende av Macen. — 2026-11-25
- [2, Du, Kö och arbetssätt] Backup av stora filer till R2 — Avvaktar enligt ditt beslut i morse. — 2026-11-25
- [2, Du, Produktregister] Lidingö: måttskisser som produktblad + databasändring — Du sa vänta 2026-11-24. — 2026-11-25
- [3, Du: BankID, Kommunprofiler] Åre: kontrollera e-tjänstens steg inloggat — 2026-11-25
- [3, Du, Formulär] Kartbakgrund från Lantmäteriet i stället för OpenStreetMap — Du sa avvakta 2026-11-11. — 2026-11-25

## Klart 2026-12-03
- [KLAR 757, natt/2026-12-03 16993a4, ej ihopslagen - efter 754] logs/server.pid* i .gitignore + omprova_pass2 sedda-mangd
- [KLAR 756, granskad natt] Fas C diff (output/kartlaggning_756/diff.md)
- [KLAR 758/759] Nattlig backup: startklart-logg 05ca18f, iCloud-spegel 9,1 GB + veckozip

## Klart 2026-12-02
- [KLAR 737] Fas B diff + profilutkast (output/kartlaggning_737/), inga andringar
- [KLAR 738] Rotorsak 284 + ag2_pilotrutan (isolerat grona 3x)
- [KLAR 739/740] Nattlig backup: startklart-logg 1f7cf85, iCloud-spegel 8,8 GB + veckozip

## Klart 2026-12-01
- [KLAR] Inloggad kartlaggning fas B (7 kommuner) till sista sidan, inget skickat
- [KLAR 736] Ko-servern etapp 1: hela sviten gron pa startklart-ko (4735/0, 15 min)
- [STANGD Max 2026-12-01] Lidingo bygglov: utanpaliggande ar sparrad for alla; invandig = anmalan
- [KLAR 735, main 74a04cd] Pilotkontrollen 11/11 (laser etjanst_svar ur kommunprofilen)
- [KLAR 733] Pilotkontroll 7/11 (4 FAIL = verktyget laser fel kalla, kundguiden komplett) -> 735 KOR; Lidingo-kontroll klar
- [KLAR 730, PRODUKTION c56428e] Deploy kundguiden en sida for alla 10 med exakta faltnamn; efterkontroll OK
- [KLAR 729b+729c, main c56428e] Kundguiden en sida for alla 10 med e-tjanstens exakta faltnamn (ej i produktion)
- [KLAR 727] Efterkontroll (a)-(bf) efter 726b OK
- [KLAR 728, main 91ecfd6] Ihopslagning natt/2026-12-01 (skordarens pass2-precision)
- [KLAR 726b, PRODUKTION 422daa2] Deploy av 720 (produktbladsregeln + kundguiden en sida); AVVIKELSE 0186/2380 2 sidor -> 729
- [KLAR 721] 720c-felen omkorda fil for fil, alla grona (instabila)
- [KLAR 722+725, natt/2026-12-01 e07793a, ej ihopslagen] Skordare pass2 precision: 0562/2023 bort, eldstadsspecifik 157, niva 1-kandidat 122, kalibrering 27/40
- [KLAR 723/724] Nattlig backup: startklart-logg e4b8174, iCloud-spegel 8,6 GB

## Klart 2026-11-30
- [KLAR] Inloggad kartlaggning till granska-sidan: 0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580 (output/spec/kartlaggning_<kod>_2026-11-30.md)
- [KLAR 706+709, ihopslagen 710 main 8648e8f] Skordaren andra pass: eldstadsspecifik 153 -> 159, niva 1-kandidat 120 -> 122 (2 troligen falska)
- [KLAR 707/708] Nattlig backup: startklart-logg 90ec229, iCloud-spegel 8,3 GB
- [KLAR 705 main 01fe634] Daglig kopia till iCloud Drive (skript + forsta korning)

## Klart 2026-11-29
- [KLAR 702-704] Forsta backup av output/ (text) till startklart-logg 34eafdb; skripten f7ea16f
- [KLAR 699+701, PRODUKTION b7752e0] A-matt hogst 6,0 m valideras pa servern (687+689), efterkontroll env + (a)-(bg) OK
- [KLAR 695/696] Pilotkontrollen MATRIS 11 (7/11 PASS), 7 testfastigheter
- [KLAR 697] Textbackup till claude.ai-projektet backup_2026-11-29/
- [KLAR 688] Kontrollerat larmtest: testlarm TEST-688 levererat till info-inkorgen (Gmail, INBOX) — 2026-11-29
- [KLAR 687 main f75f165, rattning 689 kor] A-matt hogst 6,0 m pa servern — 2026-11-29
- [KLAR 686 main aab4184] Ihopslagning natt/2026-11-29 (685) ff pa main, grenen raderad — 2026-11-29
- [KLAR 685, ihopslagen 686 main aab4184] Regel 0117 i kalibrera.py (fasad = aven sektionsritning) + niva 1-skord for alla 290 — 2026-11-29

## Klart 2026-11-28
- [KLAR 683, PRODUKTION a743ab7 (684)] Larm vid onormal anvandning per pilotkod (mejl, halva sparren)
- [STOPP 680] Minifiering: 78 kallkodstester foll med minifierade filer i repot -> 681 klassar och lagger Dockerfile-bygget om inga beteendetester foll
- [KLAR 681, PRODUKTION 353c876 (682)] Minifiering av static/js i Docker-bygget (esbuild) — 2026-11-28
- [KLAR 678, PRODUKTION 08e81a3 (679)] Skydd C2f: kommunkrav-routen svarar {} (svit 4556/0) — 2026-11-28
- [KLAR 676] Kartlaggning C2d/C2e + C2f: C2d/C2e lagt varde, C2f lagt-medel (~30 testfiler); A-matt saknar servervalidering. Max fragas 5/6
- [KLAR 677] parkerat_647_648/651/666 bevisat INNE i main, arkiverade — 2026-11-28
- [KLAR 675 main 4f4bf8c] Ihopslagning natt/2026-11-28 (673 skordaren) ff pa main — 2026-11-28
- [KLAR 674] Stada output/parkerat_*: 670/671 (tomma) arkiverade; 647_648/651/666 kvar - patchar gar inte att reverse-applicera, jamfor manuellt mot commits 647-667 i dagchatt — 2026-11-28

## Klart 2026-11-27
- [KLAR 670+671, PRODUKTION bec139b (672)] Skydd C2b: fasadval per rokkanal + hint pa servern — 2026-11-27
- [KLAR 668, PRODUKTION 73badda (669)] Skydd C2c: BFS/NVI-texterna pa servern — 2026-11-27
- [KLAR 664, PRODUKTION d65af5a] Vald byggnad (byggnadstyp + BYA), ny BYA-text, inget registret i produktvalet — 2026-11-27
- [KLAR 663, PRODUKTION d65af5a] Skydd C2a: konstruktionshandling-regeln pa servern — 2026-11-27
- [KLAR 657 main 89fafdb] Pilotkontrollen datadriven (11 kommuner) — 2026-11-27
- [KLAR 654+655+656, main 3b1769e] Kon skriver AVBRUTEN fast sessionen blev klar: vakt.py sag inte suffix-sessioner (regex) - rattat 3b1769e — 2026-11-27

## Klart 2026-11-26
- [KLAR 646 PRODUKTION a850dcd] Not 1 skrivs inte vid befintlig skorsten (Max klickfraga 2026-11-26) — 2026-11-26
- [KLAR 644b PRODUKTION ee7b7d9] Eldstad + schematisk rokkanal syns invandigt aven vid befintlig skorsten (Max skarmdump 09:10) — 2026-11-26
- [KLAR 639d PRODUKTION 402a4cd] Skydd C1: rivningens regler pa servern — 2026-11-26
- [KLAR 643] Skordaren 640 ihopslagen pa main — 2026-11-26

## Klart 2026-11-25
- [KLAR 636 PRODUKTION aadd9ec] Plan 290 steg 2: kommunprofilerna som skillnader mot grundprofilen (30-41 rader per kommun), datadrivna tester, alla 11 oforandrade i produktion — 2026-11-25
- [KLAR 633e PRODUKTION 0bec146] Kopieringsskydd del A+B: pilotkod for adressokning/flygbild, hashad sparlogg, kod-id i PDF, kommunkrav-vitlista, tak 40/12 per pilotkod och dygn — 2026-11-25

## Ideer (inget beslut)
- [3, Utredning, Ritmotor] Takform och höjd automatiskt ur Lantmäteriets laserdata — 2026-11-25
- [3, Utredning, Formulär] Ritningar ur kommunens byggarkiv (bakom BankID) — 2026-11-25
- [3, Utredning, Formulär] Ventilationstyp ur Boverkets energideklarationer — 2026-11-25
- [3, Idé, Ritmotor] Mätverktyg och import av befintliga ritningar (IFC/DWG) — 2026-11-25
- [3, Idé, Affär och juridik] Fas 2: Bolagsverkets ombudstjänst för fullmakt — 2026-11-25
- [3, Idé, Ritmotor] Fasadritning bara vid utanpåliggande skorsten (utreds per kommun) — 2026-11-25
- [3, Idé, Regler] Regelregister med bevakning av ändrade regler — 2026-11-25
- [3, Claude, Ko och arbetssatt] pyproj DataDirError (PROJ_DATA) ibland under xdist i test_hela_flodet_0162 (741) - satt PROJ_DATA tidigt i conftest — 2026-12-02
- [2, Claude, Kommunprofiler] (KLAR 746) scripts/pilotklart.py --alla tar nu med icke-pilot 0184/0380 som saknas i MATRIS -> filtrera pa pilot eller lagg in i MATRIS (742 Forslag) — 2026-12-02
- [2, Claude, Ko och arbetssatt] test_ag2_kundflode_pilotruta foll igen i 746-sviten trots 741-fixen (gron vid omkorning) + test_iphone_oinzoomat_mitt_ingen_overlap - granska last/xdist — 2026-12-02
- [1 (Max 2026-12-02 19:45), Claude, Ritmotor] 0114: sektionsritning + gavelfasad med skorstenshojd over nock och taktackningsmaterial (kand lucka 745-748) -> 750 utredning efter 749, sedan genomforande; Max ser ritningarna fore deploy — 2026-12-02
- [1 (Max 2026-12-02), Claude, Kommunkontakt] Gmail-utkast till de 7 Fas B-kommunerna med exempelpaket, mall = Ostersundsmejlet 2026-11-24; 751 tar fram filer efter 750, Claude skapar utkasten (skickas aldrig av Claude) — 2026-12-02
- [1 (Max 2026-12-02: Fas C Sthlms lan), Claude, Kommunprofiler] Fas C KARTLAGD 2026-12-02: 0126 Huddinge, 0182 Nacka, 0136 Haninge, 0120 Varmdo, 0127 Botkyrka, 0138 Tyreso, 0125 Ekero -> diff mot profiler (natt-las-bar som 737), sedan profiler + kundguide med regelgranskning; Nacka/Varmdo automatiskt beslut kraver kompletta obligatoriska bilagor inkl. kontrollplan — 2026-12-02
- [3, Claude, Ko och arbetssatt] test_fasad_forhandsvisning_463::test_nytt_varde_triggar_ny_begaran instabil (taklutning 27 i st f 35, 749b) — 2026-12-02
- [1 (Max 2026-12-02 "Utveckla Upplands Vasby och gavel"), Claude, Ritmotor] 750 KLAR: (a) 755 taktackningsmaterial (spec + regelgranskning klar, ko efter 754); (b) sektionsritning_eldstad.py (A-A genom skorstenen, eldstad_hojd_m, bjalklag_typ, 5_Sektionsritning.pdf) - 3-4 sessioner, regelrunda forst; sedan 0114 pilot true (+ varning tomt taktackningsfalt for 0114, granskning 755) + deploy med Max. Galler aven Haninge/Tyreso (Fas C) — 2026-12-02
- [2, Claude, Ritmotor] Skalor mot kommunkrav: Uppsala 0380 begar situationsplan 1:400 och fasadritning 1:100 (vi gor sit 1:500, fasad 1:50); Sundbyberg/Sigtuna anger fasad 1:100. Utred om skala per kommunprofil — 2026-12-02
- [2, Claude, Pilotkontroll] pilotklart/751-generering med annan kommun an fastighetens ger fel kommunnamn i ritningar/kontrollplan ("Solna Lahall 12:9") och platshallar-PDF for fasad/DoP; exempelpaket ska tas ur riktig generering — 2026-12-02
- [1 (Max 2026-12-03), Max, Deploy] Godkann rattad deployprompt 754 (output/spec/754_prompt_rattad.md, sha c854531b; forsta versionen avvisades av bevakaren pga forsta raden) — 2026-12-03
- [1, Claude, Kommunprofiler] Fas C: 756 diff KLAR; 757 (0127 Botkyrka + 0138 Tyreso, pilot false) spec + regelgranskning klar, koas efter 754/755; sedan 0136 -> 0125 -> 0126 -> 0182 -> 0120 (0120 ny plattform, 0125/0120 intygan, 0126/0182 auto-beslut). Max-fragor: Huddinge auto-beslut, Varmdo en eldstad per arende, Nacka-intyget — 2026-12-03
