Rekommendera att 0188 tar 2 sidor (langre "Kontrollera:"-prefix och tydligare fritext maste rymmas). Alternativt skulle man kunna trycka ihop fritextmallen till "<marke> + <skorstentyp>, <byggnadstyp>." for att spara 10-15 tecken, men det gor den minst lasbar.
`startklart/routes/eldstad.py` fyller i dag bara `marke_modell` for eldstaden, inte `marke_modell_rokkanal` fran sk_tillverkare/sk_modell. Nar produktionen anvander kundguiden mot formular med skorstensproduktval kommer rokkanal-fyllningen att saknas tills routen uppdateras. Overlat denna andring till en kommande session eftersom eldstad.py inte var i 717b:s andringsomfang.
--
HEAD lokalt: c9de884bdcaef522aac67694ba43a4b1afe33953
origin/main: c9de884bdcaef522aac67694ba43a4b1afe33953
git status: clean
VPS: ej kontrollerad.
