Flytta `granska_kort.py`'s regexdetektion av "svitslutrader" så den inte missar
rader utan `passed` när bevakaren råkar logga endast `skipped`-utdata.
Lägg till test för `_tar_bort_assert` som verifierar att en Edit som strukturerar
om men behåller assert-radens exakta text släpps igenom.
Fundera på att lägga `STARTKLART_PORT`-stödet i `scripts/k.sh` också, så andra
skript som startar server kan använda samma mekanism utan att duplicera port-logik.
