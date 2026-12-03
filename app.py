import os
import threading
from pathlib import Path
import streamlit as st
import yt_dlp

DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="Playlist Manager", page_icon="▶️", layout="centered")
st.title("▶️ YouTube Playlist Manager")
st.caption("Download videos only when you own them or have permission to download them.")

url = st.text_input("YouTube video / playlist URL", placeholder="https://www.youtube.com/playlist?list=...")
mode = st.radio("Download type", ["Entire playlist", "Single video"], horizontal=True)
quality = st.selectbox("Video quality", ["Best available", "1080p", "720p", "480p"])
start = st.button("Start Download", type="primary", disabled=not bool(url.strip()))

if start:
    progress = st.progress(0)
    status = st.empty()
    results = st.empty()
    errors = []

    height = {"1080p": 1080, "720p": 720, "480p": 480}.get(quality)
    if height:
        fmt = f"bestvideo[height<={height}]+bestaudio/best[height<={height}]/best"
    else:
        fmt = "bestvideo+bestaudio/best"

    def hook(data):
        if data.get("status") == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate")
            done = data.get("downloaded_bytes", 0)
            if total:
                pct = min(100, int(done * 100 / total))
                progress.progress(pct)
                status.write(f"Downloading: {pct}%")
        elif data.get("status") == "finished":
            progress.progress(100)
            status.write("Download complete; processing file...")

    options = {
        "format": fmt,
        "outtmpl": str(DOWNLOAD_DIR / "%(playlist_title)s" / "%(title)s.%(ext)s") if mode == "Entire playlist" else str(DOWNLOAD_DIR / "%(title)s.%(ext)s"),
        "noplaylist": mode == "Single video",
        "ignoreerrors": False,
        "continuedl": True,
        "windowsfilenames": True,
        "merge_output_format": "mp4",
        "progress_hooks": [hook],
        "quiet": True,
        "no_warnings": False,
    }
    try:
        with st.spinner("Connecting to YouTube and downloading..."):
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(url.strip(), download=True)
        status.success("Download process finished.")
        st.success("Files saved in the downloads folder on the computer/server running this app.")
        found = [p for p in DOWNLOAD_DIR.rglob("*") if p.is_file()]
        if found:
            st.subheader("Downloaded files")
            for path in found[-30:]:
                st.write(f"📁 {path.relative_to(DOWNLOAD_DIR)}")
                with open(path, "rb") as f:
                    st.download_button(f"Save {path.name}", f, file_name=path.name, key=str(path))
    except Exception as e:
        st.error(f"Download failed: {e}")
        st.info("If YouTube asks for a JavaScript runtime, install Deno and update yt-dlp. Some videos may also be unavailable or restricted.")
