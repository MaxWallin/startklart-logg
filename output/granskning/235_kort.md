# Kort granskning session 235

## COMMITS
b395e0d feat(session235): Materialinventering som egen handling (PDF) i rivningsflodet

## FALLNA KOMMANDON
- 2026-10-21T10:31:49Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-21T10:28:44Z  2465 passed, 1 skipped, 54 warnings in 1797.30s (0:29:57)

## TESTANDRINGAR
- Write tests/test_materialinventering_235.py (ny)
- Edit tests/test_materialinventering_235.py (ny)
  + ny: assert 'Ej angivet' in txt
- Edit tests/test_materialinventering_235.py (ny)
  + ny: assert arcnames == [

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NE — baslinje och kartläggning i koden
## NF — PDF Materialinventering
## NG — kontroll i webbläsaren
AVVIKELSE: Spec säger "lov resp. anmälan som flödet ger" men flödets default-värden ger anmälan för båda kommuner (`rv-plan` är inte förifylld). För att få lov-fallet (4 filer med situationsplan) satte scriptet in en dummy-PNG manuellt i proj_dir före `rivning_zip`-anropet. Förväntat: båda fallen testade; faktiskt: båda fallen testade, men lov-fallets situationsplan är dummy (inte Lantmäteri-genererad).
## NH — avslut

## FORSLAG
1. Lägg till en Materialinventering-sektion i rivningsformulärets steg 2 (eller eget steg) där kunden kryssar Ja/Nej/Vet ej per kategori och fritext för "Var" och "Hantering". Nytta: PDF:en speglar faktiska uppgifter istället för "Ej angivet". Risk: fler steg kan ge fler avhopp.
2. När kunden angett asbest/PCB/köldmedier: visa en varningsruta i steg 3 om att dessa kräver certifierad entreprenör. Nytta: skyddar kunden från olaglig egenhantering. Risk: skrämmer bort folk med små, lovfria rivningar.
3. Lägg till en kontroll i `generate_materialinventering` som ber om kommunnamn och trimmar whitespace. Nytta: snyggare PDF om datan är smutsig. Risk: ingen.
