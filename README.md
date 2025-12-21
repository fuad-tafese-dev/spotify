# 🎵 Billboard Hot 100 → Spotify Playlist Creator

An automated Python application that scrapes the latest Billboard Hot 100 chart and creates a corresponding playlist on Spotify. This project demonstrates web scraping, API integration, and automation using Python.

## ✨ Features
- **Automated Chart Scraping**: Extracts song titles from Billboard's Hot 100 chart
- **Spotify Integration**: Automatically creates playlists on your Spotify account
- **Intelligent Song Matching**: Searches Spotify for exact song matches
- **Error Handling**: Gracefully handles missing songs and API failures
- **Customizable**: Easily modify chart dates or add filtering logic

## 📋 Prerequisites
- Python 3.7+
- Spotify Developer Account
- Billboard Chart Access

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/fuad-tafese-dev/billboard-spotify-playlist.git
cd billboard-spotify-playlist
2. Install Dependencies
bash
pip install -r requirements.txt
3. Set Up Spotify API Credentials
Go to Spotify Developer Dashboard

Create a new application

Copy your Client ID and Client Secret

Add http://127.0.0.1:8888/callback as a Redirect URI

4. Configure Environment Variables
Create a .env file:

bash
SPOTIPY_CLIENT_ID='your_client_id_here'
SPOTIPY_CLIENT_SECRET='your_client_secret_here'
SPOTIPY_REDIRECT_URI='http://127.0.0.1:8888/callback'
5. Run the Application
bash
python main.py
🏗️ Project Structure
text
billboard-spotify-playlist/
├── scraper.py           # Billboard chart scraping functionality
├── spotify_client.py    # Spotify API integration
├── main.py             # Main application logic
├── song_list.txt       # Temporary storage for scraped songs
├── requirements.txt    # Python dependencies
└── README.md
🧩 Core Components
1. Web Scraper (scraper.py)
Extracts song titles from Billboard's Hot 100 chart using BeautifulSoup:

python
def scrape_billboard_chart(date="2024-07-20"):
    """Scrapes Billboard Hot 100 chart for a specific date"""
    url = f"https://www.billboard.com/charts/hot-100/{date}/"
    # ... scraping logic
    return song_titles
2. Spotify Client (spotify_client.py)
Handles authentication and playlist management via Spotipy:

python
class SpotifyClient:
    def __init__(self, client_id, client_secret, redirect_uri):
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(...))
    
    def search_song(self, title, artist=None):
        """Search for a song on Spotify and return its URI"""
    
    def create_playlist(self, name, description="", public=True):
        """Create a new Spotify playlist"""
3. Main Application (main.py)
Orchestrates the entire workflow:

python
# 1. Scrape Billboard chart
songs = scrape_billboard_chart("2024-07-20")

# 2. Search for songs on Spotify
spotify_uris = [search_song(song) for song in songs]

# 3. Create playlist and add songs
playlist = create_playlist("Billboard Hot 100 (2024-07-20)")
add_songs_to_playlist(playlist['id'], spotify_uris)
🔧 Configuration Options
Customize Chart Date
Modify the date in main.py:

python
# For any Billboard chart date
date = "2024-01-01"  # YYYY-MM-DD format
songs = scrape_billboard_chart(date)
Playlist Settings
python
playlist = sp.user_playlist_create(
    user=user_id,
    name="Custom Playlist Name",
    public=False,  # Private playlist
    description="My custom description"
)
🚨 Security Notes
⚠️ Important: Never commit API credentials to version control!

Remove hardcoded credentials from the source code

Use environment variables or a configuration file

Add .env to your .gitignore file

Consider using a secrets management service for production

🐛 Troubleshooting
Common Issues & Solutions
Issue	Solution
Authentication errors	Verify redirect URI in Spotify Dashboard
"Invalid scope" error	Check SpotifyOAuth scope parameter
Song search failures	Try adding artist name for better matching
Rate limiting	Add delays between API calls
Debug Mode
Enable debug logging:

python
import spotipy.util as util
util.prompt_for_user_token(..., show_dialog=True)
📈 Extending the Project
Potential Enhancements
Add artist filtering: Include/exclude specific artists

Multi-platform support: Support for Apple Music, YouTube Music

Historical charts: Create playlists for past chart dates

Genre filtering: Filter songs by genre before adding to playlist

GUI interface: Build a simple web or desktop interface

Example: Add Artist Filtering
python
def filter_by_artist(songs, artists_to_include):
    """Filter songs by specific artists"""
    return [song for song in songs if any(artist in song for artist in artists_to_include)]
🧪 Testing
Run basic tests:

bash
# Test scraper
python -c "import scraper; print(scraper.scrape_billboard_chart('2024-07-20')[:5])"

# Test Spotify client (requires credentials)
python -c "from spotify_client import SpotifyClient; client = SpotifyClient(...); print(client.search_song('Blinding Lights'))"
👤 Author
Fuad Tafese

GitHub: @fuad-tafese-dev

Portfolio: [Your Portfolio Link]

LinkedIn: [Your LinkedIn Profile]

📄 License
This project is for educational purposes. Billboard data is property of Billboard Media, LLC. Spotify API usage must comply with Spotify's Developer Terms.

Music + Code = 🎶💻

text

## **Critical Security Update Required**

**⚠️ IMMEDIATE ACTION NEEDED**: Your code currently contains **exposed Spotify API credentials**:
```python
SPOTIPY_CLIENT_ID = 'e1aca4b4d905416aa463310b2b9f357a'  # EXPOSED!
SPOTIPY_CLIENT_SECRET = 'd070f981da47485bb5505b22acfeb38d'  # EXPOSED!
You must:

Immediately revoke these credentials in your Spotify Developer Dashboard

Generate new credentials

Never hardcode credentials in source code

Use environment variables as shown in the README

Additional Recommendations:
Create requirements.txt:

txt
spotipy>=2.23.0
beautifulsoup4>=4.12.0
requests>=2.31.0
python-dotenv>=1.0.0
Add .gitignore:

gitignore
# Environment variables
.env
.env.local

# Spotify credentials
*credentials*
*secret*

# Python
__pycache__/
*.py[cod]
*$py.class
Consider adding error handling:

python
try:
    song_uri = search_song(song)
    if song_uri:
        song_uris.append(song_uri)
    else:
        print(f"Could not find: {song}")
except Exception as e:
    print(f"Error searching for {song}: {e}")
