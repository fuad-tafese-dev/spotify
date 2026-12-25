# Billboard to Spotify Playlist

This is a Python script I wrote to create a Spotify playlist from the Billboard Hot 100 chart of a specific date. You type a date like 2023-08-12, and the script builds a playlist with the top songs from that week. I thought it was a fun idea, like a time machine for music.

First, the script scrapes the Billboard Hot 100 page for that date using BeautifulSoup and collects the song titles. Then it logs in to Spotify using Spotipy with OAuth, searches for each song, and adds the ones it finds to a new private playlist. If a song is not on Spotify, it just skips it and prints a message.

The authentication part was the hardest for me. Getting the redirect URI and the token cache to work took several attempts. The script is in `Spotify_playlist/main.py`.

## How to run it

You need a Spotify developer account and your own app credentials. Install the packages first:

```
pip install requests beautifulsoup4 spotipy
```

Then set your own values for `CLIENT_ID`, `CLIENT_SECRET` and `REDIRECT_URI` in `Spotify_playlist/main.py`. Please don't commit your real secret to GitHub — I learned that the hard way and need to clean that up in this repo.

```
cd Spotify_playlist
python main.py
```

It will ask you for a date, open the browser for Spotify login the first time, and then create the playlist on your account.

Fuad Tafese — github.com/fuad-tafese-dev
