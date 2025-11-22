# core/views.py

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .utils import get_db, hash_password, verify_password
from django.contrib import messages # For displaying messages to the user
from django.contrib.auth import authenticate, login, logout # Django's built-in auth for session management


# --- Authentication Views ---

def signup_view(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')

        if not all([username, email, password]):
            messages.error(request, 'All fields are required.')
            return render(request, 'signup.html', {'form_data': data})

        db = get_db()
        users_collection = db.users

        if users_collection.find_one({'username': username}):
            messages.error(request, 'Username already exists.')
            return render(request, 'signup.html', {'form_data': data})
        if users_collection.find_one({'email': email}):
            messages.error(request, 'Email already registered.')
            return render(request, 'signup.html', {'form_data': data})

        hashed_password = hash_password(password)
        users_collection.insert_one({
            'username': username,
            'email': email,
            'password': hashed_password
        })
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login') # Redirect to login page after successful signup
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        if not all([username, password]):
            messages.error(request, 'Both username and password are required.')
            return render(request, 'login.html', {'form_data': data})

        db = get_db()
        users_collection = db.users
        user_data = users_collection.find_one({'username': username})

        if user_data and verify_password(user_data['password'], password):
            # Manually "log in" the user by storing username in session
            request.session['username'] = username
            messages.success(request, f'Welcome back, {username}!')
            return redirect('mood_selection')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'login.html', {'form_data': data})
    return render(request, 'login.html')

def logout_view(request):
    request.session.pop('username', None) # Remove username from session
    messages.info(request, 'You have been logged out.')
    return redirect('login') # Redirect to login page after logout

# Middleware to check if user is logged in
def login_required(view_func):
    def wrapper_func(request, *args, **kwargs):
        if 'username' not in request.session:
            messages.warning(request, 'Please log in to access this page.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper_func

# --- Main App Views ---

@login_required
def mood_selection_view(request):
    # This view displays the main page where users choose their mood.
    # We can pass some data to the template if needed, e.g., current_user
    current_username = request.session.get('username', 'Guest')
    return render(request, 'mood_selection.html', {'username': current_username})

@csrf_exempt # CSRF exemption for simplicity for now, consider proper CSRF token handling in production
@login_required
def get_songs_by_mood(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            mood = data.get('mood')
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

        if not mood:
            return JsonResponse({'error': 'Mood not provided'}, status=400)

        db = get_db()
        songs_collection = db.songs

        # Case-insensitive search for mood
        songs_cursor = songs_collection.find({'mood': {'$regex': mood, '$options': 'i'}}).limit(10)
        songs_list = []
        for song in songs_cursor:
            songs_list.append({
                'title': song['title'],
                'artist': song['artist'],
                'audio_url': song['audio_url']
            })
        return JsonResponse({'songs': songs_list})
    return JsonResponse({'error': 'Invalid request method'}, status=405)

# Home page - redirects based on login status
def home_view(request):
    if 'username' in request.session:
        return redirect('mood_selection')
    return redirect('login') # Or to a landing page if you want one before login/signup