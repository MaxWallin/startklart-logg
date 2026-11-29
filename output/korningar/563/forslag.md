Spec AJO sager "475 far ga gron pa andra forsoket, redovisa". I denna korning gick 475 gron pa forsta forsoket med env MEJL_TRANSPORT=mock pa pytest-processen. Inget andra forsok behovdes.
Overvag att i deploy 561c forst kora ren svit via scripts/svit.sh for att verifiera att AJM-andringen tar effekt (svit.sh satter nu MEJL_TRANSPORT=mock och misslyckas snabbt om miljon har rest/smtp).
