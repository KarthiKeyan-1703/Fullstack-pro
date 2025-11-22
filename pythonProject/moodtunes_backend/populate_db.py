# populate_db.py
import os
import django
from pymongo import MongoClient
from werkzeug.security import generate_password_hash # If you want to add a default user

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moodtunes_backend.settings')
django.setup()

from django.conf import settings

def get_db():
    client = MongoClient(settings.MONGO_CONNECTION_STRING)
    return client.sample # 'sample' is the database name

def populate_songs():
    db = get_db()
    songs_collection = db.songs

    # Clear existing songs for a fresh start (optional)
    songs_collection.delete_many({})
    print("Cleared existing songs.")

    songs_data = [
        # Happy
        {'title': 'Walking on Sunshine', 'artist': 'Katrina & The Waves', 'mood': ['happy', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3'},
        {'title': 'Happy', 'artist': 'Pharrell Williams', 'mood': ['happy', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3'},
        {'title': 'Good Day Sunshine', 'artist': 'The Beatles', 'mood': ['happy', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3'},
        {'title': 'Don\'t Stop Me Now', 'artist': 'Queen', 'mood': ['happy', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3'},
        {'title': 'Lovely Day', 'artist': 'Bill Withers', 'mood': ['happy', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3'},

        # Energetic
        {'title': 'Uptown Funk', 'artist': 'Mark Ronson ft. Bruno Mars', 'mood': ['energetic', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3'},
        {'title': 'Blinding Lights', 'artist': 'The Weeknd', 'mood': ['energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-7.mp3'},
        {'title': 'Eye of the Tiger', 'artist': 'Survivor', 'mood': ['energetic', 'focused'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-8.mp3'},
        {'title': 'Levels', 'artist': 'Avicii', 'mood': ['energetic', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-9.mp3'},
        {'title': 'Shake It Off', 'artist': 'Taylor Swift', 'mood': ['energetic', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-10.mp3'},
        {'title': 'Feel This Moment', 'artist': 'Pitbull ft. Christina Aguilera', 'mood': ['energetic', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-11.mp3'},

        # Relaxed
        {'title': 'Weightless', 'artist': 'Marconi Union', 'mood': ['relaxed', 'focused'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-12.mp3'},
        {'title': 'Contemplation', 'artist': 'Helios', 'mood': ['relaxed', 'sad'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-13.mp3'},
        {'title': 'Adagio for Strings', 'artist': 'Samuel Barber', 'mood': ['relaxed', 'sad'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-14.mp3'},
        {'title': 'Hoppípolla', 'artist': 'Sigur Rós', 'mood': ['relaxed', 'hopeful'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-15.mp3'},
        {'title': 'Clair de Lune', 'artist': 'Claude Debussy', 'mood': ['relaxed', 'romantic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-16.mp3'},
        {'title': 'Enya - Orinoco Flow', 'artist': 'Enya', 'mood': ['relaxed', 'hopeful'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-17.mp3'},

        # Sad
        {'title': 'Hallelujah', 'artist': 'Leonard Cohen', 'mood': ['sad', 'hopeful'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-18.mp3'},
        {'title': 'Someone Like You', 'artist': 'Adele', 'mood': ['sad', 'romantic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-19.mp3'},
        {'title': 'Fix You', 'artist': 'Coldplay', 'mood': ['sad', 'hopeful'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-20.mp3'},
        {'title': 'Tears in Heaven', 'artist': 'Eric Clapton', 'mood': ['sad'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-21.mp3'},
        {'title': 'Everybody Hurts', 'artist': 'R.E.M.', 'mood': ['sad'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-22.mp3'},

        # Romantic
        {'title': 'Can\'t Help Falling in Love', 'artist': 'Elvis Presley', 'mood': ['romantic', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-23.mp3'},
        {'title': 'Perfect', 'artist': 'Ed Sheeran', 'mood': ['romantic', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-24.mp3'},
        {'title': 'At Last', 'artist': 'Etta James', 'mood': ['romantic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-25.mp3'},
        {'title': 'Unchained Melody', 'artist': 'The Righteous Brothers', 'mood': ['romantic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-26.mp3'},
        {'title': 'Make You Feel My Love', 'artist': 'Adele', 'mood': ['romantic', 'sad'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-27.mp3'},

        # Focused
        {'title': 'Nuvole Bianche', 'artist': 'Ludovico Einaudi', 'mood': ['focused', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-28.mp3'},
        {'title': 'Experience', 'artist': 'Ludovico Einaudi', 'mood': ['focused', 'hopeful'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-29.mp3'},
        {'title': 'A Sky Full of Stars (Instrumental)', 'artist': 'Coldplay', 'mood': ['focused', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-30.mp3'},
        {'title': 'Gymnopédie No.1', 'artist': 'Erik Satie', 'mood': ['focused', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-31.mp3'},

        # Angry (often high-energy or cathartic)
        {'title': 'Killing in the Name', 'artist': 'Rage Against the Machine', 'mood': ['angry', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-32.mp3'},
        {'title': 'Smells Like Teen Spirit', 'artist': 'Nirvana', 'mood': ['angry', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-33.mp3'},
        {'title': 'Break Stuff', 'artist': 'Limp Bizkit', 'mood': ['angry', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-34.mp3'},
        {'title': 'Chop Suey!', 'artist': 'System Of A Down', 'mood': ['angry', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-35.mp3'},

        # Hopeful
        {'title': 'Here Comes the Sun', 'artist': 'The Beatles', 'mood': ['hopeful', 'happy'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-36.mp3'},
        {'title': 'Don\'t Stop Believin\'', 'artist': 'Journey', 'mood': ['hopeful', 'energetic'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-37.mp3'},
        {'title': 'Three Little Birds', 'artist': 'Bob Marley', 'mood': ['hopeful', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-38.mp3'},
        {'title': 'What a Wonderful World', 'artist': 'Louis Armstrong', 'mood': ['hopeful', 'relaxed'], 'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-39.mp3'},
    ]

    songs_collection.insert_many(songs_data)
    print(f"Inserted {len(songs_data)} songs into the 'songs' collection.")

def create_default_user():
    db = get_db()
    users_collection = db.users

    if not users_collection.find_one({'username': 'testuser'}):
        users_collection.insert_one({
            'username': 'testuser',
            'email': 'test@example.com',
            'password': generate_password_hash('password123')
        })
        print("Created default user: testuser/password123")
    else:
        print("Default user 'testuser' already exists.")

if __name__ == "__main__":
    populate_songs()
    create_default_user()
    print("Database population complete.")