# Session 499 — Avslutsrapport

Spec: `output/spec/499_kartlagg_fasadritning_tva_blad.md` (4274 B).
Kartlaggning (ingen kodandring). Ingen deploy, inga mejl, inget mot produktionen. Lokal server ej startad.

## ZG — Kartlaggning

Status: OK.

```
$ bash scripts/k.sh wc -c output/spec/499_kartlagg_fasadritning_tva_blad.md
    4274 output/spec/499_kartlagg_fasadritning_tva_blad.md

$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only && bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
83b9bdee3dbdf9f66a05b4d39624c698c0e0003d
83b9bdee3dbdf9f66a05b4d39624c698c0e0003d

$ bash scripts/k.sh wc -l startklart/generators/fasadritning.py startklart/generators/fasad_geometri.py startklart/generators/fasadritningar.py startklart/rules/fasad.py
    1195 startklart/generators/fasadritning.py
     266 startklart/generators/fasad_geometri.py
      92 startklart/generators/fasadritningar.py
      81 startklart/rules/fasad.py
    1634 total

$ bash scripts/k.sh ls startklart/generators/fonts/
Inter-Bold.ttf  Inter-Medium.ttf  Inter-Regular.ttf  Inter-SemiBold.ttf  OFL.txt
```

- Generator: `startklart/generators/fasadritning.py:901 rita_fasadritning(d)`. Sidformat `_valj_papper:141` (A4/A3 i dagens 1:100). Vyer `_rita_vy_langsida:740` + `_rita_vy_gavel:830`. Titelruta `_rita_huvud:398` (70x32 mm). Textblock `_rita_skorsten_textblock:370`. Planskiss `_rita_planskiss:462`. Skalstock `_rita_skalstock:309`.
- Geometri: `startklart/generators/fasad_geometri.py:239 valj_vyer` (A = langsida narmast eldstaden, B = gavel narmast); `wall_info:216` (flip per vagg).
- Fonter: endast `Inter-*` i `startklart/generators/fonts/`. IBM Plex Sans Condensed finns ej i repo (Max foreslog i spec: 'eller den som redan finns i generatorn' => behall Inter).
- Fall-tabell + lista pa alla lasare + exakt lista pa testaenderingar + nya tester for 500 + 6 beslut som kravs av Max finns i `output/kartlaggning_499/resultat.md`.
- Nya test-filer for 500: `tests/test_fasadritning_tva_blad_499.py` (len(pages)==2, F-01/F-02 + `Blad 1 (2)`/`Blad 2 (2)`, skala via `get_drawings` mot `langd*20` mm, inga linjer korsar text, namnruta 180x48 mm).
- Nyckelord: BASLINJE.

## ZH — Forslag, avslut

Status: OK.

```
$ bash scripts/k.sh wc -c STATUS.md CLAUDE.md
   17275 STATUS.md
    8607 CLAUDE.md
   25882 total
```

- `output/kartlaggning_499/resultat.md` skriven med byggplan for 500 (ordning, fil, uppskattad storlek), 6 beslut som kravs av Max (typsnitt, stora byggnader > 18 m, forhandsvisningens form, nyckelplan vs planskiss, cc-matt vid valmat, sidantal i kundguiden), tabell `Tillatna testandringar` med skal per fil, lista pa nya tester for 500, och uppskattad tid 3-5 timmar.
- STATUS.md: ny rubrik 499 overst, `Senast uppdaterad` -> session 499, 496b flyttad till `docs/status_arkiv.md` (overst, fore 496). STATUS.md 17275 B (under 20000 B). CLAUDE.md 8607 B (under 30000 B). `tests/test_docs_storlek.py` kors nedan.
- Commit `docs: uppdatera CLAUDE.md och STATUS.md` + push main. `python3 scripts/spegla_docs.py` kors nedan.
- `python3 scripts/granska.py --session 499 --bas 83b9bdee3dbdf9f66a05b4d39624c698c0e0003d` sist i rapporten.
- VPS: ej kontrollerad.
- Rapporten aven skriven till `output/korningar/499/rapport.md`.
- Nyckelord: granska.

## Forslag

- Innan 500 kickas igang bor Max svara pa de 6 besluten i `output/kartlaggning_499/resultat.md` under 'Beslut som kravs av Max' (typsnitt + stora byggnader + forhandsvisningens form ar de viktigaste; de ovriga tre ar laga).
- Namnrutans ritningsnummer F-01/F-02 och status 'For anmalan' ar konstanter i generatorn; om Max vill ha en projektbunden numrering (t.ex. 2026-499-01) behover `_bygg_fasad_dict` ett nytt falt. Rekommendation: konstant i forsta versionen.

## HEAD

HEAD lokalt: `83b9bdee3dbdf9f66a05b4d39624c698c0e0003d` (vid start; ny docs-commit skapas i ZH).
origin/main: `83b9bdee3dbdf9f66a05b4d39624c698c0e0003d` (vid start).
VPS: ej kontrollerad.
