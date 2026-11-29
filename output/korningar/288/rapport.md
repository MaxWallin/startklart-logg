AVSLUTSRAPPORT session 288 — Rättning av 287: migration 005_pilotkod körd + pilotkoderna eldanorrtälje och e2e inlagda + e2e 0160 skarp mot produktion

## VR — förkontroll

Status: OK

HEAD lokalt + origin/main efter git switch + git pull --ff-only:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
7beda3487f0207e3a028ee8b4017c0ccc793c98a
7beda3487f0207e3a028ee8b4017c0ccc793c98a
```

`output/ko/287/KLAR` finns (inte PAGAR eller AVBRUTEN):
```
DEPLOY_GODKAND.anvand
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```
(PAGAR är denna session 288s egen entry.)

`migrate.py --dry-run` före (förväntat exakt `005_pilotkod.sql`):
```
Okorda migrationer (1):
  005_pilotkod.sql
```

`GET https://startklart.ai/health` före:
```
{"status":"ok","auth":"ok","migrations":["005_pilotkod.sql"],"storage":"r2"}
HTTP 200
```

Nyckelord: BASLINJE.

## VS — migration och koder

Status: OK

`migrate.py` kord:
```
Hoppar over (redan kord): 001_produktregister.sql
Hoppar over (redan kord): 002_dop_standard.sql
Hoppar over (redan kord): 003_varumarke.sql
Hoppar over (redan kord): 004_mejl_utskick.sql
Kor: 005_pilotkod.sql ... OK
Migrationer klara.
```

`migrate.py --dry-run` efter:
```
Inga okorda migrationer.
```

`pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje'` dry-run:
```
TORRKORNING: skulle lagga till namn=Elda i Norrtälje (kod inte utskriven)
Kor med --skriv for att utfora.
```

`pilotkod.py lagg-till --kod eldanorrtälje --namn 'Elda i Norrtälje' --skriv`:
```
OK: lade till id=ec9932f7-31a1-43b7-990e-d8cff3269a87 namn=Elda i Norrtälje
```

`pilotkod.py` dry-run med e2e-koden ur `lokal_hemligt/pilotkod_e2e.txt`:
```
TORRKORNING: skulle lagga till namn=e2e (kod inte utskriven)
Kor med --skriv for att utfora.
```

`pilotkod.py` --skriv med e2e-koden:
```
OK: lade till id=0c2801b2-722a-4c31-a260-e78e076e9a23 namn=e2e
```

`pilotkod.py lista`:
```
namn                           aktiv  senast      antal
e2e                            Ja     -               0
Elda i Norrtälje               Ja     -               0
```

`GET /health` efter migrationen:
```
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
HTTP 200
```

Nyckelord: migrations.

## VT — kontroll i produktion

Status: OK (migrations OK; punkt 1-5 alla gick igenom)

Punkt 1 — utan cookie:
```
{"pilot":"kod_kravs"}
HTTP 401
```
```
HTTP 200
   78046 /tmp/startsida_288.html
2
```
(2 = `pilot-kodruta` + `view-cats` i HTML.)

Punkt 2 — fel kod → 401; e2e-koden → 200 + cookie `sk_pilot`:
```
{"fel":"fel kod"}
HTTP 401
```
```
{"ok":true,"admin":false}
HTTP 200
--- cookies ---
by
sk_pilot
```
(Cookienamnet är `sk_pilot`; tokenvärdet skrivs aldrig ut.)

Punkt 3 — normalisering `Elda Norrtalje`:
```
{"ok":true,"admin":false}
HTTP 200
```

Punkt 4 — `chrome_preflight` OK första försöket, därefter Playwright dator + iPhone:
```
variant=ny_profil omg=1 status=200 ms=1464
OK variant=ny_profil omg=1
```
```
dator: fortsatt_sel=button:has-text("Fortsätt") kodruta_dold_efter=True eldstadkort_count=1
dator: eldstad_oppet=True
iphone: fortsatt_sel=button:has-text("Fortsätt") kodruta_dold_efter=True eldstadkort_count=1
iphone: eldstad_oppet=True
```
Bilder `output/e2e_prod_288/eldanorrtalje_{dator,iphone}.png` lästa med Read: båda visar startsidan efter rätt kod — Pilot-infoboxen överst, rubriken `Välj vad du behöver hjälp med`, underrubrik, `TILLGÄNGLIGT I PILOTEN` med korten `Eldstad` (flamma-ikon) och `Rivning` (kryss-ikon), och under `KOMMER SNART` fem kort: `Bygga nytt`, `Bygga till eller ändra`, `Installationer`, `Vatten & Avlopp`, `Mark & Tomt`. Kodrutan är borta i båda. iPhone-bilden visar korten i enspaltslayout för 390 px bredd.

Punkt 5 — e2e 0160 via `output/e2e_prod_288/kor.py` (kopia av 283s kor.py) med samma flaggor som 283:
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_36d0625f
```
Artefakter i `output/e2e_prod_288/0160/`: `api_fel.txt, falt_steg2.txt, falt_steg4.txt, kundguide.pdf (50 675 bytes), paket.zip (608 109 bytes), resultatsida.png, resultatsida_text.txt, sista_sidan.png, startsida.png, steg2.png, steg4.png, zip.txt`. Zip innehåller 6 filer (kundguide + 5 handlingar). Första försöket föll — se "Fallet kommando" nedan — och gjordes om med de rätta flaggorna som 283 använde.

Nyckelord: eldanorrtälje.

### Fallet kommando (ur `output/granskning/288.md`):

- 2026-10-26T18:08:16Z `python3 output/e2e_prod_288/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_288/0160` exit=1. Orsak: första försöket angav inte `--rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0` — flaggorna som 283 använde. Specen under VT5 säger "samma flaggor som 283", så kommandot kördes om med rätt flaggor 2026-10-26T18:09:37Z exit=0.

## VU — avslut

Status: OK

STATUS.md: session 288 överst, 287 markerad `migration körd i 288`, Senast uppdaterad `(session 288)`. Session 285 flyttad till `docs/status_arkiv.md` överst. Storlek:
```
   17404 STATUS.md
   29994 CLAUDE.md
```

Commit:
```
[main 098f1c3] docs: session 288 migration pilotkod
 2 files changed, 28 insertions(+), 16 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   7beda34..098f1c3  main -> main
098f1c388ffcaa174c7efc543d24c0cd5f27c5be
098f1c388ffcaa174c7efc543d24c0cd5f27c5be
```

`spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`granska.py --session 288 --bas 7beda34`:
```
SKREV /Users/max/StartKlart/output/granskning/288.md
```
Rapporten skriven även till `output/korningar/288/rapport.md`.

Nyckelord: granska.

## HEAD lokalt, origin/main och VPS

HEAD lokalt: `098f1c3`
origin/main: `098f1c3`
VPS: ej kontrollerad (ingen ssh denna session; produktion kör fortfarande `1d43dc5` enligt CLAUDE.md).

## Förslag

1. **Lägg in `migrate.py --apply` automatiskt i deploy-skriptet eller låt `/health` 503:a tills migrationerna är körda.** Session 287 missade migrationen och sajten var stängd för alla i ~1 dygn innan session 288 rättade det. En `docker compose exec web python3 scripts/migrate.py` i spec-steg VM för deploy-sessioner (jfr `docs/ref/ko.md`) hade räckt.
2. **Lägg till `--rokkanal/--takform/--vagghojd/--taklutning/--skorsten-over-nock` som default-flaggor i `output/e2e_prod_NNN/kor.py`.** Session 288s första e2e-försök föll för att wrapper-skriptet inte sätter dem. En kommentar i filen hade räckt för att nästa session skulle komma ihåg.
3. **Lägg till en Senast använd + Antal-räknare på `/pilotkoder`-tabellen.** Max behöver se vilka pilotkoder som faktiskt används i Norrtälje för att veta vilka firmor som har kommit igång — kolumnerna finns redan i `pilotkod`-tabellen, UI:t läser dem bara inte.
