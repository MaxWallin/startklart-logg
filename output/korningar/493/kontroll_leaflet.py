#!/usr/bin/env python3
"""
Lokal kontroll session 493: simulerar MCP allowedOrigins med route-blockering.
Oppnar https://startklart.ai/ headless, blockerar alla origins som INTE finns i
config/playwright_mcp.json, kontrollerar att window.L ar definierat (Leaflet).
Inga klick, inga inloggningar, inga hemligheter skrivs ut.
"""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROT = Path(__file__).resolve().parents[3]
CONFIG = ROT / 'config' / 'playwright_mcp.json'

cfg = json.loads(CONFIG.read_text(encoding='utf-8'))
allowed = set(cfg['network']['allowedOrigins'])


def origin_of(url):
    p = urlparse(url)
    if not p.scheme or not p.netloc:
        return None
    return '%s://%s' % (p.scheme, p.netloc)


blockerade = []


def route_handler(route):
    url = route.request.url
    if url.startswith('data:') or url.startswith('about:'):
        route.continue_()
        return
    o = origin_of(url)
    if o in allowed:
        route.continue_()
    else:
        blockerade.append(o or url)
        route.abort()


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel='chrome')
    ctx = browser.new_context()
    page = ctx.new_page()
    page.route('**/*', route_handler)
    page.goto('https://startklart.ai/', wait_until='networkidle', timeout=30000)
    has_L = page.evaluate('typeof window.L !== "undefined"')
    browser.close()

print('window.L definierat:', has_L)
uniq_block = sorted(set(blockerade))
print('Antal blockerade requests:', len(blockerade))
print('Unika blockerade origins:', len(uniq_block))
for o in uniq_block:
    print('  blocked:', o)
sys.exit(0 if has_L else 1)
