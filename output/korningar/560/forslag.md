**Pre-existing vakt-503 i mejltesterna.** 23 tester i `tests/test_mejl*.py`
och `tests/test_nedladdningslank_194.py` faller med 503 fran vakt-503
nar pytest-miljon saknar `MEJL_TRANSPORT`. Spec forbjod KUNDFLODE=1 i
pytest-miljon, men testerna behover `MEJL_TRANSPORT=mock` for att inte
trigga vakt-503. Forslag: monkey-patcha `MEJL_TRANSPORT='mock'` i varje
mejl-testfils fixture, eller satt `MEJL_TRANSPORT=mock` i
`tests/conftest.py:setdefault` (sa att vakten blir en permissiv
testvag utan att behova `KUNDFLODE=1`).
**Vid deploy av 560 pa VPS maste:**
Env `DB_POOL_TIMEOUT=30` laggas i `/opt/startklart-secrets/mejl.env`
(eller motsvarande env-fil som docker-compose laser). Utan env
anvands samma default 30, men explicit varde dokumenterar
anstandigheten.
Volym for `startklart/output/` (eller den `STARTKLART_OUTPUT_DIR`
som satts i env). Utan bestandig volym spricker `kund_lankar/`
vid container-recreate, precis som i dag med repo-rotens `output/`
(Kanda rester STATUS 29).
Om `MEJL_TRANSPORT=mock` ska kora i produktion (det ska det inte)
hamnar `.eml`-filerna nu under `/app/startklart/output/mock_mejl/`
i stallet for `/app/output/mock_mejl/`. VPS kor `MEJL_TRANSPORT=rest`
sa detta paverkar inte produktion.
**Lokal "fel" mapp:** 53 `.eml`-filer i `output/mock_mejl/` ligger kvar
(flyttas inte enligt spec). De kan gallras manuellt eller via
`scripts/gallra_lokalt.py --output-dir output/ --dagar 7`.
