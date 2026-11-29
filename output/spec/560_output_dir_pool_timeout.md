# 560 — En utdatamapp (OUTPUT_DIR) + DB_POOL_TIMEOUT 30 s. Ingen deploy.

Max 2026-11-18 06:40: B-OUTPUT_DIR + DB_POOL_TIMEOUT 30 s Godkanns. Ingar sedan i samlad deploy (eget Ja).

Bakgrund (548 Forslag 2, backlog 2026-11-16): startklart/config/__init__.py:26 OUTPUT_DIR pekar pa startklart/output, men mock-mejl (MEJL_TRANSPORT=mock) skriver till output/ i repo-roten — tva mappar. 550: Neon-poolen gav upp efter 8 s, kallstart tar upp till ~40 s ('DB-fel pa forsta forsok').

## AIY — kartlaggning (ingen andring)
- grep i startklart/, scripts/ och tests/ efter OUTPUT_DIR, 'output/', Path(...)/'output', kund_lankar, mock-mejl-sokvagen, gallra, spegla, granska.
- Lista varje plats som skriver eller laser utdata: fil:rad, vilken mapp den hamnar i lokalt, och vilken den hamnar i i containern (las Dockerfile och docker-compose*.yml i repot; servern rors inte).
- Lista var poolens timeout satts (psycopg_pool/SQLAlchemy, fil:rad) och nuvarande varde.
- Skriv output/korningar/560/kartlaggning.md.

## AIZ — en mapp
- En kalla: config.OUTPUT_DIR. Alla stallen fran AIY som bygger egen sokvag anvander den (mock-mejl, kund_lankar, ev. ovriga).
- Standardvardet for OUTPUT_DIR andras INTE (sa att produktionens sokvagar och gallra_cron pa servern fortsatter fungera); det far kunna overstyras med miljovariabeln OUTPUT_DIR.
- Kunddata som redan ligger i output/ flyttas inte. Skriv i rapporten vilka befintliga lokala filer som nu ligger 'fel' (bara lista).
- Nytt test tests/test_output_dir_560.py: mock-mejl och kund_lankar hamnar under config.OUTPUT_DIR (tmp_path via miljovariabel); kallkodssparr: ingen ny hardkodad 'output' utanfor config i startklart/.

## AJA — DB_POOL_TIMEOUT
- Poolens timeout las fran miljovariabeln DB_POOL_TIMEOUT, standard 30 (sekunder). Ogiltigt varde: standard + loggrad.
- Test: standard 30, miljovariabel 45 ger 45, 'x' ger 30. Inget mot Neon utover SELECT.
- Lagg DB_POOL_TIMEOUT=30 i .env.example (inte .env).

## AJB — tester och avslut
- Kor nya testerna + testfiler som ror mejl, kund_lankar, config, db, gallra/spegla/granska (KUNDFLODE=1 MEJL_TRANSPORT=mock dar server behovs, vack_neon.py forst; tests/test_mejl*.py inte med KUNDFLODE=1 i pytest-miljon). HELA SVITEN KORS INTE.
- Commit och push pa main. Rapport output/korningar/560/rapport.md. Under Forslag: vad som maste goras pa VPS vid deploy (miljovariabler, volym), utan att gora det.
