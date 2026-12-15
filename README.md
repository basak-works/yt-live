# yt-live 📺

![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)

Loop-stream a portrait video to YouTube Live using **GitHub Actions + FFmpeg** —
no server, no always-on machine. A scheduled workflow re-encodes `video.mp4`
and pushes it to YouTube's RTMP ingest in a loop.

## How it works

1. `.github/workflows/stream.yml` runs on GitHub Actions.
2. FFmpeg reads `video.mp4`, loops it, and streams to YouTube Live over RTMP.
3. The YouTube stream key is read from a repository **secret** — it is never
   committed to the repo.

## Setup

1. Fork/clone this repo and replace `video.mp4` with your own portrait video.
2. In your repo, go to **Settings → Secrets and variables → Actions** and add:
   - `YOUTUBE_STREAM_KEY` — your YouTube Live stream key
3. Run the workflow from the **Actions** tab (or wait for its schedule).

## ⚠️ Important notes

- **Never commit your stream key.** If it leaks, reset it in YouTube Studio
  immediately — anyone with the key can stream to your channel.
- GitHub Actions minutes and YouTube's live-streaming policies apply; check
  both before running long streams.
- Only stream content you own or have the rights to broadcast.

## License

Personal project — all rights reserved unless stated otherwise.
