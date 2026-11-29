# 577 — Genomforing i tak som eget steg (forslag A, Max 2026-11-20 17:40 + prio 1 2026-11-21). Main, ingen deploy.

Bakgrund: Max iPhone-test Taby (produktion 832b109): genomforingen (dar skorstenen gar genom taket) ar svar att placera - eldstaden flyttas med nar man drar. Max valde forslag A: (5) eget steg direkt efter eldstadssteget, eldstaden last och gra, genomforingen dras fran eldstaden som ett gummiband med avstand och riktning live ('1,5 m mot nordost'), knapp 'Rakt ovanfor'; (6) valt alternativ ska alltid synas; (7) storre Ja/Nej-knappar utan radbrytning. Luckans riktning andras INTE.

## APD — sla ihop natten + kartlaggning
- git status, git log --oneline -3, git fetch. Om origin/natt/2026-11-21 inte ar del av main: git merge --ff-only origin/natt/2026-11-21; gar inte ff: git merge --no-edit origin/natt/2026-11-21. Konflikt: git merge --abort, redovisa, fortsatt utan sammanslagning. Push efter lyckad sammanslagning.
- Kartlagg (fil:rad) i static/js/eldstad.js och templates: eldstadssteget, blocket eld-genomforing-block (eld-genomfr-seg, eld-genomfr-val, eld-amatt-row, eld-amatt-m), dragGen/drag i setup() (ca rad 700-790), _eldRitaGenomforing, eldGenomfrSet, eldAmattInput, _eldRiktNamn (rad ~1153), hur stegen visas och navigeras, och var genomforing_x/genomforing_y skickas (ca rad 2281, 2855). Redovisa hur koordinaterna ar orienterade (vilken axel ar norr).

## APE — nytt steg
- Nytt steg 'Genomforing i tak' direkt efter eldstadssteget, i samma stegnavigering (Tillbaka/Nasta, stegraknare). Blocket eld-genomforing-block flyttas dit; behall alla befintliga id:n och FormData-falten genomforing_x/genomforing_y oforandrade sa backend och befintliga tester inte paverkas.
- Fraga overst: 'Gar skorstenen rakt upp ovanfor eldstaden?' med tva stora knappar 'Ja, rakt ovanfor' / 'Nej, pa annan plats'. Knapparna: minst 48 px hoga, white-space: nowrap, full bredd delad lika pa 375 px viewport, ingen radbrytning. Valt alternativ syns tydligt (fylld bakgrund + bock) och star kvar nar man gar tillbaka och fram.
- Kartan i steget: eldstaden ritas last och grå (ej dragbar, klick flyttar den inte). Vid 'Nej': genomforingsmarkoren startar 1,0 m fran eldstaden (inuti byggnaden) och dras fritt; en streckad linje (gummiband) fran eldstadens mitt till genomforingen; text live intill linjen och under kartan: '<avstand> m mot <vaderstreck>' med komma som decimaltecken och vaderstreck ur samma logik som _eldRiktNamn (riktningen fran eldstad till genomforing, verklig norr). Gransen ELD_AMATT_MAX_M och snap inuti byggnaden behalls. Faltet eld-amatt-m finns kvar och uppdateras live; inmatning dar flyttar markoren som i dag.
- Knapp 'Rakt ovanfor' (sekundar) i Nej-laget: satter genomforingen pa eldstaden och valet till Ja.
- Eldstadssteget: tas genomforingsdelen bort darifran; drag i eldstadssteget flyttar bara eldstaden. Flyttas eldstaden efterat aterstalls genomforingen till 'Ja' bara om den skulle hamna utanfor byggnaden, annars behalls relativ forskjutning.
- Andra inte NVI-berakningen, fasad-, plan- eller situationsritningarna, texter i PDF eller kommunprofiler.
- Cache-bust: hoj ?v= for eldstad.js/css i templates.

## APF — tester, bilder, avslut
- Ny fil tests/test_genomforing_steg_577.py (Playwright, lokal server, MEJL_TRANSPORT=mock, LAHALL 12:9 0160): a) nya steget finns efter eldstadssteget; b) i genomforingssteget flyttar drag pa eldstaden den inte; c) Nej + drag ger text som matchar '\d+,\d\d m mot (norr|nordost|oster|sydost|soder|sydvast|vaster|nordvast)' (med svenska tecken) och eld-amatt-m > 0; d) 'Rakt ovanfor' ger 0,00 och Ja vald; e) knapparna inte radbrutna vid 375x812 (hojd < 2 x radhojd) och >= 48 px; f) valet star kvar efter Tillbaka + Nasta; g) generate-zip med Nej 1,5 m innehaller fasad/planritning som i dag (genomforing_x/y skickas).
- Befintliga tester som forvantar genomforingen i eldstadssteget: andra INTE, redovisa fil:rad och STOPP for den delen (Claude rattar i nasta session).
- Kor: test_genomforing_steg_577 samt alla filer under tests/ som innehaller 'genomfr', 'genomforing' eller 'amatt' (grep -l), test_e2e_eldstad*, test_kommunprofil_572. HELA SVITEN KORS INTE.
- Skarmbilder iPhone 375x812, deviceScaleFactor 2, till output/korningar/577/bilder/: 1) genomforingssteget Ja valt; 2) Nej med genomforing 1,5 m mot nordost (eller narmaste); 3) eldstadssteget utan genomforingsdelen. Oppna med Read och beskriv.
- Commit 'Genomforing i tak som eget steg (577)' och push pa main. Rapport output/korningar/577/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
