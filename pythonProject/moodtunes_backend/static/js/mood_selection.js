// static/js/mood_selection.js

document.addEventListener('DOMContentLoaded', function() {
    const moodCards = document.querySelectorAll('.mood-card');
    const playlistContainer = document.getElementById('playlist-container');
    const songList = document.getElementById('song-list');
    const audioPlayer = document.getElementById('audio-player-element');
    const nowPlayingTitle = document.getElementById('now-playing-title');
    const nowPlayingArtist = document.getElementById('now-playing-artist');
    const currentMoodDisplay = document.getElementById('current-mood-display');
    const backToMoodsBottomBtn = document.getElementById('back-to-moods-bottom'); // Renamed for clarity
    const backToMoodsTopBtn = document.getElementById('back-to-moods-top');       // New top button
    const moodGrid = document.querySelector('.mood-grid');

    let currentPlaylist = [];
    let currentSongIndex = 0;

    moodCards.forEach(card => {
        card.addEventListener('click', function() {
            const mood = this.dataset.mood;
            fetchSongsByMood(mood);
        });
    });

    // Function to reset player and show mood grid
    function showMoodGrid() {
        playlistContainer.style.display = 'none';
        moodGrid.style.display = 'grid'; // Show mood cards again
        backToMoodsTopBtn.style.display = 'none'; // Hide the top back button

        audioPlayer.pause();
        audioPlayer.src = ''; // Clear audio source
        nowPlayingTitle.textContent = '';
        nowPlayingArtist.textContent = '';
    }

    // Event listener for the bottom button (existing)
    backToMoodsBottomBtn.addEventListener('click', showMoodGrid);

    // Event listener for the new top button
    backToMoodsTopBtn.addEventListener('click', showMoodGrid);


    audioPlayer.addEventListener('ended', () => {
        currentSongIndex++;
        if (currentSongIndex < currentPlaylist.length) {
            playSong(currentPlaylist[currentSongIndex]);
        } else {
            alert('End of playlist!');
            audioPlayer.pause();
            // Optional: showMoodGrid() here if you want to go back to mood selection automatically
        }
    });

    function fetchSongsByMood(mood) {
        fetch('/get-songs/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ mood: mood })
        })
        .then(response => response.json())
        .then(data => {
            if (data.songs && data.songs.length > 0) {
                currentPlaylist = data.songs;
                currentSongIndex = 0;
                displayPlaylist(data.songs, mood);
                playSong(currentPlaylist[currentSongIndex]);
            } else {
                alert('No songs found for this mood.');
                showMoodGrid(); // Go back to mood grid if no songs found
            }
        })
        .catch(error => {
            console.error('Error fetching songs:', error);
            alert('Failed to load songs. Please try again.');
            showMoodGrid(); // Go back to mood grid on error
        });
    }

    function displayPlaylist(songs, mood) {
        songList.innerHTML = '';
        currentMoodDisplay.textContent = mood.charAt(0).toUpperCase() + mood.slice(1);

        songs.forEach((song, index) => {
            const listItem = document.createElement('li');
            listItem.innerHTML = `
                <span>${song.title} - ${song.artist}</span>
                <button class="play-button" data-index="${index}">Play</button>
            `;
            songList.appendChild(listItem);
        });

        document.querySelectorAll('.play-button').forEach(button => {
            button.addEventListener('click', function() {
                const index = parseInt(this.dataset.index);
                currentSongIndex = index;
                playSong(currentPlaylist[currentSongIndex]);
            });
        });

        moodGrid.style.display = 'none';
        playlistContainer.style.display = 'block';
        backToMoodsTopBtn.style.display = 'inline-block'; // Show the top back button
    }

    function playSong(song) {
        audioPlayer.src = song.audio_url;
        nowPlayingTitle.textContent = song.title;
        nowPlayingArtist.textContent = song.artist;
        audioPlayer.play();
    }
});