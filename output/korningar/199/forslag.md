`scripts/e2e_prod.py` kan ta `--pdftotext py` eller falla tillbaka på `pypdf` när `pdftotext`/`poppler` saknas på macOS 13 — minskar manuella fallbacks i deploy-sessioner.
En post-deploy-helhetsmetrik (lista per kommun med fv_tid1_s + bytes situationsplan + fv_forsok) kan skrivas till `output/e2e_prod_<NNN>/sammanstallning.md` direkt av e2e_prod-skriptet.
`scripts/granska.py` kan lägga till en liten rubrik `Filtrerade poster` som listar grep/rg utan träff som filtrerades bort — gör filterbeteendet från session 194 explicit synligt.
