# 743 - Fas B steg 3: profiler + kundguide for 0183 Sundbyberg, 0139 Upplands-Bro, 0187 Vaxholm (Sokigo Medborgarservice). Pa main, INGEN deploy.

Skrivet 2026-12-02 av Claude. Max 2026-12-02: Fas B hogst upp, ordning Godkanns. Bygger pa 742 (0184/0380). Rapportera under BLW, BLX, BLY, exakt de.

## Underlag (las HELA)
- output/kartlaggning_737/diff.md (Oversikt + avsnitten 0183, 0139, 0187)
- output/kartlaggning_737/forslag_0183.json, forslag_0139.json, forslag_0187.json
- output/spec/kartlaggning_0183_2026-12-01.md, _0139_, _0187_ (facit; vid konflikt galler kartlaggningen, redovisa)
- output/korningar/742/rapport.md och startklart/data/kommuner/0184.json (struktur fran 742)

## Tillatna filandringar
- Nya: startklart/data/kommuner/0183.json, 0139.json, 0187.json (+ data/byggr/<kod>.json om 742 skapade motsvarande); tests/test_kundguide_fasB_743.py.
- Ny plattform 'sokigo_medborgarservice': minsta mojliga gren i startklart/mejl/innehall.py::steg_lista och/eller startklart/generators/kundguide.py (stegen: Anmalan avser Installation -> Eldstad + Rokkanal; Typ av byggnad Enbostadshus -> Aganderatt; fritext 'Beskriv vad du vill gora?'; datum MM/DD/AAAA; sista knapp 'Ansök' som SKICKAR DIREKT utan granska-sida - guiden ska saga det tydligt). Befintliga plattformar far inte andra beteende.
- Inga andringar i data/regler/, ritmotorn, formularet eller produktionsconfig. Befintliga testforvantningar bara enligt testmandat 2026-11-27, med diff.

## BLW - profilerna (D)
Som 742 BLS men for de tre: plattform sokigo_medborgarservice, inga eldstadsfalt (etjanst_svar.falt tom + fritext_falt), fasadfraga null, byggstart {datumformat MM/DD/AAAA, tvingande false}, byggnadstyp med exakta alternativ + underval Aganderatt, bilagefalt med exakta rubriker per kommun (0139/0187 tva slotar, separat Prestandadeklaration; 0183 egen lista), kontrollplan-rubrik 'Förslag till kontrollplan', DoP skorsten (0183 valfri, 0139/0187 kravs), endast pdf, 200 MB totalt, laddtid 15-25 s (0139). Hitta inte pa: saknas -> null och redovisa.
Nyckelord: etjanst_svar

## BLX - kundguiden (T)+(N)
Generera guide_<kod>.txt for de tre till output/kartlaggning_743/, diffa mot output/kartlaggning_737/guide_<kod>.txt, hela diffen i rapporten. Kontroll: en sida, exakta faltnamn, inga eldstadsfalt, 'Ansök' + varning att den skickar direkt, datum i MM/DD/AAAA, inga hittepa-varden. Regenerera aven guide_0184/0380/0186 och visa att de ar oforandrade mot 742.
Nyckelord: kundguide

## BLY - tester, commit
1. tests/test_kundguide_fasB_743.py for de tre (profil laddas, ordning/etiketter, sista knapp, datumformat, inga eldstadsfalt, en sida).
2. Riktat: tests/*kundguide*, *innehall*, *mejl_kund*, *pilotklart*, *profil*. Sedan sviten EN gang: bash scripts/svit.sh 743; vanta med grep '^SVIT RESULTAT' /tmp/svit_743.log. Kanda instabila (inkl. pyproj-flaken i test_hela_flodet_0162) far koras om en gang med SVIT_FILER; gront vid omkorning raknas som gront.
3. Bara gront: commit 'Ko 743: Fas B profiler + kundguide 0183/0139/0187 (Sokigo Medborgarservice)' och git push origin main. Ingen deploy.
Nyckelord: SAMLAT
