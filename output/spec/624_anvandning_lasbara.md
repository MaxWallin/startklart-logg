# 624 - Anvandning i produktion: tecken pa kopiering (las-bara)

Max Godkanns 2026-11-24 18:20: las-bara lasning av serverloggar. INGET andras pa servern, ingen omstart, ingen deploy, ingen kod andras lokalt.
Personuppgifter: IP-adresser och pilotkoder skrivs ALDRIG ut i klartext - bara sha256-prefix (10 tecken) eller klass (privat/publik), som kommandona gor.

## AWP - loggarnas tackning och vagar
Kor kommandona i prompten under AWP. Redovisa: forsta/sista tidsstampel i loggen (tackning), containerns StartedAt, om det finns en proxy (Caddy/nginx) med egen logg, antal anrop per vag (topp 40), antal 404 per vag (topp 20).

## AWQ - genereringar och klienter
Redovisa: genereringar (POST /api/generate/) per dag; per klient (hashad IP + klass) topp 20; kommunkrav-anrop per kommunkod; om alla IP ar privata/samma (proxy) - skriv det tydligt, da gar det inte att skilja testare via accessloggen.
Neon (bara SELECT, lokalt via projektets egna DB-hjalpare, vack_neon.py forst): lista tabeller (information_schema.tables, schema public) och radantal; finns tabell med pilotkod/generering/utskick/kund: antal per dag och per sha256(pilotkod)[:10]. Inga kolumner med e-post, namn eller pilotkod i klartext skrivs ut.

## AWR - bedomning och avslut
Tabell: tecken pa kopiering - ja/nej/okant med siffra och kalla for: (a) en klient med manga genereringar (>30/dygn), (b) manga olika kommuner pa kort tid fran en klient, (c) systematisk hamtning av /static/*.js eller /api/actions/kommunkrav/* for manga koder, (d) probing (manga 404), (e) okanda klienter utanfor pilotfirmorna (om det gar att avgora). Skriv ocksa vad loggarna INTE kan visa (t.ex. tackning bara sedan senaste deploy).
Rapport till output/korningar/624/rapport.md. Inga commits behovs; om rapporten committas: bara output/korningar/624/. Sist: HEAD main, git branch --show-current, raden SAMLAT. VPS-HEAD ur AWP:s forsta kommando.
