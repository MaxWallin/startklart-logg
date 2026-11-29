#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Startsida-screenshot for PI extra #3.'''
import os
import time
from playwright.sync_api import sync_playwright

UT = 'output/e2e_prod_249/extra'
os.makedirs(UT, exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch(channel='chrome', headless=True)
    ctx = br.new_context(viewport={'width': 1280, 'height': 900})
    page = ctx.new_page()
    page.goto('https://startklart.ai/', wait_until='domcontentloaded')
    page.wait_for_selector('#pilot-grid .pilot-card', state='visible',
                           timeout=30000)
    time.sleep(0.6)
    page.screenshot(path=os.path.join(UT, 'startsida.png'), full_page=True)
    # Fanga text pa riv/eld-korten
    riv = page.evaluate(
        "(function(){var c=document.querySelector("
        "'[data-pilot-id=\"rivning\"]');"
        "return c?c.textContent.trim():null;})()")
    eld = page.evaluate(
        "(function(){var c=document.querySelector("
        "'[data-pilot-id=\"eldstad\"]');"
        "return c?c.textContent.trim():null;})()")
    print('RIVNING:', riv)
    print('ELDSTAD:', eld)
    br.close()
