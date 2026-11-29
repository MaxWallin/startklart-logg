import os
import pypdf

base = 'output/e2e_prod_190'
nycklar = ['eget BankID', 'Fakturamottagare', 'Medsökande', 'Efter startbeskedet']
for k in ['0160', '0188', '0115', '0117', '0162']:
    guide = os.path.join(base, k, 'kundguide.pdf')
    r = pypdf.PdfReader(guide)
    text = '\n'.join(p.extract_text() for p in r.pages)
    with open(os.path.join(base, k, 'guide_text.txt'), 'w') as fh:
        fh.write(text)
    traff = {n: (n in text) for n in nycklar}
    print(k, len(r.pages), 'sidor', '|', traff)
