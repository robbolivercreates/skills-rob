#!/usr/bin/env python3
"""
Sincronizador com Notion - Vibe Idea Engine
Cria cards automaticamente no Notion com ideias de conteúdo geradas.
Requer: pip install notion-client
"""

import argparse
import json
import os
import sys
from datetime import datetime

try:
    from notion_client import Client
except ImportError:
    print("Erro: instale notion-client → pip install notion-client")
    sys.exit(1)


# Mapeamento de tom de voz para emoji
TOM_EMOJI = {
    "educativo": "📚",
    "storytelling": "📖",
    "direto": "🎯",
    "provocativo": "🔥",
    "humoristico": "😂",
    "tecnico": "⚙️",
    "motivacional": "💪",
}

# Mapeamento de potencial para cor
POTENCIAL_COR = {
    "alto": "green",
    "médio": "yellow",
    "medio": "yellow",
    "baixo": "red",
}


def get_notion_client(token: str) -> Client:
    """Cria cliente do Notion."""
    return Client(auth=token)


def ensure_database_exists(notion: Client, parent_page_id: str, db_name: str = "Vibe Idea Engine") -> str:
    """Verifica se a database existe ou cria uma nova."""
    # Busca databases filhas da página
    children = notion.blocks.children.list(block_id=parent_page_id)

    for block in children.get("results", []):
        if block["type"] == "child_database" and block.get("child_database", {}).get("title") == db_name:
            return block["id"]

    # Cria nova database
    print(f"Criando database '{db_name}' no Notion...")
    db = notion.databases.create(
        parent={"type": "page_id", "page_id": parent_page_id},
        title=[{"type": "text", "text": {"content": db_name}}],
        properties={
            "Título": {"title": {}},
            "Status": {
                "select": {
                    "options": [
                        {"name": "Nova Ideia", "color": "blue"},
                        {"name": "Aprovada", "color": "green"},
                        {"name": "Em Produção", "color": "yellow"},
                        {"name": "Publicada", "color": "purple"},
                        {"name": "Descartada", "color": "red"},
                    ]
                }
            },
            "Tom de Voz": {
                "select": {
                    "options": [
                        {"name": "Educativo", "color": "blue"},
                        {"name": "Storytelling", "color": "purple"},
                        {"name": "Direto", "color": "gray"},
                        {"name": "Provocativo", "color": "red"},
                        {"name": "Humorístico", "color": "yellow"},
                        {"name": "Técnico", "color": "green"},
                        {"name": "Motivacional", "color": "orange"},
                    ]
                }
            },
            "Formato": {
                "select": {
                    "options": [
                        {"name": "Vídeo Longo", "color": "blue"},
                        {"name": "Short", "color": "purple"},
                        {"name": "Carrossel", "color": "yellow"},
                        {"name": "Thread", "color": "green"},
                        {"name": "Live", "color": "red"},
                        {"name": "Outro", "color": "gray"},
                    ]
                }
            },
            "Potencial": {
                "select": {
                    "options": [
                        {"name": "Alto", "color": "green"},
                        {"name": "Médio", "color": "yellow"},
                        {"name": "Baixo", "color": "red"},
                    ]
                }
            },
            "Fonte": {"url": {}},
            "Data": {"date": {}},
            "Tags": {"multi_select": {"options": []}},
        },
    )

    print(f"✓ Database criada: {db['id']}")
    return db["id"]


def create_idea_card(notion: Client, database_id: str, ideia: dict, tom: str,
                     fonte_url: str = None, script: str = None) -> str:
    """Cria um card no Notion para uma ideia."""
    titulo = ideia.get("titulo", ideia.get("title", "Sem título"))
    formato = ideia.get("formato", ideia.get("format", "Vídeo Longo"))
    angulo = ideia.get("angulo_unico", ideia.get("angle", ""))
    gancho = ideia.get("gancho", ideia.get("hook", ""))
    estrutura = ideia.get("estrutura", ideia.get("structure", []))
    cta = ideia.get("cta", "")
    potencial = ideia.get("potencial_engajamento", ideia.get("potencial", ideia.get("engagement", "médio")))

    # Normaliza potencial
    if isinstance(potencial, dict):
        potencial = potencial.get("nivel", potencial.get("level", "médio"))
    potencial_str = str(potencial).lower().split("/")[0].strip()
    potencial_label = "Alto" if "alto" in potencial_str or "high" in potencial_str else \
                      "Baixo" if "baixo" in potencial_str or "low" in potencial_str else "Médio"

    # Normaliza tom
    tom_label = tom.capitalize()
    emoji = TOM_EMOJI.get(tom, "💡")

    # Propriedades da página
    properties = {
        "Título": {"title": [{"text": {"content": f"{emoji} {titulo}"}}]},
        "Status": {"select": {"name": "Nova Ideia"}},
        "Tom de Voz": {"select": {"name": tom_label}},
        "Formato": {"select": {"name": formato}},
        "Potencial": {"select": {"name": potencial_label}},
        "Data": {"date": {"start": datetime.now().strftime("%Y-%m-%d")}},
    }

    if fonte_url:
        properties["Fonte"] = {"url": fonte_url}

    # Conteúdo da página (blocos)
    children = []

    # Gancho
    if gancho:
        children.extend([
            {"object": "block", "type": "heading_2", "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "🎣 Gancho"}}]}},
            {"object": "block", "type": "callout", "callout": {
                "rich_text": [{"type": "text", "text": {"content": gancho}}],
                "icon": {"type": "emoji", "emoji": "🎬"}}},
        ])

    # Ângulo único
    if angulo:
        children.extend([
            {"object": "block", "type": "heading_2", "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "💎 Ângulo Único"}}]}},
            {"object": "block", "type": "paragraph", "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": angulo}}]}},
        ])

    # Estrutura
    if estrutura:
        children.append({"object": "block", "type": "heading_2", "heading_2": {
            "rich_text": [{"type": "text", "text": {"content": "📋 Estrutura"}}]}})
        if isinstance(estrutura, list):
            for item in estrutura:
                children.append({"object": "block", "type": "numbered_list_item",
                                 "numbered_list_item": {
                                     "rich_text": [{"type": "text", "text": {"content": str(item)}}]}})
        else:
            children.append({"object": "block", "type": "paragraph", "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": str(estrutura)}}]}})

    # CTA
    if cta:
        children.extend([
            {"object": "block", "type": "heading_2", "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "📢 CTA"}}]}},
            {"object": "block", "type": "paragraph", "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": cta}}]}},
        ])

    # Script (se disponível)
    if script:
        children.extend([
            {"object": "block", "type": "divider", "divider": {}},
            {"object": "block", "type": "heading_2", "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "📝 Script Completo"}}]}},
            {"object": "block", "type": "toggle", "toggle": {
                "rich_text": [{"type": "text", "text": {"content": "Clique para expandir o script"}}],
                "children": [{"object": "block", "type": "paragraph", "paragraph": {
                    "rich_text": [{"type": "text", "text": {"content": script[:2000]}}]}}]}},
        ])

    # Cria a página
    page = notion.pages.create(
        parent={"database_id": database_id},
        properties=properties,
        children=children[:100],  # Notion limit
    )

    return page["id"]


def sync_ideas_to_notion(notion_token: str, database_id: str, ideas_file: str,
                         parent_page_id: str = None) -> list:
    """Sincroniza ideias geradas para o Notion."""
    notion = get_notion_client(notion_token)

    with open(ideas_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    ideias = data.get("ideias", [])
    metadata = data.get("metadata", {})
    tom = metadata.get("tom_de_voz", "educativo")

    if not ideias:
        print("Nenhuma ideia encontrada no arquivo.")
        return []

    # Se não tem database_id, cria uma nova
    if not database_id and parent_page_id:
        database_id = ensure_database_exists(notion, parent_page_id)
    elif not database_id:
        print("Erro: forneça --database-id ou --parent-page-id para criar uma nova database.")
        sys.exit(1)

    created_pages = []
    for i, ideia in enumerate(ideias):
        titulo = ideia.get("titulo", ideia.get("title", f"Ideia {i+1}"))
        print(f"  Criando card: {titulo[:50]}...")

        page_id = create_idea_card(
            notion=notion,
            database_id=database_id,
            ideia=ideia,
            tom=tom,
        )
        created_pages.append({"titulo": titulo, "page_id": page_id})

    return created_pages


def main():
    parser = argparse.ArgumentParser(description="Sincronizador Notion - Vibe Idea Engine")
    parser.add_argument("ideas_file", help="Arquivo JSON com ideias geradas")
    parser.add_argument("--database-id", default=None, help="ID da database do Notion (ou use NOTION_DATABASE_ID env)")
    parser.add_argument("--parent-page-id", default=None, help="ID da página pai para criar database")
    parser.add_argument("--notion-token", default=None, help="Notion Integration Token (ou use NOTION_TOKEN env)")

    args = parser.parse_args()
    notion_token = args.notion_token or os.environ.get("NOTION_TOKEN")
    database_id = args.database_id or os.environ.get("NOTION_DATABASE_ID")

    if not notion_token:
        print("Erro: forneça --notion-token ou defina NOTION_TOKEN no ambiente.")
        sys.exit(1)

    print(f"Sincronizando ideias para o Notion...")
    pages = sync_ideas_to_notion(
        notion_token=notion_token,
        database_id=database_id,
        ideas_file=args.ideas_file,
        parent_page_id=args.parent_page_id,
    )

    print(f"\n✓ {len(pages)} cards criados no Notion")
    for p in pages:
        print(f"  → {p['titulo']}")


if __name__ == "__main__":
    main()
