# Session 469 — Kundflodet: (1) fastighetstyp fran Lantmateriets andamal utan att kunden kan justera, (2) tilluftsintag pa grannhus enligt den befintliga mjuka 10-metersregeln (GRANNHUS_TILLUFT_M) — lika for ny invändig rökkanal, utanpaliggande och befintlig skorsten. Dagtid pa main. Ingen deploy.

Beslut av Max 2026-11-09 14:0x: B-467-1 Godkanns 'utan att låta kunden justera'; B-467-2 'använd den mjuka 10-meters regeln vi redan har i avstånd till närmsta byggnad' (ingen ny fraga till kunden). Underlag: output/spec/467_utredning_resultat.md, output/spec/464_kartlaggning_resultat.md. Montorsflodet (KUNDFLODE=0) oforandrat. Inga nya regeltexter, data/regler och data/byggr rors inte.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UP, UQ, UR, exakt de och inga andra.

## Regler
- Som output/spec/466_paket_a_rokkanal.md ## Regler (las den). Payloadens nycklar oforandrade; vardet for fastighetstyp/byggnadstyp kommer fran LM i stallet for kundens val.
- Testandringar bara i filerna pa promptens rad och bara dar en andring nedan kraver det (fil:rad gammal -> ny med beslutet). Hittar grep i UP fler testfiler som laser andrat beteende: gor INTE den delen, redovisa (AVVIKELSE).

## UP — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Visa: (a) var eld-byggnadstyp satts och skickas (static/js/eldstad.js, routes, etjanst-faltet byggnadstyp), vilka varden det har, och vilket andamal LM ger for vald byggnad i eldstadsflodet (find_byggnader_within, startklart/routes/eldstad.py ~89; huvudbyggnad); (b) hela den befintliga tilluftslogiken: GRANNHUS_TILLUFT_M (startklart/rules/produktdata.py), narmaste_bostad_m (startklart/routes/fastighet.py), auto-'nej'-texten, texten vid < 10 m och vid okant avstand, var den visas i UI och skrivs i e-tjanstfaltet *_487 och i PDF (tests/test_montor_tilluft.py, tests/test_tilluft_grannhus.py) — och om den galler i kundflodet och for alla tre rokkanalstyper i dag. Grep i tests/ efter eld-byggnadstyp, byggnadstyp, tilluft, narmaste_bostad. Skriv BASLINJE.
Nyckelord: BASLINJE.

## UQ — andringar (KUNDFLODE=1)
1. Fastighetstyp: satts automatiskt fran vald byggnads andamal (huvudbyggnaden om flera): 'Bostad;Småhus*' -> enbostadshus, 'Bostad;Fritidshus' -> fritidshus, 'Bostad;Flerbostadshus' -> flerbostadshus. Faltet doljs i kundflodet (kunden kan inte andra). Gar andamalet inte att mappa (t.ex. Komplementbyggnad, Ovrig byggnad, saknas): visa faltet som i dag som enda reservvag och redovisa vilka andamal som foll dit i de fem pilotkommunerna. Kundguiden/e-tjansten far samma varde som i dag skulle skickats.
2. Tilluft grannhus: den befintliga 10-metersregeln galler lika i kundflodet for invändig, utanpaliggande och befintlig: >= 10 m (LM) -> den befintliga auto-'nej'-texten med avstandet; < 10 m -> den befintliga texten med avstandet (mjuk: inget stopp, ingen fraga till kunden); okant avstand -> som i dag. Ingen ny fraga, ingen ny text. Saknas regeln i nagot av fallen i dag: koppla in samma funktion (ingen kopia).
Nyckelord: tilluft.

## UR — tester, bilder, avslut
Nytt tests/test_fastighetstyp_tilluft_469.py: (a) mappningen andamal -> fastighetstyp for de tre typerna + reserv; (b) i kundflodet (Playwright, mockat unpkg/OSM, LM-svar mockat) ar faltet dolt nar andamalet mappas och payloaden har ratt varde; (c) tilluftstexten i e-tjanstfaltet ar identisk for invandig, utanpaliggande och befintlig vid 13,8 m och vid 8 m. Kor nya + Tillatna-filerna + test_tilluft_grannhus + test_montor_tilluft + test_paket_a_466 + test_kundflode_falt + test_etjanst + test_frontend_kontrakt + test_kundguide_154 + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped.
Bilder via riktiga flodet -> output/e2e_469/: steg1 efter vald byggnad (Taby LAHÄLL 12:9) dator 1440 och iPhone (ingen fastighetstypsfraga), och resultatsidans/kundguidens rad for tilluft. Oppna med Read och beskriv.
Commit med STATUS.md i SAMMA commit ('## Session 469 (2026-11-09) — Fastighetstyp fran LM och tilluft enligt 10-metersregeln' overst, 'Senast uppdaterad: 2026-11-09 (session 469)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 469 --bas <HEAD fran UP, alla 40 tecken> sist; rapporten aven till output/korningar/469/rapport.md. Skriv ordet granska.
Nyckelord: granska.
