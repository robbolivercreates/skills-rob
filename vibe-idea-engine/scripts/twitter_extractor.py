#!/usr/bin/env python3
"""
Extrator de dados do Twitter/X - Vibe Idea Engine
Extrai tweets, threads e métricas de perfis específicos.
Requer: pip install tweepy
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta

try:
    import tweepy
except ImportError:
    print("Erro: instale tweepy → pip install tweepy")
    sys.exit(1)


def get_twitter_client(bearer_token: str) -> tweepy.Client:
    """Cria cliente da Twitter API v2."""
    return tweepy.Client(bearer_token=bearer_token)


def get_user_id(client: tweepy.Client, username: str) -> str:
    """Resolve user ID a partir do username."""
    username = username.lstrip("@")
    user = client.get_user(username=username)
    if user.data:
        return user.data.id
    raise ValueError(f"Usuário não encontrado: @{username}")


def get_recent_tweets(client: tweepy.Client, username: str, max_results: int = 20,
                      days_back: int = 7) -> list:
    """Busca tweets recentes de um usuário."""
    user_id = get_user_id(client, username)
    start_time = datetime.utcnow() - timedelta(days=days_back)

    response = client.get_users_tweets(
        id=user_id,
        max_results=min(max_results, 100),
        start_time=start_time,
        tweet_fields=["created_at", "public_metrics", "conversation_id", "referenced_tweets"],
        expansions=["referenced_tweets.id"],
    )

    tweets = []
    if not response.data:
        return tweets

    for tweet in response.data:
        metrics = tweet.public_metrics or {}
        is_thread = False
        is_reply = False

        if tweet.referenced_tweets:
            for ref in tweet.referenced_tweets:
                if ref.type == "replied_to":
                    is_reply = True
                    # Thread = reply to own tweet
                    if tweet.conversation_id and str(tweet.author_id) == str(user_id):
                        is_thread = True

        tweets.append({
            "tweet_id": str(tweet.id),
            "text": tweet.text,
            "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
            "likes": metrics.get("like_count", 0),
            "retweets": metrics.get("retweet_count", 0),
            "replies": metrics.get("reply_count", 0),
            "impressions": metrics.get("impression_count", 0),
            "is_thread": is_thread,
            "is_reply": is_reply,
            "conversation_id": str(tweet.conversation_id) if tweet.conversation_id else None,
            "url": f"https://x.com/{username.lstrip('@')}/status/{tweet.id}",
        })

    return tweets


def get_thread_tweets(client: tweepy.Client, conversation_id: str, username: str) -> list:
    """Busca todos os tweets de uma thread."""
    username = username.lstrip("@")
    query = f"conversation_id:{conversation_id} from:{username}"

    response = client.search_recent_tweets(
        query=query,
        max_results=100,
        tweet_fields=["created_at", "public_metrics"],
    )

    if not response.data:
        return []

    thread = []
    for tweet in sorted(response.data, key=lambda t: t.created_at or datetime.min):
        thread.append({
            "tweet_id": str(tweet.id),
            "text": tweet.text,
            "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
        })

    return thread


def extract_twitter_data(bearer_token: str, username: str, max_tweets: int = 20,
                         days_back: int = 7, expand_threads: bool = True) -> list:
    """Pipeline completo: extrai tweets + threads de um perfil."""
    client = get_twitter_client(bearer_token)
    tweets = get_recent_tweets(client, username, max_tweets, days_back)

    if not tweets:
        print(f"Nenhum tweet encontrado para @{username.lstrip('@')} nos últimos {days_back} dias.")
        return []

    # Expande threads
    if expand_threads:
        thread_ids = set()
        for tweet in tweets:
            if tweet["is_thread"] and tweet["conversation_id"] not in thread_ids:
                thread_ids.add(tweet["conversation_id"])
                print(f"  Expandindo thread: {tweet['text'][:50]}...")
                tweet["thread"] = get_thread_tweets(client, tweet["conversation_id"], username)

    for tweet in tweets:
        tweet["extracted_at"] = datetime.utcnow().isoformat()

    return tweets


def main():
    parser = argparse.ArgumentParser(description="Extrator de dados do Twitter/X - Vibe Idea Engine")
    parser.add_argument("username", help="Username do Twitter (@usuario)")
    parser.add_argument("--max-tweets", type=int, default=20, help="Máximo de tweets (padrão: 20)")
    parser.add_argument("--days-back", type=int, default=7, help="Dias retroativos (padrão: 7)")
    parser.add_argument("--no-threads", action="store_true", help="Não expandir threads")
    parser.add_argument("--output", "-o", default=None, help="Arquivo de saída JSON")
    parser.add_argument("--bearer-token", default=None, help="Twitter Bearer Token (ou use TWITTER_BEARER_TOKEN env)")

    args = parser.parse_args()
    bearer_token = args.bearer_token or os.environ.get("TWITTER_BEARER_TOKEN")

    if not bearer_token:
        print("Erro: forneça --bearer-token ou defina TWITTER_BEARER_TOKEN no ambiente.")
        sys.exit(1)

    username = args.username.lstrip("@")
    print(f"Extraindo tweets de: @{username}")

    tweets = extract_twitter_data(
        bearer_token=bearer_token,
        username=username,
        max_tweets=args.max_tweets,
        days_back=args.days_back,
        expand_threads=not args.no_threads,
    )

    output = args.output or f"twitter_{username}_{datetime.now().strftime('%Y%m%d')}.json"
    with open(output, "w", encoding="utf-8") as f:
        json.dump(tweets, f, ensure_ascii=False, indent=2)

    print(f"\n✓ {len(tweets)} tweets extraídos → {output}")


if __name__ == "__main__":
    main()
