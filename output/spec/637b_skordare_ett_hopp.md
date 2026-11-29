# 637b - Skordaren: eldstadsspecifik sida via ett lankhopp

Bakgrund: 637 (output/korningar/637/rapport.md) 11/11 enligt rapporten, men Claudes granskning: bara 6 sidor ar eldstadsspecifika (0115 0160 0162 0188 2321 + 2580 e-tjanst). 0117 och 2380 ar generiska anmalningssidor, 0123 handlar om fasadandring, 0186 ar en allman bygglovssida. Bilagetraff 21/40 = 52,5 % (mal 70 %). 0163 robots (godtas). Gren main, HEAD be4811d eller senare (las git log -1). Ingen deploy, startklart/ rors inte.

## BAI - ett lankhopp
1. Nar vald sida inte ar eldstadsspecifik (rubrik/h1 eller forsta 300 tecken saknar eldstad|kamin|skorsten|rokkanal|braskamin|kakelugn), folj EN niva lankar fran sidan (samma doman eller kommunens e-tjanstdoman) vars lanktext eller URL innehaller nagot av orden; valj den med flest traffar for HANDLING_ORD; respektera robots och 1 s mellan anrop.
2. E-tjanstsidor (t.ex. sjalvservice.lulea.se) utan bilagelista: folj lanken 'las mer'/'regler'/'information' en niva till kommunens infosida.
3. Ny falt 'eldstadsspecifik': true/false per kommun i <kod>.json.

## BAJ - kalibrera
Kor alla 11. Redovisa per kommun: url, eldstadsspecifik ja/nej, 3 citat, bilagetraff X/Y. Mal: eldstadsspecifik for minst 9 av de 10 som inte ar robots, och bilagetraff minst 70 % (raknat utan 0163). Status OK bara om bada malen nas; annars AVVIKELSE med siffrorna och orsak per kommun. Skriv inte 'ratt' om sidan ar generisk.

## BAK - prova och avslut
Utoka tests/test_skordare_621.py: lankhopp vald nar sidan ar generisk, inte nar den ar specifik; e-tjanst -> infosida. pytest tests/test_skordare_621.py. HELA SVITEN KORS INTE. Commit 'Skordare 637b: ett lankhopp', push. Rapport till output/korningar/637b/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
