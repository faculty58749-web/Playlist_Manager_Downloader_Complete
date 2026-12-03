import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading
import yt_dlp

class PlaylistDownloader:
    def __init__(self, root):
        self.root = root
        root.title("Playlist Manager Downloader")
        root.geometry("620x390")
        root.minsize(560, 350)

        ttk.Label(root, text="YouTube Playlist Manager", font=("Segoe UI", 18, "bold")).pack(pady=(18, 8))
        ttk.Label(root, text="Use only for videos you own or are authorized to download.").pack(pady=(0, 12))

        frame = ttk.Frame(root, padding=12)
        frame.pack(fill="x")
        ttk.Label(frame, text="Video / Playlist URL").pack(anchor="w")
        self.url = tk.StringVar()
        ttk.Entry(frame, textvariable=self.url, width=75).pack(fill="x", pady=6)

        row = ttk.Frame(frame)
        row.pack(fill="x", pady=5)
        ttk.Label(row, text="Download:").pack(side="left")
        self.mode = tk.StringVar(value="playlist")
        ttk.Radiobutton(row, text="Entire playlist", variable=self.mode, value="playlist").pack(side="left", padx=8)
        ttk.Radiobutton(row, text="Single video", variable=self.mode, value="single").pack(side="left", padx=8)

        ttk.Label(row, text="Quality:").pack(side="left", padx=(15, 4))
        self.quality = tk.StringVar(value="Best available")
        ttk.Combobox(row, textvariable=self.quality, values=["Best available", "1080p", "720p", "480p"], state="readonly", width=16).pack(side="left")

        self.folder = tk.StringVar(value=str(Path.home() / "Downloads" / "PlaylistManager"))
        ttk.Label(frame, text="Save location").pack(anchor="w", pady=(8, 0))
        folderrow = ttk.Frame(frame)
        folderrow.pack(fill="x", pady=5)
        ttk.Entry(folderrow, textvariable=self.folder).pack(side="left", fill="x", expand=True)
        ttk.Button(folderrow, text="Browse", command=self.choose_folder).pack(side="left", padx=6)

        self.progress = ttk.Progressbar(root, mode="determinate", maximum=100)
        self.progress.pack(fill="x", padx=24, pady=(12, 5))
        self.status = tk.StringVar(value="Ready")
        ttk.Label(root, textvariable=self.status).pack()
        self.start_btn = ttk.Button(root, text="Start Download", command=self.start)
        self.start_btn.pack(pady=14)

    def choose_folder(self):
        chosen = filedialog.askdirectory()
        if chosen:
            self.folder.set(chosen)

    def update_ui(self, text=None, pct=None):
        def apply():
            if text is not None:
                self.status.set(text)
            if pct is not None:
                self.progress["value"] = pct
        self.root.after(0, apply)

    def start(self):
        url = self.url.get().strip()
        if not url:
            messagebox.showwarning("Missing URL", "Please paste a YouTube video or playlist URL.")
            return
        self.start_btn.config(state="disabled")
        self.progress["value"] = 0
        threading.Thread(target=self.download, args=(url,), daemon=True).start()

    def download(self, url):
        try:
            outdir = Path(self.folder.get())
            outdir.mkdir(parents=True, exist_ok=True)
            height = {"1080p": 1080, "720p": 720, "480p": 480}.get(self.quality.get())
            fmt = f"bestvideo[height<={height}]+bestaudio/best[height<={height}]/best" if height else "bestvideo+bestaudio/best"

            def hook(data):
                if data.get("status") == "downloading":
                    total = data.get("total_bytes") or data.get("total_bytes_estimate")
                    if total:
                        pct = min(100, int(data.get("downloaded_bytes", 0) * 100 / total))
                        self.update_ui(f"Downloading... {pct}%", pct)
                elif data.get("status") == "finished":
                    self.update_ui("Merging audio/video...", 100)

            opts = {
                "format": fmt,
                "outtmpl": str(outdir / "%(playlist_title)s" / "%(title)s.%(ext)s") if self.mode.get() == "playlist" else str(outdir / "%(title)s.%(ext)s"),
                "noplaylist": self.mode.get() == "single",
                "continuedl": True,
                "windowsfilenames": True,
                "merge_output_format": "mp4",
                "progress_hooks": [hook],
                "quiet": True,
            }
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([url])
            self.update_ui(f"Finished. Files saved in: {outdir}", 100)
            self.root.after(0, lambda: messagebox.showinfo("Completed", f"Download process finished.\nSaved in:\n{outdir}"))
        except Exception as e:
            self.update_ui("Download failed.")
            self.root.after(0, lambda: messagebox.showerror("Download failed", str(e) + "\n\nTry updating yt-dlp and installing Deno if YouTube requires a JavaScript runtime."))
        finally:
            self.root.after(0, lambda: self.start_btn.config(state="normal"))

if __name__ == "__main__":
    root = tk.Tk()
    PlaylistDownloader(root)
    root.mainloop()
