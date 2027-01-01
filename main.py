from fastapi import FastAPI, HTTPException, Query
import yt_dlp

app = FastAPI(title="DKMFullHD Tools API")


@app.get("/")
def health_check():
    return {"status": "ok", "service": "DKMFullHD Tools"}


@app.get("/download")
def get_video_info(url: str = Query(..., description="Video URL to extract")):
    ydl_opts = {
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "quiet": True,
        "no_warnings": True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "title": info.get("title"),
                "duration": info.get("duration"),
                "ext": info.get("ext"),
                "download_url": info.get("url"),
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
