---
name: carousel-post-br
description: Criar carrosséis de alto engajamento para o mercado brasileiro. Gera slides completos em HTML/CSS com copy, layout e CTA otimizados. Suporta 12 estilos visuais incluindo sketch notes, minimalista, bold, infográfico, storytelling e mais. Use quando o usuário pedir para criar um carrossel, post carrossel, carousel, slides para redes sociais, post em slides, conteúdo visual em carrossel, sketch notes post, ou qualquer variação de "cria um carrossel sobre X". Também dispara em "post de engajamento", "slides para Instagram/LinkedIn", "carrossel educativo", "post lista", "mito vs realidade post".
---

# Carrossel de Alto Engajamento — Mercado BR

Skill para criar carrosséis completos (copy + visual HTML/CSS) otimizados para engajamento no mercado brasileiro. Qualquer nicho.

## Workflow de Criação

### 1. Coletar Informações

Perguntar ao usuário (se não informado):
- **Tema/assunto** do carrossel
- **Objetivo** — engajamento, conversão, autoridade, salvamento?
- **Estilo visual** — mostrar opções abaixo e deixar o usuário escolher

### 2. Escolher o Estilo

Apresentar as opções ao usuário:

| # | Estilo | Melhor para | Métrica principal |
|---|--------|-------------|-------------------|
| 1 | Educativo/Tutorial | Ensinar algo prático | Salvamento |
| 2 | Storytelling | Conexão emocional | Compartilhamento |
| 3 | Lista/Listicle | Valor rápido | Salvamento |
| 4 | Antes vs Depois | Mostrar transformação | Conversão |
| 5 | Mito vs Realidade | Desconstruir crenças | Comentários |
| 6 | Sketch Notes | Conceitos de forma leve | Salvamento |
| 7 | Minimalista/Clean | Público premium | Compartilhamento |
| 8 | Bold/Impactante | Parar o scroll | Compartilhamento |
| 9 | Infográfico | Dados e estatísticas | Salvamento |
| 10 | Quote/Citação | Inspirar | Compartilhamento |
| 11 | Problema → Solução | Vender indiretamente | Conversão |
| 12 | Passo a Passo Visual | Tutoriais visuais | Salvamento |

Detalhes completos de cada estilo, incluindo estrutura de slides, regras visuais e templates HTML/CSS: consultar [styles-catalog.md](references/styles-catalog.md)

### 3. Escrever o Conteúdo

Gerar a copy de cada slide seguindo estas regras:

**Slide 1 (Capa):**
- Gancho forte — curiosidade, dor ou resultado
- Máximo 12 palavras no título
- Indicador de deslize ("Deslize →" ou seta visual)
- Sem CTA, sem excesso de elementos

**Slides de Conteúdo (2-8):**
- 1 ideia por slide — nunca 2
- Máximo 40-50 palavras por slide
- Hierarquia: título bold > corpo regular
- Exemplos concretos e linguagem direta (sem academicismo)

**Slide de Resumo (penúltimo):**
- Recapitular os pontos-chave
- Micro-CTA ("Salva pra depois")

**Slide de CTA (último):**
- CTA específico e claro (nunca genérico)
- Arroba/branding do usuário

Fórmulas de CTA, posicionamento e gatilhos mentais BR: consultar [cta-playbook.md](references/cta-playbook.md)

### 4. Gerar os Slides em HTML/CSS

Gerar cada slide como um `<div>` de 1080x1080px com inline styles. Regras:

**Dimensões e formato:**
- `width: 1080px; height: 1080px` (quadrado padrão)
- Inline styles (sem classes CSS externas)
- Font-family com fallback: `'Inter', 'Helvetica Neue', sans-serif`
- Para sketch notes: `'Caveat', 'Patrick Hand', cursive`

**Tipografia:**
- Título: 40-60px, font-weight 700-900
- Corpo: 22-28px, font-weight 400-500
- Caption: 16-20px
- Line-height título: 1.1-1.3
- Line-height corpo: 1.5-1.7

**Espaçamento:**
- Padding: 60-100px nas laterais
- Gap entre elementos: 16-32px

**Cores:**
- Máximo 3 cores por carrossel (primária + secundária + neutro)
- Contraste mínimo 4.5:1 entre texto e fundo
- Paleta consistente em todos os slides

**Consistência:**
- Mesma paleta, tipografia e estilo em TODOS os slides
- Numeração ou indicador de progresso se aplicável

### 5. Entregar

Entregar ao usuário:
1. Copy estruturada (texto de cada slide)
2. HTML/CSS de cada slide (pronto para renderizar)
3. Sugestão de legenda para a publicação (opcional)

## Referências

| Arquivo | Conteúdo | Quando consultar |
|---------|----------|------------------|
| [styles-catalog.md](references/styles-catalog.md) | 12 estilos com estrutura, regras e templates HTML/CSS | Ao escolher estilo ou gerar slides |
| [cta-playbook.md](references/cta-playbook.md) | CTAs, posicionamento, gatilhos mentais BR | Ao escrever slide de CTA |
| [engagement-guide.md](references/engagement-guide.md) | Anatomia do carrossel, ranking por métrica, checklist | Para otimizar engajamento |
| [sketch-notes.md](references/sketch-notes.md) | Guia completo do estilo sketch notes | Quando estilo = sketch notes |

## Checklist Rápido

Antes de entregar, verificar:
- [ ] Capa tem gancho forte + indicador de deslize
- [ ] 1 ideia por slide
- [ ] Texto legível em celular (fonte >= 24px)
- [ ] Paleta consistente em todos os slides
- [ ] CTA específico no último slide
- [ ] 7-10 slides no total
- [ ] Sem erros de português
