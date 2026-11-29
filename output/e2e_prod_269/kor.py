'''Omslag runt scripts/e2e_prod.py som startar Chrome med --no-proxy-server.
TLS-verifiering stangs aldrig av. Ingen funktion i e2e_prod.py andras.
'''
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
ROT = os.path.abspath(os.path.join(HAR, '..', '..'))
sys.path.insert(0, os.path.join(ROT, 'scripts'))

from playwright.sync_api import sync_playwright as _orig_spw

_FLAGGA = '--no-proxy-server'


class _PWWrap:
    def __init__(self, inner):
        self._inner = inner
        self._pw = None

    def __enter__(self):
        self._pw = self._inner.__enter__()
        orig_launch = self._pw.chromium.launch

        def nylaunch(**kwargs):
            args_lista = list(kwargs.get('args') or [])
            if _FLAGGA not in args_lista:
                args_lista.append(_FLAGGA)
            kwargs['args'] = args_lista
            return orig_launch(**kwargs)

        self._pw.chromium.launch = nylaunch
        return self._pw

    def __exit__(self, exc_type, exc, tb):
        return self._inner.__exit__(exc_type, exc, tb)


def _patched_spw():
    return _PWWrap(_orig_spw())


import e2e_prod
e2e_prod.sync_playwright = _patched_spw

if __name__ == '__main__':
    e2e_prod._kor(e2e_prod._parse_args())
