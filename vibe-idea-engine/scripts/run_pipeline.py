#!/usr/bin/env python3
"""
Pipeline Completo - Vibe Idea Engine
Orquestra o fluxo: extração → processamento IA → sincronização Notion.
Roda como standalone ou via cron.
Requer: pip install google-api-python-client youtube-transcript-api tweepy anthropic notion-client
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Adiciona diretório de scripts ao path
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from youtube_extractor import extract_channel_data
from twitter_extractor import extract_twitter_data
from ai_processor import generate_ideas, generate_script, TONS_DE_VOZ
from notion_sync import sync_ideas_to_notion


def load_config(config_path: str = None) -> dict:
    """Carrega configuração do arquivo ou variáveis de ambiente."""
    config = {
        "youtube_api_key": os.environ.get("YOUTUBE_API_KEY", ""),
        "twitter_bearer_token": os.environ.get("TWITTER_BEARER_TOKEN", ""),
        "anthropic_api_key": os.environ.get("ANTHROPIC_API_KEY", ""),
        "notion_token": os.environ.get("NOTION_TOKEN", ""),
        "notion_database_id": os.environ.get("NOTION_DATABASE_ID", ""),
        "youtube_channels": [],
        "twitter_accounts": [],
        "tom_de_voz": "educativo",
        "num_ideias": 5,
        "youtube_max_videos": 10,
        "youtube_days_back": 30,
        "twitter_max_tweets": 20,
        "twitter_days_back": 7,
        "gerar_scripts": True,
        "duracao_script": "8-12 minutos",
        "output_dir": "./vibe-output",
    }

    if config_path and os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            file_config = json.load(f)
            config.update(file_config)

    return config


def run_pipeline(config: dict) -> dict:
    """Executa o pipeline completo."""
    results = {
        "timestamp": datetime.utcnow().isoformat(),
        "extractions": [],
        "ideas": [],
        "scripts": [],
        "notion_cards": [],
        "errors": [],
    }

    output_dir = Path(config["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    tom = config["tom_de_voz"]
    all_extracted_files = []

    # ─── ETAPA 1: Extração do YouTube ───
    for channel in config.get("youtube_channels", []):
        if not config.get("youtube_api_key"):
            results["errors"].append(f"YouTube API key não configurada. Pulando canal: {channel}")
            continue

        try:
            print(f"\n{'='*60}")
            print(f"📺 Extraindo YouTube: {channel}")
            print(f"{'='*60}")

            videos = extract_channel_data(
                api_key=config["youtube_api_key"],
                channel=channel,
                max_videos=config.get("youtube_max_videos", 10),
                days_back=config.get("youtube_days_back", 30),
            )

            if videos:
                filename = output_dir / f"youtube_{channel.replace('@', '')}_{datetime.now().strftime('%Y%m%d')}.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(videos, f, ensure_ascii=False, indent=2)
                all_extracted_files.append(str(filename))
                results["extractions"].append({"source": "youtube", "channel": channel, "count": len(videos), "file": str(filename)})
                print(f"✓ {len(videos)} vídeos extraídos")

        except Exception as e:
            error_msg = f"Erro ao extrair YouTube ({channel}): {e}"
            print(f"✗ {error_msg}")
            results["errors"].append(error_msg)

    # ─── ETAPA 2: Extração do Twitter ───
    for account in config.get("twitter_accounts", []):
        if not config.get("twitter_bearer_token"):
            results["errors"].append(f"Twitter Bearer Token não configurado. Pulando conta: {account}")
            continue

        try:
            print(f"\n{'='*60}")
            print(f"🐦 Extraindo Twitter: @{account.lstrip('@')}")
            print(f"{'='*60}")

            tweets = extract_twitter_data(
                bearer_token=config["twitter_bearer_token"],
                username=account,
                max_tweets=config.get("twitter_max_tweets", 20),
                days_back=config.get("twitter_days_back", 7),
            )

            if tweets:
                username = account.lstrip("@")
                filename = output_dir / f"twitter_{username}_{datetime.now().strftime('%Y%m%d')}.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(tweets, f, ensure_ascii=False, indent=2)
                all_extracted_files.append(str(filename))
                results["extractions"].append({"source": "twitter", "account": account, "count": len(tweets), "file": str(filename)})
                print(f"✓ {len(tweets)} tweets extraídos")

        except Exception as e:
            error_msg = f"Erro ao extrair Twitter ({account}): {e}"
            print(f"✗ {error_msg}")
            results["errors"].append(error_msg)

    # ─── ETAPA 3: Processamento com IA ───
    if not config.get("anthropic_api_key"):
        results["errors"].append("Anthropic API key não configurada. Pulando geração de ideias.")
    else:
        for extracted_file in all_extracted_files:
            try:
                print(f"\n{'='*60}")
                print(f"🤖 Gerando ideias: {Path(extracted_file).name}")
                print(f"{'='*60}")

                ideas_result = generate_ideas(
                    api_key=config["anthropic_api_key"],
                    input_file=extracted_file,
                    tom=tom,
                    num_ideias=config.get("num_ideias", 5),
                )

                ideas_filename = output_dir / f"ideias_{Path(extracted_file).stem}_{tom}.json"
                with open(ideas_filename, "w", encoding="utf-8") as f:
                    json.dump(ideas_result, f, ensure_ascii=False, indent=2)

                num_ideas = len(ideas_result.get("ideias", []))
                results["ideas"].append({"source_file": extracted_file, "count": num_ideas, "file": str(ideas_filename)})
                print(f"✓ {num_ideas} ideias geradas")

                # Gera scripts se configurado
                if config.get("gerar_scripts", True) and ideas_result.get("ideias"):
                    for i, ideia in enumerate(ideas_result["ideias"][:3]):  # Max 3 scripts por fonte
                        try:
                            titulo = ideia.get("titulo", ideia.get("title", f"ideia_{i}"))
                            print(f"  📝 Gerando script {i+1}: {titulo[:40]}...")

                            script = generate_script(
                                api_key=config["anthropic_api_key"],
                                ideia=ideia,
                                tom=tom,
                                duracao=config.get("duracao_script", "8-12 minutos"),
                            )

                            safe_title = "".join(c if c.isalnum() or c in "-_ " else "" for c in titulo)[:30]
                            script_filename = output_dir / f"script_{safe_title.strip()}_{tom}.md"
                            with open(script_filename, "w", encoding="utf-8") as f:
                                f.write(script)

                            results["scripts"].append({"titulo": titulo, "file": str(script_filename)})

                        except Exception as e:
                            results["errors"].append(f"Erro ao gerar script ({titulo}): {e}")

            except Exception as e:
                error_msg = f"Erro ao processar com IA ({extracted_file}): {e}"
                print(f"✗ {error_msg}")
                results["errors"].append(error_msg)

    # ─── ETAPA 4: Sincronização com Notion ───
    if not config.get("notion_token") or not config.get("notion_database_id"):
        results["errors"].append("Notion não configurado. Pulando sincronização.")
    else:
        for idea_entry in results["ideas"]:
            try:
                print(f"\n{'='*60}")
                print(f"📋 Sincronizando com Notion: {Path(idea_entry['file']).name}")
                print(f"{'='*60}")

                pages = sync_ideas_to_notion(
                    notion_token=config["notion_token"],
                    database_id=config["notion_database_id"],
                    ideas_file=idea_entry["file"],
                )

                results["notion_cards"].extend(pages)
                print(f"✓ {len(pages)} cards criados no Notion")

            except Exception as e:
                error_msg = f"Erro ao sincronizar Notion: {e}"
                print(f"✗ {error_msg}")
                results["errors"].append(error_msg)

    # ─── Relatório Final ───
    report_file = output_dir / f"pipeline_report_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n{'='*60}")
    print(f"📊 RELATÓRIO FINAL")
    print(f"{'='*60}")
    print(f"  Fontes extraídas:  {len(results['extractions'])}")
    print(f"  Ideias geradas:    {sum(e['count'] for e in results['ideas'])}")
    print(f"  Scripts gerados:   {len(results['scripts'])}")
    print(f"  Cards no Notion:   {len(results['notion_cards'])}")
    print(f"  Erros:             {len(results['errors'])}")
    print(f"  Relatório:         {report_file}")

    return results


def main():
    parser = argparse.ArgumentParser(description="Pipeline Completo - Vibe Idea Engine")
    parser.add_argument("--config", "-c", default=None, help="Arquivo de configuração JSON")
    parser.add_argument("--tom", default=None, choices=TONS_DE_VOZ.keys(), help="Tom de voz")
    parser.add_argument("--youtube", nargs="*", default=None, help="Canais do YouTube")
    parser.add_argument("--twitter", nargs="*", default=None, help="Contas do Twitter")
    parser.add_argument("--num-ideias", type=int, default=None, help="Número de ideias por fonte")
    parser.add_argument("--no-scripts", action="store_true", help="Não gerar scripts")
    parser.add_argument("--no-notion", action="store_true", help="Não sincronizar com Notion")
    parser.add_argument("--output-dir", default=None, help="Diretório de saída")

    args = parser.parse_args()
    config = load_config(args.config)

    # Override com argumentos CLI
    if args.tom:
        config["tom_de_voz"] = args.tom
    if args.youtube:
        config["youtube_channels"] = args.youtube
    if args.twitter:
        config["twitter_accounts"] = args.twitter
    if args.num_ideias:
        config["num_ideias"] = args.num_ideias
    if args.no_scripts:
        config["gerar_scripts"] = False
    if args.no_notion:
        config["notion_token"] = ""
        config["notion_database_id"] = ""
    if args.output_dir:
        config["output_dir"] = args.output_dir

    if not config.get("youtube_channels") and not config.get("twitter_accounts"):
        print("Erro: forneça ao menos um canal YouTube (--youtube) ou conta Twitter (--twitter).")
        sys.exit(1)

    run_pipeline(config)


if __name__ == "__main__":
    main()
