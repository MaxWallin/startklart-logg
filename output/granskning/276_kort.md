# Kort granskning session 276

## COMMITS
35d29b3 docs: kontroll av produktion (session 276)

## FALLNA KOMMANDON
- 2026-10-25T11:24:18Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160
- 2026-10-25T11:25:09Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160
- 2026-10-25T11:27:11Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_276/0188
- 2026-10-25T11:28:08Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_276/0115
- 2026-10-25T11:28:53Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_276/0117
- 2026-10-25T11:29:40Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0162 --ut output/e2e_prod_276/0162
- 2026-10-25T11:31:04Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_276/0160 --rokkanal be
- 2026-10-25T11:32:16Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_276/0188 --rokkanal be
- 2026-10-25T11:33:11Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_276/0115 --rokkanal be
- 2026-10-25T11:33:57Z exit=1 python3 output/e2e_prod_276/kor.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_276/0117 --rokkanal be
- 2026-10-25T11:42:38Z exit=1 python3 output/e2e_prod_276/extra/kor_rivning.py dator
- 2026-10-25T11:43:40Z exit=1 python3 output/e2e_prod_276/extra/kor_rivning.py dator
- 2026-10-25T11:48:23Z exit=127 bash -c cd output/e2e_prod_276/extra \&\& unzip -o rivning_paket.zip 2_Rivningsplan.pdf \&\& pdftoppm -r 100 -f 1 -l 1 2
- 2026-10-25T11:52:21Z exit=1 lsof -nP -iTCP:8000
- 2026-10-25T11:52:25Z exit=1 lsof -nP -iTCP:8000
- 2026-10-25T11:55:27Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-10-25T11:58:49Z exit=1 lsof -nP -iTCP:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TR — förkontroll (Nyckelord: BASLINJE)
Status: OK.
## TS — kontroll i produktion (Nyckelord: e2e_prod_276)
Status: AVVIKELSE (0160/0188/0115/0117 e2e_prod stoppas på fält som session 265 lade till; 0162 OK; alla extra kontroller utom rivningens situationsplan-innehåll OK).
## TT — avslut (Nyckelord: granska)
Status: OK.

## FORSLAG
- `scripts/e2e_prod.py` behöver fylla de två nya tvingande fälten `konstruktion` och `forbranningsluft` i steg 2 (nytt per 265, krav för alla kommuner utom Danderyd). Fallet i 4/5 kommuner idag speglar en reell lucka i deploy-kontrollen. **Öppen fråga: ska scriptet lära sig fylla dem per kommun via `/api/actions/kommunkrav/{kod}`, eller ska testfallet för Täby/Norrtälje/Vallentuna/Österåker uttryckligen peka ut defaultvärden?**
- Rivningens situationsplan hamnade inte i zip när byggnad valts via `#rv-byggval`-kortet (frontend skickade antingen `byggnad_lat/lon=0,0` eller `situationsplan_rivning` svarade med 400). **Öppen fråga: kort felsökning om kortklick ska sätta `selectedBldg.lat/lon` eller om API:ets `Form(...)`-krav på lat/lon behöver bli valfria när byggnadspolygonen går att derivera ur byggval-id?**
- Chrome mot produktion på Macen är fortsatt vacklande — i den här sessionen räckte en re-launch för att ta sig förbi en engångs-timeout mot `startklart.ai`. **Öppen fråga: lägga en liten retry (1 omförsök efter 10 s) i `output/e2e_prod_<NNN>/kor.py` som drar sig från `docs/ref/chrome_nat_mac.md` istället för att en session ska behöva skrivas om.**
HEAD lokalt: 35d29b31fedda8f208bb6952c53fa90ab71d5edd
origin/main: 35d29b31fedda8f208bb6952c53fa90ab71d5edd
VPS: ej kontrollerad
