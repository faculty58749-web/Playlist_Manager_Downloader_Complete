PLAYLIST MANAGER DOWNLOADER - SETUP (HINGLISH)

IMPORTANT:
Is app ko sirf apne videos, public-domain videos, ya un videos ke liye use karein
jinke download ki permission aapke paas hai. YouTube ke Terms aur creator rights ka
dhyan rakhein. App restrictions, private videos, paid content, ya DRM ko bypass nahi karta.

REQUIREMENTS:
- Windows 10/11
- Python 3.12 (recommended)
- Internet connection
- MP4 merge ke liye FFmpeg recommended
- Kuch YouTube videos ke liye Deno JavaScript runtime required ho sakta hai.

DESKTOP APP:
1. Python 3.12 install karein.
2. Is folder mein run_desktop.bat double-click karein.
3. URL paste karein, Entire playlist ya Single video choose karein.
4. Quality choose karein, folder select karein, Start Download dabayein.

WEB APP (LOCAL):
1. run_web.bat double-click karein.
2. Browser mein Streamlit app khul jayega.
3. Download files app chalane wale computer/server par save hoti hain.
4. Streamlit download button se file apne PC par save karein.

WINDOWS EXE:
1. build_exe.bat run karein.
2. EXE dist\PlaylistManager.exe mein banegi.
3. EXE banane ke liye Python 3.12 aur internet chahiye.

YOUTUBE JAVASCRIPT RUNTIME ERROR:
Agar yt-dlp kahe "No supported JavaScript runtime found", Deno install karein:
https://deno.com/
Phir terminal band karke dobara kholein aur:
py -3.12 -m pip install -U "yt-dlp[default]"

FFMPEG:
Best video + audio ko MP4 mein merge karne ke liye FFmpeg install karein:
https://ffmpeg.org/download.html

TROUBLESHOOTING:
- "Expected to find project root" web app ko project folder se run na karne par aa sakta hai.
  run_web.bat use karein.
- "Requested format is not available": yt-dlp update karein; har video par har quality available nahi hoti.
- Private, age-restricted, members-only, unavailable videos download nahi honge.
- Public Web App par download files server par save hoti hain; personal/local use ke liye desktop app behtar hai.

FILES:
app.py                 Streamlit web app
desktop_app.py         Windows desktop app
requirements.txt       Web dependencies
requirements-desktop.txt Desktop dependencies
run_web.bat            Web app start
run_desktop.bat        Desktop app start
build_exe.bat          Windows EXE build
