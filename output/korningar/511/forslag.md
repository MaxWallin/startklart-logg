Neon-oatkomligheten slog ut test_robots_cors_488.py setup. Felet ar transient (natverk), inte en kodregression i 510. Forslag till Max: kor om sviten nar natet mot Neon ar stabilt; gar sviten gront enligt STOPP-reglerna, be om nytt deploy-godkannande (B-511b) och gor om session 511.
test_etiketter_overlapp_362 fortsatter vara instabil — undantaget tillater omkorning 2 ganger, men ABG rule (1) slog over.
test_bild_laddas_inom_5s playwright-timeout ar aterkommande; eventuellt hoj timeout eller stabilisera testet i en egen session.
