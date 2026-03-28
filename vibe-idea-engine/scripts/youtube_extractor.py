#!/usr/bin/env python3
"""
Extrator de dados do YouTube - Vibe Idea Engine
Extrai metadados, transcrições e informações de vídeos de canais específicos.
Requer: pip install google-api-python-client youtube-transcript-api
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta

try:
    from googleapiclient.discovery import build
except ImportError:
    print("Erro: instale google-api-python-client → pip install google-api-python-client")
    sys.exit(1)

try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    print("Erro: instale youtube-transcript-api → pip install youtube-transcript-api")
    sys.exit(1)


def get_youtube_client(api_key: str):
    """Cria cliente da YouTube Data API v3."""
    return build("youtube", "v3", developerKey=api_key)


def get_channel_id(youtube, channel_input: str) -> str:
    """Resolve channel ID a partir de username, handle ou ID direto."""
    if channel_input.startswith("UC") and len(channel_input) == 24:
        return channel_input

    # Tenta por handle (@username)
    if channel_input.startswith("@"):
        response = youtube.search().list(
            part="snippet", q=channel_input, type="channel", maxResults=1
        ).execute()
        if response.get("items"):
            return response["items"][0]["snippet"]["channelId"]

    # Tenta por forUsername
    response = youtube.channels().list(
        part="id", forUsername=channel_input
    ).execute()
    if response.get("items"):
        return response["items"][0]["id"]

    # Busca genérica
    response = youtube.search().list(
        part="snippet", q=channel_input, type="channel", maxResults=1
    ).execute()
    if response.get("items"):
        return response["items"][0]["snippet"]["channelId"]

    raise ValueError(f"Canal não encontrado: {channel_input}")


def get_recent_videos(youtube, channel_id: str, max_results: int = 10, days_back: int = 30) -> list:
    """Busca vídeos recentes de um canal."""
    published_after = (datetime.utcnow() - timedelta(days=days_back)).isoformat() + "Z"

    response = youtube.search().list(
        part="snippet",
        channelId=channel_id,
        order="date",
        type="video",
        publishedAfter=published_after,
        maxResults=max_results,
    ).execute()

    videos = []
    for item in response.get("items", []):
        video_id = item["id"]["videoId"]
        snippet = item["snippet"]
        videos.append({
            "video_id": video_id,
            "title": snippet["title"],
            "description": snippet["description"],
            "published_at": snippet["publishedAt"],
            "channel_title": snippet["channelTitle"],
            "url": f"https://youtube.com/watch?v={video_id}",
        })

    return videos


def get_video_stats(youtube, video_ids: list) -> dict:
    """Busca estatísticas dos vídeos (views, likes, comments)."""
    if not video_ids:
        return {}

    response = youtube.videos().list(
        part="statistics,contentDetails",
        id=",".join(video_ids),
    ).execute()

    stats = {}
    for item in response.get("items", []):
        vid = item["id"]
        s = item.get("statistics", {})
        stats[vid] = {
            "views": int(s.get("viewCount", 0)),
            "likes": int(s.get("likeCount", 0)),
            "comments": int(s.get("commentCount", 0)),
            "duration": item.get("contentDetails", {}).get("duration", ""),
        }

    return stats


def get_transcript(video_id: str, languages: list = None) -> str:
    """Extrai transcrição do vídeo."""
    if languages is None:
        languages = ["pt", "pt-BR", "en"]

    try:
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=languages)
        return " ".join([t["text"] for t in transcript_list])
    except Exception as e:
        return f"[Transcrição indisponível: {e}]"


def extract_channel_data(api_key: str, channel: str, max_videos: int = 10,
                         days_back: int = 30, include_transcript: bool = True) -> list:
    """Pipeline completo: extrai vídeos + stats + transcrições de um canal."""
    youtube = get_youtube_client(api_key)
    channel_id = get_channel_id(youtube, channel)
    videos = get_recent_videos(youtube, channel_id, max_videos, days_back)

    if not videos:
        print(f"Nenhum vídeo encontrado para o canal {channel} nos últimos {days_back} dias.")
        return []

    # Busca stats
    video_ids = [v["video_id"] for v in videos]
    stats = get_video_stats(youtube, video_ids)

    # Enriquece com stats e transcrições
    for video in videos:
        vid = video["video_id"]
        video["stats"] = stats.get(vid, {})
        if include_transcript:
            print(f"  Extraindo transcrição: {video['title'][:50]}...")
            video["transcript"] = get_transcript(vid)
        video["extracted_at"] = datetime.utcnow().isoformat()

    return videos


def main():
    parser = argparse.ArgumentParser(description="Extrator de dados do YouTube - Vibe Idea Engine")
    parser.add_argument("channel", help="Canal do YouTube (ID, @handle ou username)")
    parser.add_argument("--max-videos", type=int, default=10, help="Máximo de vídeos (padrão: 10)")
    parser.add_argument("--days-back", type=int, default=30, help="Dias retroativos (padrão: 30)")
    parser.add_argument("--no-transcript", action="store_true", help="Não extrair transcrições")
    parser.add_argument("--output", "-o", default=None, help="Arquivo de saída JSON")
    parser.add_argument("--api-key", default=None, help="YouTube API key (ou use YOUTUBE_API_KEY env)")

    args = parser.parse_args()
    api_key = args.api_key or os.environ.get("YOUTUBE_API_KEY")

    if not api_key:
        print("Erro: forneça --api-key ou defina YOUTUBE_API_KEY no ambiente.")
        sys.exit(1)

    print(f"Extraindo vídeos de: {args.channel}")
    videos = extract_channel_data(
        api_key=api_key,
        channel=args.channel,
        max_videos=args.max_videos,
        days_back=args.days_back,
        include_transcript=not args.no_transcript,
    )

    output = args.output or f"youtube_{args.channel.replace('@', '')}_{datetime.now().strftime('%Y%m%d')}.json"
    with open(output, "w", encoding="utf-8") as f:
        json.dump(videos, f, ensure_ascii=False, indent=2)

    print(f"\n✓ {len(videos)} vídeos extraídos → {output}")


if __name__ == "__main__":
    main()
