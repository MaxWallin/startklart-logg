# Session 451 — Rattning efter 450: kallraden visas som Python-dict i kontrollplanen, tabellhuvudets Datum/Signatur/Anmarkning ihoptryckta, rivningens underrubrik felindragen. Dagtid pa main. Ingen deploy.

Granskning av Claude (bilder output/e2e_450/kontrollplan_eldstad_befintlig_sida1.png och kontrollplan_rivning_sida1.png):
1. Eldstadens kontrollplan visar sist: "Källa: {'dokument': 'docs/regler/kontrollplan_eldstad_akersberga.md', 'citat': '...', 'utgivare': '...'}, kontrollerad 2026-11-05." — en Python-dict i kundens handling.
2. Tabellhuvudet: 'Datum', 'Signatur' och 'Eventuell anmärkning' ligger tatt ihop ("DatumSignaturEventuell anmärkning") — kolumnerna Datum 26 pt och Signatur 32 pt for smala. Brodtext 7,5 pt (spec 450 krav >= 8 pt).
3. Rivningens underrubrik 'Enligt PBL 10 kap. 6–8 §§' ar indragen (drawString 20*mm) i stallet for i linje med rubriken.
Rattning av fel inom godkand riktning (Max 2026-11-08 'modern design som kundguiden', 08:58 (1)). Max veckograns ar nastan slut: kort session.

Las om den har filen efter varje kontextsammanfattning. Rapportera under SA, SB, SC, exakt de och inga andra.

## Regler
Som 450 ## Regler (output/spec/450_kontrollplan_modern_design.md). Innehallet i kontrollplanerna oforandrat utom kallradens FORM. Teständringar bara i filerna pa promptens rad och bara for kallradens form eller kolumnpositioner (redovisa fil:rad gammal -> ny). data/regler rors inte. Nekas ett verktyg eller spärras en åtgärd av en hook: STOPP, ingen omvag.

## SA — baslinje och orsak
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 8f5ed88 eller senare). Hitta var kallraden byggs (grep 'Källa' / 'Kalla' / 'kalla' i startklart/generators och startklart/regelregister.py). Fanns dict-formen fore 450 (git show e35a96f:<fil>)? Grep i ALLA generators efter samma monster (str() eller %s/format av en dict i PDF-text) — kundguide, fasadritning, situationsplan, teknisk beskrivning, rivningens handlingar. Grep i tests/ efter 'Källa' i PDF-text. Skriv BASLINJE.

## SB — rattning
1. En gemensam funktion (t.ex. regelregister.kalltext(kalla)) som gor kallan till en lasbar mening ur registrets falt, utan filsokvag: "Källa: <citat eller titel>, <utgivare>, kontrollerad <datum>." Anvands overallt dar SA hittade dict-formen. Inga nya regeltexter — bara faltens varden.
2. Eldstadens tabell: Datum och Signatur sa breda att rubrikerna har minst 4 pt luft mellan sig och till grannkolumnen; 'Eventuell anmärkning' far brytas pa tva rader i huvudet och i cellerna ('Se inskickad prestandadeklaration' far brytas). Brodtext >= 8 pt om det ryms utan overlapp; annars 7,5 och redovisa.
3. Rivningens underrubrik i samma x som rubriken och samma stil som eldstadens underrubrik.
Nyckelord: kalltext.

## SC — tester, bilder, avslut
Nytt tests/test_kalltext_451.py: ingen genererad PDF (eldstad befintlig/invandig/utanpaliggande: kontrollplan, kundguide, fasadritning; rivning: kontrollplan, kundguide) innehaller "{'" eller "'dokument'" eller "docs/regler/"; tabellhuvudets rubriker overlappar inte och har >= 4 pt mellanrum (pymupdf). Kor nya + test_kontrollplan_layout_450 + test_kontrollplan_facit_406 + test_rattning_425 + test_steg4_rader_414 + test_regelgaranti_434 + test_kundguide_154 + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_451/ (eldstad befintlig + rivning sida 1, 120 dpi); oppna med Read och beskriv kallraden och tabellhuvudet ordagrant. Nyckelord: facit.
Commit med STATUS.md i SAMMA commit ('## Session 451 (2026-11-08) — Kallrad och kolumner i kontrollplanen' overst, 'Senast uppdaterad: 2026-11-08 (session 451)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 451 --bas <HEAD fran SA, alla 40 tecken> sist; rapporten aven till output/korningar/451/rapport.md. Skriv ordet granska.
