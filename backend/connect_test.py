import traceback, os
from dotenv import load_dotenv
from pathlib import Path
from pymongo import MongoClient

load_dotenv(Path(__file__).parent / '.env')
try:
    uri = os.environ.get('MONGO_URL')
    print('Using MONGO_URL from .env (masked)')
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    print('Attempting server_info()...')
    print(client.server_info())
except Exception:
    traceback.print_exc()
