# Guia de Setup - Vibe Idea Engine

## APIs Necessárias

### 1. YouTube Data API v3

1. Acessar [Google Cloud Console](https://console.cloud.google.com/)
2. Criar projeto ou selecionar existente
3. Ativar "YouTube Data API v3" em APIs & Services → Library
4. Criar credencial: APIs & Services → Credentials → Create Credentials → API Key
5. Definir variável de ambiente:
   ```bash
   export YOUTUBE_API_KEY="sua_chave_aqui"
   ```

**Limites gratuitos**: 10.000 unidades/dia (~100 buscas + metadados)

### 2. Twitter/X API v2

1. Acessar [Twitter Developer Portal](https://developer.twitter.com/)
2. Criar App no projeto
3. Gerar Bearer Token em Keys and Tokens
4. Definir variável de ambiente:
   ```bash
   export TWITTER_BEARER_TOKEN="seu_token_aqui"
   ```

**Nível Free**: 500K tweets leitura/mês, apenas `search/recent` (últimos 7 dias)
**Nível Basic ($100/mês)**: 10K tweets leitura/mês via endpoints completos

### 3. Anthropic (Claude API)

1. Acessar [Anthropic Console](https://console.anthropic.com/)
2. Criar API Key em Settings → API Keys
3. Definir variável de ambiente:
   ```bash
   export ANTHROPIC_API_KEY="sua_chave_aqui"
   ```

### 4. Notion API

1. Acessar [Notion Integrations](https://www.notion.so/my-integrations)
2. Criar nova integração (Internal Integration)
3. Copiar o "Internal Integration Secret"
4. No Notion, compartilhar a página/database com a integração (botão "..." → Connections → adicionar integração)
5. Copiar o Database ID da URL: `notion.so/workspace/DATABASE_ID?v=...`
6. Definir variáveis:
   ```bash
   export NOTION_TOKEN="seu_token_aqui"
   export NOTION_DATABASE_ID="id_da_database"
   ```

## Dependências Python

```bash
pip install google-api-python-client youtube-transcript-api tweepy anthropic notion-client
```

## Setup via Cron

Para executar automaticamente (ex: toda segunda-feira às 9h):

```bash
crontab -e
```

Adicionar:
```cron
0 9 * * 1 cd /path/to/vibe-idea-engine && /usr/bin/python3 scripts/run_pipeline.py --config config.json >> /var/log/vibe-idea-engine.log 2>&1
```

## Variáveis de Ambiente (Resumo)

```bash
# Adicionar ao ~/.zshrc ou ~/.bashrc
export YOUTUBE_API_KEY="..."
export TWITTER_BEARER_TOKEN="..."
export ANTHROPIC_API_KEY="..."
export NOTION_TOKEN="..."
export NOTION_DATABASE_ID="..."
```
