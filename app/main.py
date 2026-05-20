from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
import shutil
import os
import subprocess
import uuid

app = FastAPI()

TEMP_DIR = "app/temp"

os.makedirs(TEMP_DIR, exist_ok=True)


@app.get("/")
async def root():
    return {"message": "WhatsApp GIF Bot Running"}


@app.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):

    # Validate file type
    if not file.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="Only video files allowed")

    # Generate unique filenames
    video_id = str(uuid.uuid4())

    input_path = f"{TEMP_DIR}/{video_id}.mp4"
    output_path = f"{TEMP_DIR}/{video_id}.gif"

    # Save uploaded file
    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # FFmpeg command
    command = [
        r"D:\whatsapp_gif_bot\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe",
        "-i", input_path,
        "-t", "6",
        "-vf", "fps=10,scale=480:-1:flags=lanczos",
        output_path
    ]

    # Run FFmpeg
    process = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Check conversion success
    if process.returncode != 0:
        raise HTTPException(status_code=500, detail="GIF conversion failed")

    # Return GIF
    return FileResponse(
        output_path,
        media_type="image/gif",
        filename="output.gif"
    )