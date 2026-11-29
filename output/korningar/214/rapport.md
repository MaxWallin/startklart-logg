# AVSLUTSRAPPORT Session 214

Rokrorsdiameter 150 mm for 8 Jotul F 305 inlast i registret (Neon). Godkand av Max i chatten 2026-10-20.

## KD — baslinje och kontroll fore

- `git switch main`, `git pull --ff-only`: `Already on 'main'`, `Already up to date`. HEAD = `origin/main` = `868537c`. `output/ko/212/KLAR` finns. Ospararade filer: `scripts/kontroll_rokror_213.py` (kvar fran session 213).
- `inbox/dop/rokror_212.csv`: exakt 8 rader med `status=FORSLAG`, alla `varumarke=Jotul`, `modell` startar med `F 305`, `foreslaget_varde_mm=150`.
- SELECT fore for de 8 id:na: `rokror_diameter_mm=None` for alla; `kalla_falt.rokror_diameter_mm=dop` (vardet tomt); `stos_ytterdiameter_mm=None`. Ingen STOPP: `redan satt med annat varde` galler ett faktiskt varde, och vardet ar tomt for alla 8.
- Totalt antal produkter med `rokror_diameter_mm` fore: 62. `output/korningar/214/fore.json` sparad.
- Nyckelord: BASLINJE.

```
On branch main
Your branch is up to date with 'origin/main'.
868537ce6befb2371a9f0d6e22ba1bab0a3eb54a
868537ce6befb2371a9f0d6e22ba1bab0a3eb54a
output/ko/212/KLAR
FORSLAG antal: 8
2987a5c3-2007-48dc-a4b5-4d232edb8dc5 Jotul F 305 B 150
3e7006d6-f1b8-43e5-916c-cbef3d9575f0 Jotul F 305 B 150
6d5c4d13-d551-485e-a623-577c72994095 Jotul F 305 LL 150
e0a0d150-458a-424c-936f-6a2223a09dee Jotul F 305 LL 150
0d4b8b1a-16b7-4039-8149-1be0b20bdaf6 Jotul F 305 R B 150
388da82f-de3d-4148-9ee5-fead624e3e7a Jotul F 305 R LL 150
6f0e0d2b-6047-4281-a208-f0de01bed05b Jotul F 305 R SL 150
736063c7-c8ab-4bd5-a4b9-343554baf6ab Jotul F 305 SL 150
('2987a5c3-2007-48dc-a4b5-4d232edb8dc5', 'Jotul', 'F 305 B', None, 'dop', None)
('3e7006d6-f1b8-43e5-916c-cbef3d9575f0', 'Jotul', 'F 305 B', None, 'dop', None)
('6d5c4d13-d551-485e-a623-577c72994095', 'Jotul', 'F 305 LL', None, 'dop', None)
('e0a0d150-458a-424c-936f-6a2223a09dee', 'Jotul', 'F 305 LL', None, 'dop', None)
('0d4b8b1a-16b7-4039-8149-1be0b20bdaf6', 'Jotul', 'F 305 R B', None, 'dop', None)
('388da82f-de3d-4148-9ee5-fead624e3e7a', 'Jotul', 'F 305 R LL', None, 'dop', None)
('6f0e0d2b-6047-4281-a208-f0de01bed05b', 'Jotul', 'F 305 R SL', None, 'dop', None)
('736063c7-c8ab-4bd5-a4b9-343554baf6ab', 'Jotul', 'F 305 SL', None, 'dop', None)
tot_fore=62
```

Status: OK.

## KE — skript med torrkorning

- Nytt skript `scripts/skriv_rokror_214.py` (ren ASCII, enkla citattecken, inga try/except-kommentarer; samma monster som `scripts/skriv_rokror_210.py`; UPDATE kraver bara `specs->>'rokror_diameter_mm' IS NULL` eftersom `kalla_falt.rokror_diameter_mm='dop'` ska skrivas over till `'anvisning'` nar vardet nu fylls i).
- Nytt test `tests/test_skriv_rokror_214.py` (7 tester, patchad DB via MagicMock, ingen Neon-kontakt).
- Torrkorningen listar exakt 8 rader (F 305 B x2, F 305 LL x2, F 305 R B, F 305 R LL, F 305 R SL, F 305 SL).
- Nyckelord: torrkorning.

```
.......                                                                  [100%]
7 passed in 0.11s
rader_att_skriva=8
  Jotul F 305 B = 150 (kalla=anvisning)
  Jotul F 305 B = 150 (kalla=anvisning)
  Jotul F 305 LL = 150 (kalla=anvisning)
  Jotul F 305 LL = 150 (kalla=anvisning)
  Jotul F 305 R B = 150 (kalla=anvisning)
  Jotul F 305 R LL = 150 (kalla=anvisning)
  Jotul F 305 R SL = 150 (kalla=anvisning)
  Jotul F 305 SL = 150 (kalla=anvisning)
torrkorning klar. inga db-andringar.
```

Status: OK.

## KF — skrivning och kontroll

- `python3 scripts/skriv_rokror_214.py --apply --bekrafta 8` kord ordagrant, en gang: `skrivna=8`.
- SELECT efter: alla 8 raderna har `rokror_diameter_mm=150` och `kalla_falt.rokror_diameter_mm=anvisning`; totalt antal med `rokror_diameter_mm` efter = 70 (= 62 + 8); `stos_ytterdiameter_mm` orord (None for alla 8).
- Nyckelord: rokror_diameter_mm.

```
rader_att_skriva=8
  Jotul F 305 B = 150 (kalla=anvisning)
  Jotul F 305 B = 150 (kalla=anvisning)
  Jotul F 305 LL = 150 (kalla=anvisning)
  Jotul F 305 LL = 150 (kalla=anvisning)
  Jotul F 305 R B = 150 (kalla=anvisning)
  Jotul F 305 R LL = 150 (kalla=anvisning)
  Jotul F 305 R SL = 150 (kalla=anvisning)
  Jotul F 305 SL = 150 (kalla=anvisning)
skrivna=8
('2987a5c3-2007-48dc-a4b5-4d232edb8dc5', 'Jotul', 'F 305 B', '150', 'anvisning', None)
('3e7006d6-f1b8-43e5-916c-cbef3d9575f0', 'Jotul', 'F 305 B', '150', 'anvisning', None)
('6d5c4d13-d551-485e-a623-577c72994095', 'Jotul', 'F 305 LL', '150', 'anvisning', None)
('e0a0d150-458a-424c-936f-6a2223a09dee', 'Jotul', 'F 305 LL', '150', 'anvisning', None)
('0d4b8b1a-16b7-4039-8149-1be0b20bdaf6', 'Jotul', 'F 305 R B', '150', 'anvisning', None)
('388da82f-de3d-4148-9ee5-fead624e3e7a', 'Jotul', 'F 305 R LL', '150', 'anvisning', None)
('6f0e0d2b-6047-4281-a208-f0de01bed05b', 'Jotul', 'F 305 R SL', '150', 'anvisning', None)
('736063c7-c8ab-4bd5-a4b9-343554baf6ab', 'Jotul', 'F 305 SL', '150', 'anvisning', None)
tot_efter=70
```

Status: OK.

## KG — avslut

- Hela sviten mot standardserver: `2 failed, 2340 passed, 1 skipped, 54 warnings in 1526.42s (0:25:26)`. Omkorning i isolation: `tests/test_frontend_m2_m3.py::test_m3_kryssruta_styr_knappen` → `1 passed in 14.30s`; `tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` → `1 passed in 68.46s (0:01:08)` — AVVIKELSE: bada instabila (Playwright-flaky, samma monster som 116/209/211/212). Inget test faller pa grund av den nya datan.
- `docs/ref/rokror_dop_tackning.md` fick raden `Inlast i registret 2026-10-20 (session 214): 8 Jotul F 305, 150 mm (NOBB-anvisning)`.
- Commit `data(session214): rokrorsdiameter 150 mm for 8 Jotul F 305 inlast i registret` + STATUS.md i SAMMA commit (session 212 flyttad till arkiv). Hash: `d417e0d`.
- Push `origin/main`: `868537c..d417e0d  main -> main`.
- `scripts/spegla_docs.py`: `Speglat 32 filer`. Servern stoppad; port 8000 fri (lsof utan rader, exit=1 vid tomt resultat).
- `scripts/granska.py --session 214 --bas 868537c --inga-arkiv`: `SKREV /Users/max/StartKlart/output/granskning/214.md`.
- Fallna kommandon ur granskningen (ska redovisas har enligt Fallkrav):
  - `2026-10-20T07:23:47Z` exit=127 `wait 87524` — bash wait pa en python-process som inte var shell-barn (expected: pytest kordes i bakgrunden, pid tillhorde en annan shell). Inte en kodfel.
  - `2026-10-20T07:43:43Z` exit=1 `lsof -i :8000` — lsof returnerar exit=1 nar inget hittas, dvs port 8000 fri (expected efter server stop).
- VPS: ej kontrollerad (inga serverkommandon).
- Nyckelord: granska.

```
d417e0d0008e1503b170a3aed100954b61ca29ca
d417e0d0008e1503b170a3aed100954b61ca29ca
Speglat 32 filer till /Users/max/StartKlart/output/docs
SKREV /Users/max/StartKlart/output/granskning/214.md
```

Status: OK.

## Forslag

1. Nasta deploy till prod bor inkludera session 214:s dataandring (ren data; inga kodandringar, inga migrationer). Nytta: 8 Jotul F 305-eldstader far forifylld rokrorsdiameter i steg 2.
2. Session 215:s 32 FORSLAG (30 rader 150 mm + 2 rader F 602 ECO 125 mm) kan skrivas med samma monster nar Max godkanner. Nytta: taljer registrets rokror-tackning med 32 ytterligare Jotul-eldstader.
3. Overvag att andra `scripts/skriv_rokror_210.py` till samma UPDATE-SQL som 214 (dvs. ta bort `kalla_falt` NULL-kravet) sa att framtida inlasningar inte faller nar `kalla_falt.rokror_diameter_mm='dop'` redan ar satt utan vardepassning. Nytta: enklare omkorning utan datarensning i forvag; risk: ingen vag att slagvakta mot avsiktliga `anvisning`-overskrivningar — mitigeras av `--bekrafta N`-kravet.

## HEAD

HEAD lokalt: `d417e0d0008e1503b170a3aed100954b61ca29ca`
origin/main: `d417e0d0008e1503b170a3aed100954b61ca29ca`
VPS: ej kontrollerad
