# AVSLUTSRAPPORT — Session 431

## PB — baslinje och hamtning

Status: OK

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
b71db816b67ef62c858fe0f98f0aa33cfd785319
b71db816b67ef62c858fe0f98f0aa33cfd785319

$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/431_kallhamtning_verifiering.md
    3802 /Users/max/StartKlart/output/spec/431_kallhamtning_verifiering.md
```

Hamtade kallor (TLS-verifiering pa):

| Kalla | URL | Hamtad | Storlek (HTML) | sha256 (HTML) |
|-------|-----|--------|----------------|---------------|
| pbl_2010_900 | https://rkrattsbaser.gov.se/sfst?bet=2010:900 | 2026-11-06T19:48:40Z | 384 615 | 46a147b30aa6e0f271d875703480543e7c7d830627c610dd2131f97fda399576 |
| pbf_2011_338 | https://rkrattsbaser.gov.se/sfst?bet=2011:338 | 2026-11-06T19:48:42Z | 175 674 | c7c7ee7c8361c1e9d8c46a47cc14fafb86413e30d2657922b4107be6fca24992 |
| sfs_2025_974 | https://rkrattsbaser.gov.se/sfst?bet=2025:974 | 2026-11-06T19:48:44Z | 9 275 | 2c03fc9d1e7e1443adccb9ff42063a188ef0576c90e752f85861463e888c122b (0 traffar) |
| avfallsforordning_2020_614 | https://rkrattsbaser.gov.se/sfst?bet=2020:614 | 2026-11-06T19:48:46Z | 282 654 | f6a853b36050ccc705d3dc29bc018f7582b6bb422422e54233253c309a54a359 |
| lag_2000_832 | https://rkrattsbaser.gov.se/sfst?bet=2000:832 | 2026-11-06T19:48:49Z | 27 249 | 8fca210ea9eea99db6e47f896cb374afcf9646530537a64c5a6c7e2d8f843a7c |
| prop_2024_25_169 | https://data.riksdagen.se/dokument/HC03169.html | 2026-11-06T19:54:54Z | 3 467 816 | ec808e9cd6060d2b44ce6345d7e0c736d153acda1d85fef718270f0771b78a7b |
| bet_2025_26_CU2 | https://data.riksdagen.se/dokument/HD01CU2.html | 2026-11-06T19:54:56Z | 230 390 | 27f22cfd5b52ab19112f516ab23021a37da529df466672cb15d7b9bb7c24c34f |
| boverket_eldstad (allm. anmalningsplikt) | https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/ | 2026-11-06T19:50:04Z | 810 699 | 77934e722ec7c1ae3afdd19af329e3bff9b6cb05936aae1ba936ef9a63115219 |
| boverket_friggebod | EJ HAMTAD (404) | - | 0 | - |
| boverket_attefall | EJ HAMTAD (404) | - | 0 | - |
| boverket_solceller | EJ HAMTAD (404) | - | 0 | - |

HTML-filer extraherades till .txt for grep. HTML raderades efter commit (sha256 i metadata.json). BASLINJE OK.

Not om Lag 2025:974: fristaende sokning ger 0 traffar men lagen finns inarbetad i konsoliderad PBL (147 ref till "Lag (2025:974)" i pbl_2010_900.txt). Prop. 2024/25:169 + Bet. 2025/26:CU2 (ikrafttr. 1 dec 2025).

## PC — verifiering av varje lagrum

Status: OK

Metodik: grep + manuell lasning av lagtexter mot varje post i `output/spar/fakta/regelinventering.json`. Nyckellagrum verifierade:

```
$ bash scripts/k.sh grep -n '^6 kap\.' docs/regler/kallor/pbf_2011_338.txt | head -5
1479:6 kap. Anmalan

docs/regler/kallor/pbf_2011_338.txt:1479-1498:
1479: 6 kap. Anmalan
1481: 1 § For en atgard som inte omfattas av krav pa bygglov [...] kravs det en anmalan vid
1492:   4. en installation eller vasentlig andring av en hiss,
1493:      eldstad, rokkanal eller anordning for ventilation i en byggnad
1498: Forordning (2025:979).
```

Nyckelresultat per lagrum:

| Kodens hanvisning | Utfall | Ratt lagrum | Kalla |
|-------------------|--------|-------------|-------|
| "PBL 6 kap 5 §" (eldstadsanmalan, nr 1-3, 6-8) | FEL LAGRUM | **PBF 6 kap 1 § 4** | pbf_2011_338.txt:1479-1498 |
| "PBL 9 kap 2 § fasadandring" (nr 4) | FEL LAGRUM | **PBL 9 kap 15 § 3** | pbl_2010_900.txt:2688-2700 |
| "PBL 9 kap 2 §" skyddade byggnader (nr 5) | FEL LAGRUM | **PBL 9 kap 37-38 §§** | pbl_2010_900.txt:2855-2860 |
| "PBL 9 kap 4a §" 4,5 m (nr 19-20) | FEL LAGRUM + FEL INNEHALL | **PBL 9 kap 34 §** (gransen, inte "allman vag") | pbl_2010_900.txt:2807-2817 |
| Attefall 30/50 kvm, 4,0/4,5 m, 45/65 kvm (nr 22) | RATT innehall | **PBL 9 kap 4-5 §§** (Lag 2025:974 inarbetad) | pbl_2010_900.txt:2589-2622 |
| "15 kvm attefall" (nr 23) | FEL INNEHALL | 30 kvm/4,0 m/45 kvm enligt PBL 9 kap 4 § | pbl_2010_900.txt:2589-2605 |
| "Friggebod 15 kvm/3 m" (nr 24) | EJ I LAG specifikt | Ordet "friggebod" finns ej i PBL/PBF. Gamla 15 kvm absorberad i 30 kvm (Lag 2025:974). | - |
| "Solceller lovfria sedan 1 dec 2025 (Lag 2025:974)" (nr 27-28) | FEL LAGRUM + FEL INNEHALL | **PBL 9 kap 17 a § (Lag 2026:406)**, bara <= 11 kW | pbl_2010_900.txt:2715-2718 |
| "30 kvm x3" UI (nr 29) | FEL INNEHALL (solceller: FEL LAGRUM) | 45 kvm sammanlagt enligt PBL 9 kap 4 § | pbl_2010_900.txt:2589-2605 |
| "PBL 10 kap 6-8 §§" kontrollplan (nr 30-31) | RATT | PBL 10 kap 6 § (innehall), 7 § (anpassad), 8 § (egenkontroll) | pbl_2010_900.txt:3744-3779 |
| "Lag 2000:832" fullmakt (nr 45) | FEL LAGRUM (UPPHAVD) | **UPPHAVD 2016-07-01 genom SFS 2016:561**. Ratt: eIDAS (EU) 910/2014 + lag 2016:561 | lag_2000_832.txt:191 |
| 12-punkts kontrollplan rivning (nr 32) | EJ I LAG | Avfallsforordning 2020:614 19 § kraver 6 avfallsslag — inte 12-punktslistan. | avfallsforordning_2020_614.txt:834-855 |
| NVI 3000-referenser (nr 9-18) | EJ I LAG | Branschstandard, inte foreskrift | docs/regler/skorstenshojd_nvi3000.md |

Summering: **5 RATT, 12 FEL LAGRUM, 6 FEL INNEHALL, 26 EJ I LAG, 2 EJ HAMTAD**.

Fullstandigt resultat: `output/spec/431_verifiering_resultat.md` (17 287 B) och `output/spar/fakta/regelinventering.json` (31 372 B) med `verifiering`/`ratt_lagrum`/`kalla_fil` per trafft. Nyckelord: lagrum.

## PD — resultat och avslut

Status: OK

```
$ bash scripts/k.sh wc -c output/spec/431_verifiering_resultat.md STATUS.md output/spar/fakta/regelinventering.json
   17287 output/spec/431_verifiering_resultat.md
   18510 STATUS.md
   31372 output/spar/fakta/regelinventering.json

$ bash scripts/k.sh git add docs/regler/kallor/ STATUS.md docs/status_arkiv.md
$ bash scripts/k.sh git commit -m "docs: lagtexter och verifiering (session 431)"
[main 0b66249] docs: lagtexter och verifiering (session 431)
 11 files changed, 51507 insertions(+), 9 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   b71db81..0b66249  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 431 --bas b71db816b67ef62c858fe0f98f0aa33cfd785319
SKREV /Users/max/StartKlart/output/granskning/431.md
```

FALLNA KOMMANDON (ur `output/granskning/431.md`):
- 2026-11-06T19:50:44Z exit=1 python3 /tmp/sok_2025.py (ConnectionResetError pa data.riksdagen.se)
- 2026-11-06T19:52:19Z exit=1 python3 /tmp/sok2.py (ConnectionResetError pa data.riksdagen.se)

Totalt: 3 korningar/1 fallna for sok_2025.py; 2 korningar/1 fallna for sok2.py. Bada rattades och fungerade vid nasta forsok (retry-logik tillagd).

VPS: ej kontrollerad. granska. Nyckelord: granska.

## Forslag

1. Byt hanvisningarna i koden (resolver.py, actions/__init__.py, index.html, kundguide.py, eldstad.js) fran "PBL 6 kap 5 §" till **"PBF 6 kap 1 § 4"** for eldstadsanmalan — affektar 6 forekomster hogrisk som idag visar fel lagrum for kunden.
2. Byt "Lag 2000:832" i fullmakt-PDF (`kontrollplan.py:269`) till **"eIDAS (EU) 910/2014 art. 25 och lag (2016:561)"** eftersom 2000:832 ar upphavd sedan 2016.
3. Byt "PBL 9 kap 4a §" i attefall/rivning-texter till **"PBL 9 kap 34 §"** (bygglov narmare gransen an 4,5 m); formulera om "allman vag" till "gransen".

---

HEAD lokalt: `0b66249dbe05020b9a4c9215f56fa904d702613f`
origin/main: `0b66249dbe05020b9a4c9215f56fa904d702613f`
VPS: ej kontrollerad.
