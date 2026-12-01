Rookanalens etikett `"Marke och modell pa rokkanalen"` (med r/o) laggs in
oforandrad i produktionens etjanst_falt oavsett kommun. For kommuner som
inte har `marke_modell_rokkanal` i profilen (alla utom 2380) kommer raden
inte synas i fyll-i-tabellen, men den anvands anda av `_bygg_fritext_std`
som hamtar skorstens-market for fritexten. Raden filtreras inte bort. Om
man vill halla routens etjanst_falt renare kan en framtida session lagga
en check pa att minst nagon kommun eller den aktuella profilen ska visa
raden innan den laggs till. Nu syns den bara i 2380-tabellen tack vare
profilen.
test_iphone_oinzoomat_vast_doljer_innervagg ar instabilt vid parallell-
korning (xdist). En framtida session kan markera testet med en retry eller
flytta det till en serial-grupp i svit.sh, t.ex. via samma mekanism som
test_samtidighet_476.
