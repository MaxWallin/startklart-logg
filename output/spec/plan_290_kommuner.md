# Plan: StartKlart for alla 290 kommuner (Max Godkanns 2026-11-23 ca 20:30)

Princip: data, inte kod. En nationell grundprofil som alla kommuner arver + en liten skillnadsprofil per kommun med kalla, citat och datum + synlig verifieringsniva.

## Steg 1 — Grundprofil och nivaer (session 620, natt)
- startklart/data/kommuner/_grund.json: eldstadspaketet ur lagkraven (PBL/PBF, BFS 2024:7): situationsplan, planritning, fasadritning (ny skorsten), prestandadeklaration eldstad + rokkanal, kontrollplan, konstruktionshandling vid behov. Generiska rubriker, kalla per rad.
- profil.py: kommunprofil = _grund + kommunens avvikelser (rubriker, inskicksvag, tillagg, borttag). Falt 'niva' 0-3 per kommun.
- De 11 pilotkommunerna: utdata byte for byte oforandrade (baslinje 571).
## Steg 2 — Skillnadsprofiler for de 11 (dag, Max ser)
Skriv om de 11 profilerna som avvikelser mot _grund; ange niva (0160/0188/0115/0117/0162: 3 skarpt provade; 0123/0163/0186/2380/2580: 2 kartlagda inloggat; 2321: 2 blankett). Datadrivna tester (kommunlistor ur profilerna, inga hardkodade listor).
## Steg 3 — Skordare for 290 kommuner (natt + Max granskar avvikelser)
Las varje kommuns publika eldstadssida/checklista (robots.txt, 1 s mellan anrop), sprakmodell extraherar till skillnadsprofil med citat; plattform identifieras (Sokigo/ByggR-Abou, Open ePlatform, BlockPage/twoday, Netpublicator m.fl.). Rapport: kommun / plattform / inskicksvag / avvikelser / osaker. Manadsvis kontroll av sidornas hash -> flagga andringar.
## Steg 4 — Niva i formularet (dag, deploy kraver Max Godkanns)
Alla 290 valbara. Niva 0: 'Kommunens krav ej verifierade - paketet foljer lagkraven'. Niva 1: 'Kontrollerad mot kommunens checklista'. Niva 2-3: ingen varning.
## Steg 5 — Lard av riktiga arenden
Kompletteringsbegaran registreras per kommun och blir en profilrattning.
## Oppet for Max
- Ordval i nivavarningarna (steg 4).
- Vilka kommuner prioriteras for niva 2 (inloggad kartlaggning per plattform).
