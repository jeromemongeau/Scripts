import os
import sys
import math
import tempfile
from pathlib import Path

from dotenv import load_dotenv
from moviepy.editor import VideoFileClip, AudioFileClip
from openai import OpenAI

load_dotenv()

client = OpenAI()

WHISPER_MAX_SIZE_MB = 25
INPUT_FILE = "KG Talk.mkv"


def extract_audio(video_path: str, audio_path: str) -> None:
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path, codec="libmp3lame", bitrate="64k")
    video.close()


def split_audio_chunks(audio_path: str, max_size_mb: int = WHISPER_MAX_SIZE_MB) -> list[str]:
    file_size_mb = os.path.getsize(audio_path) / (1024 * 1024)
    if file_size_mb <= max_size_mb:
        return [audio_path]

    audio = AudioFileClip(audio_path)
    duration = audio.duration
    num_chunks = math.ceil(file_size_mb / max_size_mb)
    chunk_duration = duration / num_chunks

    chunk_paths = []
    for i in range(num_chunks):
        start = i * chunk_duration
        end = min((i + 1) * chunk_duration, duration)
        chunk_path = audio_path.replace(".mp3", f"_chunk{i}.mp3")
        sub = audio.subclip(start, end)
        sub.write_audiofile(chunk_path, codec="libmp3lame", bitrate="64k")
        chunk_paths.append(chunk_path)

    audio.close()
    return chunk_paths


def transcribe(audio_path: str) -> str:
    with open(audio_path, "rb") as f:
        response = client.audio.transcriptions.create(
            model="whisper-1",
            file=f,
            response_format="text",
        )
    return response


def main():
    video_path = INPUT_FILE
    if not os.path.exists(video_path):
        print(f"Fichier introuvable : {video_path}")
        sys.exit(1)

    stem = Path(video_path).stem
    output_txt = f"{stem}_transcription.txt"

    with tempfile.TemporaryDirectory() as tmp_dir:
        audio_path = os.path.join(tmp_dir, "audio.mp3")
        print(f"Extraction audio de {video_path}...")
        extract_audio(video_path, audio_path)

        size_mb = os.path.getsize(audio_path) / (1024 * 1024)
        print(f"Audio extrait : {size_mb:.1f} MB")

        chunks = split_audio_chunks(audio_path)
        print(f"Transcription en cours ({len(chunks)} segment(s))...")

        full_text = []
        for i, chunk in enumerate(chunks):
            print(f"  Segment {i + 1}/{len(chunks)}...")
            text = transcribe(chunk)
            full_text.append(text.strip())

    result = "\n\n".join(full_text)
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"\nTranscription sauvegardee dans : {output_txt}")
    print(f"Longueur : {len(result)} caracteres")


if __name__ == "__main__":
    main()
