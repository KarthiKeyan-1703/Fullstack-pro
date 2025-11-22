# core/utils.py

from pymongo import MongoClient
from django.conf import settings
from werkzeug.security import generate_password_hash, check_password_hash # For password hashing

# MongoDB Connection
def get_mongo_client():
    return MongoClient(settings.MONGO_CONNECTION_STRING)

def get_db():
    client = get_mongo_client()
    return client.sample # 'sample' is the database name from your connection string

# Password Hashing
def hash_password(password):
    return generate_password_hash(password)

def verify_password(hashed_password, password):
    return check_password_hash(hashed_password, password)