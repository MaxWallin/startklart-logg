# AVSLUTSRAPPORT session 231

Utredning: kommunernas e-tjanster for rivning (fem pilotkommuner). Ingen deploy. Ingen kodandring.

## MO baslinje

Nyckelord: BASLINJE.

```
$ git switch main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
$ git rev-parse HEAD
a0b28e96901ef4a4ae875b2491d14150b1f6bfb5
$ git rev-parse origin/main
a0b28e96901ef4a4ae875b2491d14150b1f6bfb5
$ python3 scripts/baslinje.py --head a0b28e9
BASLINJE OK
$ wc -c startklart/data/byggr/*.json
   11889 startklart/data/byggr/0115.json
   11294 startklart/data/byggr/0117.json
   25975 startklart/data/byggr/0160.json
   13194 startklart/data/byggr/0162.json
   16680 startklart/data/byggr/0188.json
   79032 total
```

Byggr-mallen for rivning finns i 0160.json (steg.rivning: 4_atgardtyp + 5_bilagor) och 0188.json (rivning_steg); 0115/0117/0162 saknar rivning-steg. output/spec/kartlaggning_<kod>_2026-10-15.md ar tematisk mall for Vallentuna/Osteraker/Danderyd/Norrtalje.

Status: OK.

## MP kartlaggning

Nyckelord: rivning_etjanst.

Dokumentet docs/ref/rivning_etjanst_231.md (12 587 bytes) skrevs: en tabell per kommun med e-tjanstens namn/URL, om rivningslov och rivningsanmalan ar samma e-tjanst (ja for alla fem — Sokigo ByggR, radio-val av "Rivning" tillsammans med marklov), falt-dumpar fran byggr json dar de finns (Taby session 54, Norrtalje session 60), bilagelistor ordagrant fran publika sidor (Norrtalje, Osteraker, Danderyd) och jamforelsetabell mot rivningsflodet.

```
$ wc -c docs/ref/rivning_etjanst_231.md
   12587 docs/ref/rivning_etjanst_231.md
$ head -1 docs/ref/rivning_etjanst_231.md
# Kartlaggning rivning e-tjanst per pilotkommun (session 231)
$ grep -c '^## ' docs/ref/rivning_etjanst_231.md
8
```

Sektioner i dokumentet: Taby 0160, Norrtalje 0188, Vallentuna 0115, Osteraker 0117, Danderyd 0162, Jamforelse mot rivningsflodet idag, Vad som behovs for en kundguide, plus intro.

Publika kallor lasta (datum: 2026-10-21):
- Taby: taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/rivning (uppdaterad 2026-04-23), /ritningar-och-handlingar, /taxor-och-avgifter-bygglov. Taby.se namner INGA specifika rivningsbilagor publikt.
- Norrtalje: norrtalje.se/sjalvservice/bygga-bo-miljo/rivningslov/ listar Situationsplan, Fasadritning eller fotografi, Rivningsplan och miljoinventering, Kontrollansvarig for komplexa.
- Vallentuna: vallentuna.se/bygga-bo-och-miljo/bygglov-och-anmalan/anmalningspliktiga-atgarder (rivning > 50 kvm anmalningspliktig), /det-ska-din-ansokan-anmalan-innehalla (allmanna krav), /marklov-och-rivingslov i sitemap (stavfel — ratt URL ger 404).
- Osteraker: osteraker.se/byggabomiljo/.../rivarivningslov.4.367d658917909e8fc2bb2a.html listar Situationsplan + Forslag pa kontrollplan + Ifylld materialinventering.
- Danderyd: danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-rivningslov/ listar Situationsplan, Fotografier av alla fasader, Miljo- och materialinventering, Rivningsplan, Kontrollplan/Kontrollansvarig.

Robots.txt kontrollerade for alla fem domaner — rivning-URL:erna faller inte under nagon Disallow-regel. 2 s mellan anrop respekterad av WebFetch-tool och agent.

Jamforelse mot rivningsflodet: 1_Situationsplan.png + 2_Kontrollplan_rivning.pdf + 3_Rivningsplan.pdf + valfria N_Fasadfoto. Saknas i flodet: Materialinventering (kravs av Osteraker och Danderyd), Fasadritning (kravs av Vallentuna, alt. av Norrtalje). Fasadfoton tacker Danderyds och Norrtaljes krav sedan session 230.

Status: OK.

## MQ forslag kundguide

Nyckelord: kundguide.

```
$ grep -c '^[0-9]\.' docs/ref/rivning_etjanst_231.md
8
```

Avsnittet "Vad som behovs for en kundguide (forslag 6)" sist i docs/ref/rivning_etjanst_231.md har 8 punkter. Punkterna sammanfattar: (1) e-tjanstlankar klara publikt, (2) rivning-radio-text per kommun (okand for Vallentuna/Danderyd — kraver BankID), (3) byggnadstyp i select (Taby 57, Norrtalje 38; okand for 0115/0117/0162 — kraver BankID), (4) bilagelistan tekniskt (Taby/Norrtalje klart; 0115/0117/0162 kraver BankID + ByggR-dump), (5) textarea "Ovriga upplysningar" (0160/0188 klart; 0115/0117/0162 BankID), (6) avgift (bara Norrtalje publikt; ovriga kan koras med generisk "enligt kommunens taxa"), (7) handlaggningstid (Norrtalje 10/4 veckor publikt), (8) specifika alternativtexter (Osteraker "Rivningslov eller marklov" kant; Vallentuna/Danderyd BankID). Bedomning: 60-70 % kan skrivas med publika kallor, resten kraver BankID + ByggR-dump av `ovriga_typeOfBuilding` + `attachments_page` for 0115, 0117, 0162.

Status: OK.

## MR avslut

Nyckelord: granska.

```
$ python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.12s
$ wc -c STATUS.md CLAUDE.md
   14859 STATUS.md
   29992 CLAUDE.md
   44851 total
$ git status --porcelain
(tomt)
$ git log --oneline -2
0ec9676 docs: uppdatera CLAUDE.md och STATUS.md
a0b28e9 docs: uppdatera CLAUDE.md och STATUS.md
$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   a0b28e9..0ec9676  main -> main
$ python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs
$ bash scripts/server.sh status
stoppad
$ lsof -ti:8000 || echo 'port 8000 fri'
port 8000 fri
$ python3 scripts/granska.py --session 231 --bas a0b28e9
SKREV /Users/max/StartKlart/output/granskning/231.md
$ python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0
```

STATUS.md har '## Session 231 ... (utredning)' overst och 'Senast uppdaterad: 2026-10-20 (session 231)'. Session 228 flyttad till docs/status_arkiv.md. STATUS.md 14 859 bytes < 20 000. CLAUDE.md 29 992 bytes < 30 000. Rapporten aven skriven till output/korningar/231/rapport.md. VPS: ej kontrollerad.

Fallna kommandon under korningen (fran output/granskning/231.md):
- 2026-10-21T03:52:16Z exit=1 — `ls /Users/max/StartKlart/data/byggr/` (fel vag; byggr ligger under startklart/data/byggr/).
- 2026-10-21T03:53:16Z exit=1 — `bash -c for f in ...` (shell-escape-fel med inbaddad python -c; ersattes med en direkt `python3 -c` i naste anrop som funkade).

Status: OK.

## HEAD

- HEAD lokalt: 0ec96769f653fe9079ee4e69970b4243efca9510
- origin/main: 0ec96769f653fe9079ee4e69970b4243efca9510
- VPS: ej kontrollerad.

## Forslag

1. **Lagg Vallentunas rattstavade URL i en liten `kommun_lanka`-ordlista** (S, Claude): sitemapen har `marklov-och-rivingslov` men ratt URL ar `marklov-och-rivningslov` — 404 nu, kan ratta vid naste publicering. Nytta: minskar risken att folja felstavad lank. Risk: ingen.
2. **ByggR-dump av `ovriga_typeOfBuilding` + `attachments_page` for 0115, 0117, 0162** (M, Max BankID): kompletterar jamforelsen med fieldDefId och alternativtexter. Nytta: forberedelse for ombudsmodell. Risk: kraver Max BankID + inloggning i tre e-tjanster.
3. **Lagg "Materialinventering"-handling i rivningsflodet** (M, Max): Osteraker och Danderyd kraver det publikt, Norrtalje namner "miljoinventering". Nytta: tacker publika krav i 3 av 5 pilotkommuner. Risk: kraver kontrollavlasning med Max om innehall.
