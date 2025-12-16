import psycopg
from dotenv import load_dotenv
import os
import sys

# Force reload of .env
load_dotenv(override=True)

url = os.environ.get('DATABASE_URL')
print(f"Testing URL: {url}")

try:
    conn = psycopg.connect(url)
    print("✅ Success!")
    conn.close()
except Exception as e:
    print(f"❌ Connection Failed: {e}")
