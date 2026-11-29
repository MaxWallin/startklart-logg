# Kort granskning session 444

## COMMITS
6f8db29 docs: StartKlart OS kvalitetspass (session 444)

## FALLNA KOMMANDON
- 2026-11-07T13:11:24Z exit=127 python output/os_444/kallkontroll.py
- 2026-11-07T13:11:27Z exit=1 python3 /Users/max/StartKlart/output/os_444/kallkontroll.py
- 2026-11-07T13:11:37Z exit=1 ls /Users/max/StartKlart/docker-compose.yml /Users/max/StartKlart/startklart/config.py
- 2026-11-07T13:11:51Z exit=1 python3 /Users/max/StartKlart/output/os_444/kallkontroll.py
- 2026-11-07T13:12:21Z exit=1 ls /opt/startklart
- 2026-11-07T13:12:22Z exit=1 ls /Users/max/StartKlart/host/
- 2026-11-07T13:24:15Z exit=1 python3 /Users/max/StartKlart/output/os_444/kallkontroll.py
- 2026-11-07T13:24:48Z exit=1 python3 /Users/max/StartKlart/output/os_444/kallkontroll.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_os_kvalitet_444.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RH — baslinje och metod — Status: OK
## RI — kvalitetspass — Status: OK
## RJ — prov och avslut — Status: OK

## FORSLAG
- 442:s test `test_beslut_har_kalla` godkanner ocksa `CLAUDE.md`-strangen utan `.md`-andelse; test_os_kvalitet_444 kompletterar med fil-existens men hoppar over `git log`-rader och CLAUDE.md-paragrafreferenser. Om Max vill, ersatt fler `output/spec/START_ny_chatt_2026-11-06.md:NNN`-radreferenser med `output/beslutslogg.md:NNN` (rader i beslutsloggen ar mer stabila an i chatt-startfilen).
- `docs/os/kallor.md`: refererar artefakten `claude.ai/artifact/WXximj7ESKro1fcHgthxog` via `output/spec/START_ny_chatt_2026-11-06.md:171`; kolla efter deploy att den mockup-raden fortfarande stammer.
- `startklart/produktregister.py` finns inte som fil i repot; produktregistret ar en databastabell (Neon). `docs/ref/produktregister_dop.md` nämner det som tabellen `produktregister` + migrations. OS-filen `regel-produktregister-dop.md` pekar nu pa `startklart/dop/` + migrations; om Max vill att bruk av Neon-tabellen ska dokumenteras mer, foreslas en kort rad om `migrations/001_produktregister.sql` i `docs/ref/produktregister_dop.md`.
