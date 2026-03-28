#!/usr/bin/env python3
"""
Processador de IA - Vibe Idea Engine
Usa Claude (Anthropic) para gerar ideias de conteúdo a partir de dados extraídos.
Gera sugestões + scripts prontos adaptados ao tom de voz selecionado.
Requer: pip install anthropic
"""

import argparse
import json
import os
import sys
from datetime import datetime

try:
    import anthropic
except ImportError:
    print("Erro: instale anthropic → pip install anthropic")
    sys.exit(1)


# Tons de voz disponíveis
TONS_DE_VOZ = {
    "educativo": {
        "nome": "Educativo / Professor",
        "descricao": "Tom didático, explica conceitos de forma clara e acessível. Usa analogias e exemplos práticos.",
        "instrucoes": (
            "Use tom didático e acessível. Explique conceitos como se estivesse ensinando a um aluno curioso. "
            "Use analogias do dia-a-dia. Inclua 'por exemplo...' e 'imagine que...'. "
            "Estruture com introdução do problema, explicação passo-a-passo e resumo final."
        ),
    },
    "storytelling": {
        "nome": "Storytelling / Narrativo",
        "descricao": "Conta histórias envolventes, usa ganchos emocionais e narrativas pessoais.",
        "instrucoes": (
            "Use storytelling envolvente. Comece com um gancho que prenda a atenção nos primeiros 5 segundos. "
            "Conte uma história pessoal ou case real. Use tensão e resolução. "
            "Termine com uma lição prática que o espectador pode aplicar imediatamente."
        ),
    },
    "direto": {
        "nome": "Direto / Objetivo",
        "descricao": "Vai direto ao ponto, sem enrolação. Foco em resultados e ação.",
        "instrucoes": (
            "Seja direto e objetivo. Nada de enrolação. Comece já entregando o conteúdo principal. "
            "Use listas e passos numerados. Foque em resultados tangíveis. "
            "Cada frase deve agregar valor. Se não agrega, corte."
        ),
    },
    "provocativo": {
        "nome": "Provocativo / Polêmico",
        "descricao": "Desafia o senso comum, questiona crenças populares, gera debate.",
        "instrucoes": (
            "Seja provocativo e desafie o status quo. Comece com uma afirmação controversa ou contraintuitiva. "
            "Questione crenças populares com dados e argumentos sólidos. "
            "Use 'todo mundo fala que... mas a verdade é...'. Gere reflexão e debate."
        ),
    },
    "humoristico": {
        "nome": "Humorístico / Descontraído",
        "descricao": "Leve, divertido, usa humor e memes para ensinar.",
        "instrucoes": (
            "Use humor e descontração. Faça referências a memes e cultura pop brasileira. "
            "Seja leve mas sem perder a profundidade do conteúdo. "
            "Use comparações engraçadas e situações do cotidiano que o público se identifica."
        ),
    },
    "tecnico": {
        "nome": "Técnico / Especialista",
        "descricao": "Aprofundado, usa termos técnicos, foco em detalhes e precisão.",
        "instrucoes": (
            "Use tom técnico e especializado. Aprofunde nos detalhes que importam. "
            "Cite dados, pesquisas e fontes quando possível. Use terminologia da área. "
            "Mostre domínio do assunto com exemplos técnicos e comparações precisas."
        ),
    },
    "motivacional": {
        "nome": "Motivacional / Inspirador",
        "descricao": "Inspira ação, usa energia alta, foco em transformação e superação.",
        "instrucoes": (
            "Use tom motivacional e inspirador. Fale com energia e convicção. "
            "Mostre que a transformação é possível com exemplos reais de superação. "
            "Use chamadas para ação poderosas. Faça o espectador acreditar que ele consegue."
        ),
    },
}


def build_prompt_ideias(conteudo: str, fonte: str, tom: str, num_ideias: int = 5) -> str:
    """Constrói o prompt para geração de ideias."""
    tom_info = TONS_DE_VOZ.get(tom, TONS_DE_VOZ["educativo"])

    return f"""Você é um estrategista de conteúdo digital especializado em criar ideias virais para YouTube e redes sociais no Brasil.

FONTE ANALISADA ({fonte}):
{conteudo[:8000]}

TOM DE VOZ SELECIONADO: {tom_info['nome']}
{tom_info['instrucoes']}

TAREFA: Gere {num_ideias} ideias de conteúdo originais inspiradas no material acima. Para CADA ideia, forneça:

1. **Título do vídeo/conteúdo** (gancho forte, máx 70 caracteres)
2. **Formato** (vídeo longo, short, carrossel, thread, live, etc.)
3. **Ângulo único** (o que diferencia esta abordagem)
4. **Gancho dos primeiros 5 segundos** (frase exata para iniciar)
5. **Estrutura resumida** (3-5 tópicos principais)
6. **CTA** (chamada para ação no final)
7. **Potencial de engajamento** (baixo/médio/alto + justificativa)

IMPORTANTE:
- Todas as ideias em PORTUGUÊS DO BRASIL
- Adapte ao tom de voz selecionado: {tom_info['nome']}
- Ideias devem ser ORIGINAIS, não cópias do conteúdo fonte
- Foque em temas que geram debate e compartilhamento
- Considere tendências atuais do YouTube BR

Formate a resposta em JSON válido com a chave "ideias" contendo a lista."""


def build_prompt_script(ideia: dict, tom: str, duracao: str = "8-12 minutos") -> str:
    """Constrói o prompt para geração do script completo."""
    tom_info = TONS_DE_VOZ.get(tom, TONS_DE_VOZ["educativo"])

    return f"""Você é um roteirista profissional de YouTube especializado em conteúdo brasileiro.

IDEIA PARA ROTEIRIZAR:
Título: {ideia.get('titulo', ideia.get('title', 'N/A'))}
Formato: {ideia.get('formato', ideia.get('format', 'vídeo longo'))}
Ângulo: {ideia.get('angulo_unico', ideia.get('angle', 'N/A'))}
Gancho: {ideia.get('gancho', ideia.get('hook', 'N/A'))}
Estrutura: {json.dumps(ideia.get('estrutura', ideia.get('structure', [])), ensure_ascii=False)}

TOM DE VOZ: {tom_info['nome']}
{tom_info['instrucoes']}

DURAÇÃO ALVO: {duracao}

TAREFA: Escreva um SCRIPT COMPLETO pronto para gravação. Inclua:

1. **GANCHO (0:00 - 0:30)**: Abertura que prende a atenção imediatamente
2. **INTRODUÇÃO (0:30 - 1:30)**: Contextualiza o tema e promete o que será entregue
3. **DESENVOLVIMENTO**: Corpo principal dividido em seções claras com:
   - Transições naturais entre tópicos
   - Exemplos práticos e histórias
   - Momentos de pausa para "B-roll" ou cortes
4. **CLÍMAX**: Ponto alto do conteúdo, a grande sacada
5. **CTA + ENCERRAMENTO**: Chamada para ação + fechamento memorável

FORMATO DO SCRIPT:
- Use [FALA] para o que será dito na câmera
- Use [CORTE] para indicar mudança de cena
- Use [B-ROLL] para sugestão de imagens de apoio
- Use [TEXTO NA TELA] para textos sobrepostos
- Use [EFEITO SONORO] para indicar sons

Escreva em PORTUGUÊS DO BRASIL com o tom {tom_info['nome']}.
O script deve soar natural, como conversa, não como texto lido."""


def process_with_claude(api_key: str, prompt: str, max_tokens: int = 4096) -> str:
    """Envia prompt para Claude e retorna resposta."""
    client = anthropic.Anthropic(api_key=api_key)

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text


def generate_ideas(api_key: str, input_file: str, tom: str = "educativo",
                   num_ideias: int = 5) -> dict:
    """Gera ideias a partir de dados extraídos."""
    with open(input_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Determina fonte (YouTube ou Twitter)
    if isinstance(data, list) and data:
        if "video_id" in data[0]:
            fonte = "YouTube"
            conteudo = "\n\n".join([
                f"VÍDEO: {v['title']}\n"
                f"Descrição: {v.get('description', 'N/A')}\n"
                f"Views: {v.get('stats', {}).get('views', 'N/A')}\n"
                f"Transcrição: {v.get('transcript', 'N/A')[:2000]}"
                for v in data[:5]
            ])
        elif "tweet_id" in data[0]:
            fonte = "Twitter/X"
            conteudo = "\n\n".join([
                f"TWEET: {t['text']}\n"
                f"Likes: {t.get('likes', 0)} | RTs: {t.get('retweets', 0)}\n"
                f"Thread: {json.dumps(t.get('thread', []), ensure_ascii=False)[:1000] if t.get('thread') else 'N/A'}"
                for t in data[:10]
            ])
        else:
            fonte = "Desconhecida"
            conteudo = json.dumps(data[:5], ensure_ascii=False)
    else:
        fonte = "Dados customizados"
        conteudo = json.dumps(data, ensure_ascii=False)[:8000]

    print(f"Gerando {num_ideias} ideias com tom '{tom}' a partir de {fonte}...")
    prompt = build_prompt_ideias(conteudo, fonte, tom, num_ideias)
    response = process_with_claude(api_key, prompt)

    # Tenta parsear JSON da resposta
    try:
        # Procura JSON na resposta
        start = response.find("{")
        end = response.rfind("}") + 1
        if start >= 0 and end > start:
            result = json.loads(response[start:end])
        else:
            result = {"ideias": [], "raw_response": response}
    except json.JSONDecodeError:
        result = {"ideias": [], "raw_response": response}

    result["metadata"] = {
        "fonte": fonte,
        "tom_de_voz": tom,
        "num_ideias_solicitadas": num_ideias,
        "gerado_em": datetime.utcnow().isoformat(),
        "input_file": input_file,
    }

    return result


def generate_script(api_key: str, ideia: dict, tom: str = "educativo",
                    duracao: str = "8-12 minutos") -> str:
    """Gera script completo para uma ideia."""
    print(f"Gerando script com tom '{tom}' para: {ideia.get('titulo', ideia.get('title', 'N/A'))}...")
    prompt = build_prompt_script(ideia, tom, duracao)
    return process_with_claude(api_key, prompt, max_tokens=8192)


def list_tons():
    """Lista tons de voz disponíveis."""
    print("\nTons de voz disponíveis:\n")
    for key, info in TONS_DE_VOZ.items():
        print(f"  {key:15s} → {info['nome']}")
        print(f"  {'':15s}   {info['descricao']}\n")


def main():
    parser = argparse.ArgumentParser(description="Processador de IA - Vibe Idea Engine")
    subparsers = parser.add_subparsers(dest="command", help="Comando")

    # Subcomando: ideias
    ideas_parser = subparsers.add_parser("ideias", help="Gerar ideias de conteúdo")
    ideas_parser.add_argument("input", help="Arquivo JSON com dados extraídos")
    ideas_parser.add_argument("--tom", default="educativo", choices=TONS_DE_VOZ.keys(),
                              help="Tom de voz (padrão: educativo)")
    ideas_parser.add_argument("--num", type=int, default=5, help="Número de ideias (padrão: 5)")
    ideas_parser.add_argument("--output", "-o", default=None, help="Arquivo de saída JSON")
    ideas_parser.add_argument("--api-key", default=None, help="Anthropic API key (ou use ANTHROPIC_API_KEY env)")

    # Subcomando: script
    script_parser = subparsers.add_parser("script", help="Gerar script completo para uma ideia")
    script_parser.add_argument("input", help="Arquivo JSON com ideias geradas")
    script_parser.add_argument("--ideia-index", type=int, default=0, help="Índice da ideia (padrão: 0)")
    script_parser.add_argument("--tom", default="educativo", choices=TONS_DE_VOZ.keys(),
                               help="Tom de voz (padrão: educativo)")
    script_parser.add_argument("--duracao", default="8-12 minutos", help="Duração alvo (padrão: 8-12 minutos)")
    script_parser.add_argument("--output", "-o", default=None, help="Arquivo de saída")
    script_parser.add_argument("--api-key", default=None, help="Anthropic API key (ou use ANTHROPIC_API_KEY env)")

    # Subcomando: tons
    subparsers.add_parser("tons", help="Listar tons de voz disponíveis")

    args = parser.parse_args()

    if args.command == "tons":
        list_tons()
        return

    if not args.command:
        parser.print_help()
        return

    api_key = args.api_key or os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Erro: forneça --api-key ou defina ANTHROPIC_API_KEY no ambiente.")
        sys.exit(1)

    if args.command == "ideias":
        result = generate_ideas(api_key, args.input, args.tom, args.num)
        output = args.output or f"ideias_{args.tom}_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
        with open(output, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n✓ {len(result.get('ideias', []))} ideias geradas → {output}")

    elif args.command == "script":
        with open(args.input, "r", encoding="utf-8") as f:
            ideas_data = json.load(f)

        ideias = ideas_data.get("ideias", [])
        if args.ideia_index >= len(ideias):
            print(f"Erro: índice {args.ideia_index} inválido. Há {len(ideias)} ideias disponíveis.")
            sys.exit(1)

        ideia = ideias[args.ideia_index]
        script = generate_script(api_key, ideia, args.tom, args.duracao)

        output = args.output or f"script_{args.tom}_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
        with open(output, "w", encoding="utf-8") as f:
            f.write(script)
        print(f"\n✓ Script gerado → {output}")


if __name__ == "__main__":
    main()
