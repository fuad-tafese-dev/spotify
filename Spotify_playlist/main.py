import spotipy
from spotipy.oauth2 import SpotifyOAuth

SPOTIPY_CLIENT_ID = 'e1aca4b4d905416aa463310b2b9f357a'
SPOTIPY_CLIENT_SECRET = 'd070f981da47485bb5505b22acfeb38d'
SPOTIPY_REDIRECT_URI = 'http://127.0.0.1:8888/callback'


# Authenticate
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=SPOTIPY_CLIENT_ID,
        client_secret=SPOTIPY_CLIENT_SECRET,
        redirect_uri=SPOTIPY_REDIRECT_URI,
        scope='playlist-modify-private playlist-modify-public'
    )
)

# Get current user's ID
user_id = sp.current_user()['id']




def search_song(title, artist=None):
    query = f"track:{title}"
    if artist:
        query += f" artist:{artist}"
    results = sp.search(q=query, type='track', limit=1)
    if results['tracks']['items']:
        return results['tracks']['items'][0]['uri']  # Spotify URI
    return None

# Example: Search for "Not Like Us" by Kendrick Lamar
song_uri = search_song("Not Like Us")
print(song_uri)  # Output: spotify:track:6t...

playlist_name = "Billboard Hot 100 (2024-07-20)"
playlist = sp.user_playlist_create(
    user=user_id,
    name=playlist_name,
    public=True,  # Set to True if public
    description="Top songs from Billboard Hot 100"
)
playlist_id = playlist['id']
print(f"Playlist created: {playlist['external_urls']['spotify']}")

# List of song URIs (from Step 4)
with open("../song_list.txt") as file:
    song_list = file.readlines()

list_of_song = [song.strip() for song in song_list]
song_uris = [search_song(song) for song in list_of_song]
    # search_song("Not Like Us", "Kendrick Lamar"),
    # search_song("Too Sweet", "Hozier"),
    # Add more songs...


# Filter out None values (failed searches)
song_uris = [uri for uri in song_uris if uri]

print(song_uris)
# Add to playlist
sp.playlist_add_items(playlist_id, song_uris)
print(f"Added {len(song_uris)} songs to playlist!")