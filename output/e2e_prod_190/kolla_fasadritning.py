import os
import pypdf

base = 'output/e2e_prod_190'
for k in ['0160', '0188', '0115', '0117', '0162']:
    d = os.path.join(base, '_tmp', k)
    fil = [x for x in os.listdir(d) if 'Fasadritning' in x][0]
    r = pypdf.PdfReader(os.path.join(d, fil))
    t = r.pages[0].extract_text()
    rader = [rad for rad in t.splitlines() if 'kommun' in rad.lower()]
    print(k, fil, '|', (rader[0] if rader else '(ingen kommunrad)'))
