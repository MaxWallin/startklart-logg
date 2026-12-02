# Session 727 - Efterkontroll deploy 726b i produktion: (a)-(bg) som 701 BHL. Bara requests. Inga mejl, ingen kodandring, ingen deploy, inga kommandon mot servern.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKE, exakt den och ingen annan.

## Bakgrund
726b deployade 422daa2 (VPS 589e824 docs). Env-kontrollen OK (KUNDFLODE=1, MEJL_TRANSPORT=rest, hemligheterna finns), svit 4688/0, (bj) gjord. (a)-(bg) kordes INTE - mot specen. Den har sessionen gor bara (a)-(bg).

## BKE - (a)-(bg)
Som 701 BHL (a)-(bg) under output/e2e_prod_727/ (mall output/e2e_prod_701/), cacheversion 20261128a, samma resultat som 701 (kanda AVVIKELSE h/k/l/ac, AVVIKELSE-min). Undantag fran 701: ingen ssh-rad (ingen kontakt med servern utover HTTPS mot produktionens publika adress som mallen). Fillistor i output/e2e_prod_727/fillistor.json. Skillnad mot 701 som foljer av 720 (Broschyr/Prestandadeklaration/Produktinformation-bilagor, kundguidens rubrik 'Granska och klicka ...', kortare stegtexter) redovisas som FORVANTAD med fil och rad; annan skillnad = AVVIKELSE.
Nyckelord: SAMLAT.
