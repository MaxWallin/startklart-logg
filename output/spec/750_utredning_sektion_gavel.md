# 750 - Utredning (las-bar): sektionsritning + gavelfasad med skorstenens hojd over nock och taktackningsmaterial (krav Upplands Vasby 0114). Inga andringar.

Skrivet 2026-12-02 av Claude. Max 2026-12-02 19:40: 'Utveckla Upplands Väsby och gavel'. Kommunens krav (output/spec/kartlaggning_0114_2026-12-01.md): plan-, fasad- och SEKTIONSRITNING med eldstadens placering samt en ritning med GAVELFASAD som visar skorstenens hojd over taknock och taktackningsmaterial. Rapportera under BMR, BMS, exakt de.

## BMR - nulage (nyckelord: nulage)
Las och redovisa med fil:rad:
1. Vilka ritningar ritmotorn gor i dag for eldstad (planritning, fasadritning, situationsplan, ev. sektion): moduler under startklart/ (sok fasad, sektion, ritning, draw, matplotlib), vilka vyer fasadritningen har (lang-/gavelsida?), om skorstenens hojd over nock (A-matt, nockhojd) och mattsattning redan ritas (jfr test_fasad_forhandsvisning_463, deploy 699 A-matt), om taktackningsmaterial finns som indata i formularet (static/index.html, static/js/eldstad.js, routes/eldstad.py) eller i datamodellen.
2. docs/ref/fasadritning_utredning.md och claude/regler eller data/regler for skorstenshojd (NVI 3000/BBR) - vad finns som regelkalla.
3. Vilka kommuner som har Sektionsritning som bilagefalt i profilerna och med vilket lage.
Generera (lokalt, mock) ett paket for 0114 standardfallet och lista vilka ritningar som faktiskt kommer ut, med en skarmbild/PNG av fasadritningen till output/korningar/750/.

## BMS - forslag (nyckelord: forslag)
Skriv output/korningar/750/forslag.md: minsta vag till (a) gavelfasad med skorsten, mattad hojd over nock och text for taktackningsmaterial, (b) sektionsritning genom eldstad/skorsten (bjalklag, takfot, nock, rokkanalens genomforing), uppdelat i sessioner med uppskattad storlek, vilka nya formularfalt som behovs (t.ex. taktackningsmaterial som val), vilka regler/kallor som maste in i data/regler (regelgaranti 434), risker, och hur Max far se ritningarna fore deploy. Ingen kod.

## Regler
Inga andringar i kod, tester, config eller data; bara nya filer under output/korningar/750/. Lokal server bara via svit.sh om den behovs. Ingen deploy, inga mejl, inget mot produktion.
