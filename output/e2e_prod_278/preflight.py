'''Preflight: provar att oppna example.com och startklart.ai via chrome.
Variant a: channel='chrome', args=['--no-proxy-server'], wait_until='domcontentloaded'.
Variant d: launch_persistent_context ny profil + --no-proxy-server.
TLS-verifiering stangs aldrig av.
'''
import sys
import tempfile
from playwright.sync_api import sync_playwright


def _variant_a(urler):
    rader = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, channel='chrome', args=['--no-proxy-server'])
        for url in urler:
            try:
                p = b.new_page()
                r = p.goto(url, wait_until='domcontentloaded', timeout=30000)
                rader.append(f'OK {url} status={r.status} titel={p.title()}')
                p.close()
            except Exception as e:
                rader.append(f'FEL {url} {e}')
        b.close()
    return rader


def _variant_d(urler):
    rader = []
    with sync_playwright() as pw:
        prof = tempfile.mkdtemp(prefix='pwprof_276_')
        ctx = pw.chromium.launch_persistent_context(prof, headless=True, channel='chrome', args=['--no-proxy-server'])
        for url in urler:
            try:
                p = ctx.new_page()
                r = p.goto(url, wait_until='domcontentloaded', timeout=30000)
                rader.append(f'OK {url} status={r.status} titel={p.title()}')
                p.close()
            except Exception as e:
                rader.append(f'FEL {url} {e}')
        ctx.close()
    return rader


if __name__ == '__main__':
    urler = ['https://example.com/', 'https://startklart.ai/']
    variant = sys.argv[1] if len(sys.argv) > 1 else 'a'
    if variant == 'a':
        rader = _variant_a(urler)
    else:
        rader = _variant_d(urler)
    for r in rader:
        print(r)
    for r in rader:
        if r.startswith('FEL'):
            sys.exit(1)
