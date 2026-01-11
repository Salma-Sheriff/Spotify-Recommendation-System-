# pip install python-dotenv
# pip install requests

import spotipy
from spotipy.oauth2 import SpotifyOAuth, SpotifyOauthError

import os
import pickle

def get_top_tracks():
    

    client_id="c6787a3ad5be4689815d94b54c7df019"
    client_secret="655bdacd834c4d9eb78660cb2bde51f8"


    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri="http://127.0.0.1:8080/callback",
        scope="user-top-read",
        show_dialog=True   # <- forces re-login
    ))

    top_artists = []

    # Fetch top tracks
    results = sp.current_user_top_tracks(limit=10, time_range='medium_term')

    #print("Top 10 Tracks:")
    for idx, item in enumerate(results['items']):
        top_artists.append(item['artists'][0]['name'])
      #  print(f"{idx+1}. {item['name']} — {item['artists'][0]['name']}")

    top_artists.append("Eliza Rose")
    with open('top_artists.pkl', 'wb') as file:
        pickle.dump(top_artists, file)

    print(top_artists)