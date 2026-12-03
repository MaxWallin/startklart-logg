# 751 - Exempelpaket + mejltext per Fas B-kommun (utkast till Max, skickas ALDRIG av sessionen). Inga kodandringar.

Skrivet 2026-12-02 av Claude. Max 2026-12-02: 'skapa utkast med nya bilagor till alla nya kommuners mail. Använd mitt mail till Östersund som mall'. Mallen: output/spec/mall_mejl_ostersund_2026-11-24.txt (las hela). Claude i chatten skapar Gmail-utkasten; denna session tar bara fram filer. Rapportera under BMT, BMU, exakt de.

## BMT - paket (nyckelord: paket)
For var och en av 0184, 0380, 0183, 0139, 0187, 0191, 0114: generera lokalt (mock-mejl, inget mot produktion) samma exempelfall som i mallen - Max eget hus i Taby (samma fastighet och produkter som Ostersundspaketet 2026-11-24; finns det i output/ eller tester, anvand det; annars redovisa och anvand pilotklart:s standardprodukter) - men med KOMMUNENS profil (bilagerubriker, filnamn, kontrollplan nar kommunen kraver den, fasadritning enligt nivan). Gar det inte att generera med annan kommuns profil an fastighetens: redovisa exakt varfor (fil:rad) och generera i stallet for kommunens pilotklart-fastighet MEN da far inga agarnamn eller adresser finnas i PDF:erna (kontrollera med pdftotext) - annars STOPP for den kommunen. Lagg filerna i output/korningar/751/<kod>/ med zip-filens filnamn. Total storlek per kommun < 20 MB.
Visa per kommun: filnamn + storlek, och vilka ritningar/bilagor kommunen kraver som paketet saknar (0114: sektionsritning/gavelfasad).

## BMU - mejltext + mottagare (nyckelord: mejltext)
Per kommun output/korningar/751/<kod>/mejl.txt: mallens text anpassad - kommunnamn, hur paketet laggs under just den kommunens e-tjanstrubriker (ur profilen, exakta rubriker), stycket om kontrollplan enligt kommunens krav (Ostersunds sotarprotokoll-stycke galler INTE dessa - skriv vad som faktiskt bifogas), bilagelistan = filerna i mappen. Behall Max ton, signatur och sakpastaenden ordagrant (BFS 2024:7 4 kap. 16 §). Inga nya regelpastaenden utan kalla i profil/kartlaggning.
Mottagare: kommunens allmanna e-post for bygglov/kontaktcenter ur startklart/data/kommun_register* eller profilen eller kartlaggningen; saknas den: skriv 'SAKNAS' (Claude slar upp den). Ange kalla for varje adress.

## Regler
Inga andringar i kod, tester, config, data. Bara nya filer under output/korningar/751/. Inga mejl skickas, inget mot produktion/server.
