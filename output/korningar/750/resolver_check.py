# -*- coding: utf-8 -*-
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
from startklart.actions.resolver import resolve_legal_type
res = resolve_legal_type('eldstad', inom_detaljplan=True,
                          rokkanal_typ='invandig')
print(json.dumps({'legal_type': res['legal_type'],
                  'documents': res['documents'],
                  'optional_documents': res['optional_documents']},
                 ensure_ascii=False, indent=2))
