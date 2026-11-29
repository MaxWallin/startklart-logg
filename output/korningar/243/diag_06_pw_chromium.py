import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from playwright.sync_api import sync_playwright

urls = ['https://example.com/', 'https://www.lantmateriet.se/']
with sync_playwright() as pw:
    try:
        br = pw.chromium.launch(headless=True)
    except Exception as e:
        print('LAUNCH_ERR', type(e).__name__, str(e)[:300])
        sys.exit(0)
    ctx = br.new_context()
    for u in urls:
        page = ctx.new_page()
        t0 = time.time()
        try:
            r = page.goto(u, wait_until='domcontentloaded', timeout=30000)
            dt = time.time() - t0
            print(u, 'OK', r.status if r else 'NONE', 'dt=%.2f' % dt)
        except Exception as e:
            dt = time.time() - t0
            print(u, 'ERR', type(e).__name__, str(e)[:200], 'dt=%.2f' % dt)
        page.close()
    br.close()
