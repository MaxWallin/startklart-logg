"""Sess 465: samma flode som bild_taby.py men mot 47d4623 (pre-463). Sparar till /tmp/sk_wt_465_out."""
import json
import os
import sys

sys.path.insert(0, '/Users/max/StartKlart/output/korningar/465')
import bild_taby
bild_taby.UT = '/tmp/sk_wt_465_out'
os.makedirs(bild_taby.UT, exist_ok=True)
bild_taby.main()
