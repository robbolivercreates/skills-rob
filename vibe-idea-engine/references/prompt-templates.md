# Templates de Prompt - Vibe Idea Engine

## Tons de Voz Disponíveis

| Tom | Descrição | Quando usar |
|-----|-----------|-------------|
| `educativo` | Didático, analogias, passo-a-passo | Tutoriais, explicações, how-to |
| `storytelling` | Narrativo, ganchos emocionais | Casos pessoais, experiências, jornadas |
| `direto` | Objetivo, sem enrolação, listas | Reviews, comparações, checklists |
| `provocativo` | Desafia senso comum, polêmico | Debates, opiniões fortes, mitos |
| `humoristico` | Leve, memes, cultura pop BR | Entretenimento educativo, trends |
| `tecnico` | Aprofundado, dados, precisão | Deep dives, análises técnicas |
| `motivacional` | Inspirador, energia alta | Transformação, superação, ação |

## Customizando Tons

Para adicionar um novo tom de voz, editar `TONS_DE_VOZ` em `scripts/ai_processor.py`:

```python
TONS_DE_VOZ["meu_tom"] = {
    "nome": "Nome do Tom",
    "descricao": "Descrição curta do tom",
    "instrucoes": "Instruções detalhadas de como a IA deve se comportar com esse tom...",
}
```

## Exemplos de Uso por Tom

### Educativo
- "5 coisas que ninguém te contou sobre [tema]"
- "Como [processo] funciona na prática"
- "Guia completo de [assunto] para iniciantes"

### Storytelling
- "Como eu saí de [problema] para [resultado]"
- "O dia em que [evento] mudou tudo"
- "A história por trás de [tema/empresa/tecnologia]"

### Direto
- "[Número] passos para [resultado]"
- "Pare de fazer [erro]. Faça isso."
- "[Ferramenta A] vs [Ferramenta B]: qual escolher?"

### Provocativo
- "Por que [crença popular] está errada"
- "[Prática comum] está destruindo seu [resultado]"
- "A verdade sobre [tema] que ninguém quer falar"

### Humorístico
- "Se [situação] fosse [analogia engraçada]"
- "POV: você tentando [tarefa] sem [ferramenta]"
- "Tier list: [categoria] do pior ao melhor"

### Técnico
- "Deep dive: como [tecnologia] funciona por baixo"
- "Análise técnica: [ferramenta/framework] em 2026"
- "Benchmark: [A] vs [B] vs [C] — dados reais"

### Motivacional
- "Você NÃO precisa de [recurso] para começar"
- "De [situação A] para [situação B] em [tempo]"
- "O segredo que separa quem faz de quem só planeja"
