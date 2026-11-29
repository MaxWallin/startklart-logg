# 607 — Jotul-skorden rattas pa gren dag/606: DOC ar EU-forsakran, inte produktblad; bara svenska; hela katalogen. Inget mot Neon. Ingen deploy.

Dagsession 2026-11-23. Granskning av 606 (dag/606 35f06d4): forsta sidan av DOC_F_305_P02_EN16510.pdf = 'EU Declaration of Conformity (DoC)' - 15 av 22 'produktblad' ar EU-forsakringar. DATASHEET_ENERGY_LABEL_* = EU 2015/1186-datablad (energi). Sprakvalet foll: inst_measures_F_500_ECO och F_602_ECO laddades i 9-11 sprak, INST_AND_USER_MAN F_230 i CZ, inst_measures_F_400_ECO bara DE; taket 150 nåddes med halva katalogen. Arbeta pa GREN dag/606 (git checkout dag/606, git pull). INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (ren). Ingen deploy, inga mejl, inget mot produktionen eller VPS. MOT NEON INGENTING. Natverk bara GET mot jotul.com och documents.jotulgroup.com (robots.txt, minst 1 s mellan anrop).

## ATF — Klassning och sprak
1. Ny klass 'forsakran' for DOC_/DoC_ (EU-forsakran om overensstammelse): laddas inte ner som produktblad; ga in i manifestet med doktyp 'forsakran' bara om doktypen redan finns i registret, annars hoppas den over och raknas. DATASHEET_* behalls som produktblad. Las forsta sidan av 3 DATASHEET-filer och 3 INST_MEASURE-filer och redovisa vad de innehaller (matt? teknisk data? energi?).
2. Sprak: per modell och klass valjs EN fil: _SE (aven SE i sprakkombination som NO_SE_DK_FI), annars _EN/_UK, annars sprakfri (DATASHEET). Filer i andra sprak (DE, DK, ES, FI, FR, IT, NL, NO, PL, CZ, AT) laddas inte ner. Modellen hoppas over och raknas om ingen SE/EN finns.
3. Stada output/produktinfo/jotul/: flytta (inte radera) icke-valda filer (DOC/DoC, andra sprak) till output/korningar/607/bortvalda/ och ta bort deras poster ur manifestet. Contura/Schiedel-poster rors inte - kontrollera antal fore/efter per tillverkare (bara jotul far andras).

## ATG — Hela katalogen
1. Taket raknas pa unika nedladdade filer efter sha256-dedup: 200 filer, 200 MB.
2. Kor skordningen for Jotul pa alla 57 SE-produkter i sitemap. Redovisa tabell: modell / produktblad (DATASHEET) / monteringsanvisning (INST_MEASURE) / sprak / hoppad (skal).
3. Tester i tests/test_jotul_produktblad_606.py: DOC -> forsakran, DE/DK -> inte nedladdad, NO_SE_DK_FI -> SE, UK -> EN-fallback. Gamla tester i filen far andras (DOC -> produktblad ar fel by design).

## ATH — Avslut
Kor tests/test_katalog.py, tests/test_skorda_produktinfo_592.py, tests/test_produktblad_kallor_594.py, tests/test_jotul_produktblad_606.py. manifest.json kopieras till output/korningar/607/manifest.json. Commit 'Jotul: forsakran ej produktblad, bara SE/EN, hela katalogen (607)' pa dag/606 + git push. granska.py --session 607 --bas 35f06d4. git checkout main (ren). Rapport output/korningar/607/rapport.md: ATF-ATG med tabellen, innehall i lasta forstasidor, manifest fore/efter per tillverkare, forslag sist. Sist: HEAD dag/606, origin/dag/606, HEAD main, origin/main, git branch --show-current (main), git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
