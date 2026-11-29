'''Hamtar DoP ur registret och verifierar sha256 mot zip-filens DoP.'''
import hashlib
import json
import os
import sys

sys.path.insert(0, '/Users/max/StartKlart')
os.chdir('/Users/max/StartKlart')

from startklart.config import NEON_DATABASE_URL
from startklart import storage
import psycopg

HAR = os.path.dirname(os.path.abspath(__file__))
PID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'

with open(os.path.join(HAR, 'dop_skorsten.pdf'), 'rb') as f:
    zip_dop = f.read()
sha_zip = hashlib.sha256(zip_dop).hexdigest()

with psycopg.connect(NEON_DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT sha256, storage_key FROM dokument "
            "WHERE produkt_id = %s AND doktyp = 'dop' "
            "ORDER BY upplagd DESC LIMIT 1",
            (PID,),
        )
        row = cur.fetchone()
print('registret sha256 =', row[0] if row else None)
print('zip     sha256 =', sha_zip)
print('lika         =', row and row[0] == sha_zip)

store = storage.get_storage()
data = store.get(row[1])
sha_store = hashlib.sha256(data).hexdigest()
print('storage sha256 =', sha_store)
