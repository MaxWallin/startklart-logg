# 590 — Fasad: A-mattet pa varje fasad = avstandet projicerat i den fasadens plan (inte plan-avstandet). Max ser. Ingen deploy.

Dagsession 2026-11-22. Max 08:26 (skarmbild LAHALL 12:9 Taby, F-01 FASAD MOT OSTER): A-mattlinjen ar ca 0,4 m lang i 1:50 men etiketten sager 'A-matt 2,12 m'. Pa F-02 (SODER, gavel) stammer 2,12 m. Backlog prio 2 (585). Gren main. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon. data/regler (inkl. _sparrar), docs/regler, data/byggr rors inte. NVI-berakningen andras inte. Startar forst nar 589 ar KLAR.

## AQO — Kartlagg
1. git status ren, git pull --ff-only. grep -rn 'A-m' startklart/generators/ startklart/ --include=*.py | grep -v test. Redovisa var A-mattets linje och etikett ritas per fasad, hur eldstadens och skorstenens x pa fasaden raknas (projektion pa fasadens horisontella axel) och var 2,12 kommer ifran.
2. Rakna for LAHALL 12:9-fallet (placering/genomforing som i 585 (ab) eller testfastigheten i tests/): plan-avstand, projicerat avstand pa ostfasaden och pa soderfasaden, och vilken sida (vanster/hoger sett utifran) eldstaden ska ligga pa i varje fasad.

## AQP — Ratta
1. Etiketten pa varje fasad = langden av den ritade linjen = |x_eldstad - x_skorsten| i den fasadens plan, avrundat 0,01 m: 'A-matt 0,38 m'. Linjen och etiketten fran samma varde (en variabel).
2. Ar det projicerade avstandet < 0,05 m: ingen A-mattlinje pa den fasaden.
3. ANMARKNINGAR behaller plan-avstandet: 'A-matt 2,12 m (horisontellt avstand eldstad-skorsten i plan)'.
4. Kontrollera att eldstaden ligger pa ratt sida om skorstenen sett utifran pa alla fyra vaderstreck (byggnaden vriden). Fel sida: ratta och redovisa.

## AQQ — Tester och bilder
1. Ny tests/test_fasad_a_matt_590.py: (a) rak byggnad, genomforing 1,5 m rakt oster om eldstaden: gavel/fasad vinkelrat mot oster-vaster-axeln visar 1,50, fasaden mot oster visar ingen A-matt; (b) vriden byggnad (30 grader): projicerade varden = 1,5*cos/sin inom 0,01, etikett = linjelangd; (c) eldstadens sida rattt pa alla fasader; (d) anmarkningen har plan-avstandet.
2. Rendera LAHALL 12:9-fallet lokalt (samma indata som 585 (ab), ingen server mot produktion) till output/korningar/590/F01.png och F02.png (120 dpi).
3. Kor alla testfiler som innehaller 'A-m', 'fasad_geometri', 'fasadritning' eller 'rokkanal' (grep -rl i tests/) plus den nya. Allt gront. Hela sviten kors inte.

## AQR — Avslut
Commit 'Fasad: A-matt projicerat per fasad (590)' + push main. granska.py --session 590 --bas <HEAD fore>. Rapport output/korningar/590/rapport.md: AQO-AQQ, varden fore/efter per fasad, bildernas sokvagar, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
