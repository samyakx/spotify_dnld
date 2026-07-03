import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- FILL THESE IN ---
CLIENT_ID = ''
CLIENT_SECRET = ''
REDIRECT_URI = 'http://127.0.0.1:8888/callback'

# Setup permissions
scope = "user-library-read playlist-modify-public"
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID,
                                               client_secret=CLIENT_SECRET,
                                               redirect_uri=REDIRECT_URI,
                                               scope=scope))

print("Reading Liked Songs...")
liked_tracks = []
results = sp.current_user_saved_tracks()
while results:
    liked_tracks.extend([item['track']['uri'] for item in results['items']])
    if results['next']:
        results = sp.next(results)
    else:
        break




#&@%##*@



print(f"Found {len(liked_tracks)} songs. Creating playlist...")
user_id = sp.me()['id']
new_playlist = sp.user_playlist_create(user_id, "My Liked Songs Backup", public=True)

# Spotify limits adding 100 songs at a time
for i in range(0, len(liked_tracks), 100):
    sp.playlist_add_items(new_playlist['id'], liked_tracks[i:i+100])

print(f"Done! Playlist created. URL: {new_playlist['external_urls']['spotify']}")