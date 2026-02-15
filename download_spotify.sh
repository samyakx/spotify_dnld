#!/bin/bash

PLAYLISTS=(
    "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM3M"
    "https://open.spotify.com/playlist/37i9dQZF1DX0XUsS3PPre7"
)

# Base directory where you want to save the music
BASE_DIR="$HOME/Music/SpotifyDownloads"

# --- Execution ---
mkdir -p "$BASE_DIR"
cd "$BASE_DIR" || exit

echo "Starting download of ${#PLAYLISTS[@]} playlists..."

for URL in "${PLAYLISTS[@]}"; do
    echo "------------------------------------------------"
    echo "Processing: $URL"
    
    
    
    spotdl "$URL" --output "{list-title}/{title} - {artist}.{output-ext}"
    
    echo "Finished processing playlist."
done

echo "------------------------------------------------"
echo "All downloads complete! Check your folder at: $BASE_DIR"