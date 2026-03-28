# Guia de Engajamento — Carrosséis no Mercado BR

## Índice

1. [Anatomia de um Carrossel de Alto Engajamento](#anatomia-de-um-carrossel-de-alto-engajamento)
2. [O Slide de Capa — Parar o Scroll](#o-slide-de-capa--parar-o-scroll)
3. [Regras de Conteúdo por Slide](#regras-de-conteúdo-por-slide)
4. [Ranking de Tipos por Métrica](#ranking-de-tipos-por-métrica)
5. [Formatação e Tipografia](#formatação-e-tipografia)
6. [Cores que Performam](#cores-que-performam)
7. [Erros Fatais](#erros-fatais)
8. [Checklist Pré-Publicação](#checklist-pré-publicação)

---

## Anatomia de um Carrossel de Alto Engajamento

```
┌─────────────────────────────────────────────┐
│  SLIDE 1: GANCHO (parar o scroll)           │
│  → Título provocativo / pergunta / dado     │
│  → Indicador "Deslize →"                    │
├─────────────────────────────────────────────┤
│  SLIDES 2-3: CONTEXTO                       │
│  → Por que isso importa                     │
│  → Gerar identificação com a dor/desejo     │
├─────────────────────────────────────────────┤
│  SLIDES 4-8: VALOR PRINCIPAL                │
│  → 1 ideia por slide                        │
│  → Exemplos concretos                       │
│  → Visual limpo e escaneável                │
├─────────────────────────────────────────────┤
│  SLIDE 9: RESUMO / REFLEXÃO                 │
│  → Recapitular os pontos principais         │
│  → Micro-CTA ("Salva pra depois")           │
├─────────────────────────────────────────────┤
│  SLIDE 10: CTA FINAL                        │
│  → Chamada clara e específica               │
│  → Seu arroba + identidade visual           │
└─────────────────────────────────────────────┘
```

### Quantidade Ideal de Slides
- **Mínimo:** 5 slides (abaixo disso perde formato de carrossel)
- **Ideal:** 7-10 slides (melhor taxa de completion rate)
- **Máximo:** 15 slides (acima disso, taxa de abandono sobe)
- **Sweet spot BR:** 8-10 slides

---

## O Slide de Capa — Parar o Scroll

O slide 1 tem 1-2 segundos para convencer o usuário a deslizar. Ele precisa:

### Fórmulas de Gancho que Funcionam no BR

**Curiosidade:**
- "O que ninguém te conta sobre [X]"
- "Isso vai mudar a forma como você [X]"
- "Eu descobri isso tarde demais"

**Dor/Identificação:**
- "Você está perdendo [X] sem perceber"
- "Por que [problema] continua acontecendo com você"
- "Se você [situação], precisa ler isso"

**Resultado/Prova:**
- "Como eu [resultado] em [tempo]"
- "De [situação ruim] para [situação boa]"
- "[Número]% das pessoas erram nisso"

**Polêmica (controlada):**
- "Unpopular opinion: [afirmação controversa]"
- "Pare de [coisa que todo mundo faz]"
- "Isso que te ensinaram está errado"

**Lista/Quantidade:**
- "7 [coisas] que [resultado]"
- "Os 3 maiores erros de [X]"
- "5 ferramentas que uso todo dia"

### Regras Visuais da Capa
1. **Fonte grande** — legível em tela de celular (mín 36px em 1080x1080)
2. **Contraste alto** — texto deve ter contraste mínimo 4.5:1 com fundo
3. **Pouco texto** — máximo 12 palavras no título
4. **Indicador de deslize** — "Deslize →" ou seta visual
5. **Sem excesso de elementos** — foco total no texto

### HTML/CSS — Capa de Alto Impacto
```html
<div style="width:1080px;height:1080px;background:#1A1A2E;display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Inter',sans-serif;">
  <p style="font-size:22px;color:#00CEC9;font-weight:600;text-transform:uppercase;letter-spacing:3px;margin-bottom:24px;">
    Marketing Digital
  </p>
  <h1 style="font-size:56px;font-weight:900;color:#fff;line-height:1.2;margin-bottom:auto;">
    Você está jogando<br>dinheiro fora no<br>tráfego pago
  </h1>
  <div style="display:flex;align-items:center;gap:12px;">
    <p style="font-size:22px;color:rgba(255,255,255,0.5);">Deslize para descobrir por quê</p>
    <span style="font-size:28px;">→</span>
  </div>
</div>
```

---

## Regras de Conteúdo por Slide

### Texto
- **Máximo por slide:** 40-50 palavras (slides de conteúdo), 15-20 palavras (slides de impacto)
- **Fonte mínima:** 24px em 1080x1080 (legível no celular)
- **Hierarquia:** Título (bold, grande) → Subtítulo → Corpo
- **1 ideia por slide** — nunca 2

### Ritmo de Informação
```
Slide 1:  ALTO impacto, BAIXA informação (gancho)
Slide 2:  MÉDIO impacto, MÉDIA informação (contexto)
Slides 3-8: MÉDIO impacto, ALTA informação (valor)
Slide 9:  MÉDIO impacto, BAIXA informação (resumo)
Slide 10: ALTO impacto, BAIXA informação (CTA)
```

### Uso de Emojis no Mercado BR
- ✅ Como bullet points ou separadores visuais
- ✅ 1-2 por slide no máximo
- ✅ Emojis que complementam o texto (💡 para dica, ⚠️ para alerta)
- ❌ Excesso de emojis (parece spam/desespero)
- ❌ Emojis que substituem palavras
- ❌ Emojis no título da capa (polui o gancho)

---

## Ranking de Tipos por Métrica

### Maior taxa de SALVAMENTO
1. 📚 Educativo/Tutorial
2. 📋 Lista/Listicle
3. 📊 Infográfico
4. 🔢 Passo a Passo Visual

### Maior taxa de COMPARTILHAMENTO
1. 💬 Quote/Citação
2. 📖 Storytelling
3. 💥 Bold/Impactante
4. ❌✅ Mito vs Realidade

### Maior taxa de COMENTÁRIOS
1. ❌✅ Mito vs Realidade
2. 🔥 Problema → Solução
3. 📖 Storytelling
4. 📋 Lista/Listicle

### Melhor para CONVERSÃO
1. 🔥 Problema → Solução
2. 🔄 Antes vs Depois
3. 📚 Educativo/Tutorial
4. 📊 Infográfico

---

## Formatação e Tipografia

### Fontes Recomendadas
- **Títulos:** Inter, Montserrat, Poppins (bold/black)
- **Corpo:** Inter, Open Sans, Nunito (regular/medium)
- **Sketch Notes:** Caveat, Patrick Hand, Kalam
- **Premium/Luxo:** Playfair Display, Lora (serif)

### Hierarquia de Texto
```
Título:     40-60px | Bold/Black (700-900)
Subtítulo:  28-36px | Semibold (600)
Corpo:      22-28px | Regular/Medium (400-500)
Caption:    16-20px | Regular (400)
```

### Espaçamento
- **Line-height título:** 1.1-1.3
- **Line-height corpo:** 1.5-1.7
- **Padding do slide:** 60-100px nas laterais
- **Gap entre elementos:** 16-32px

---

## Cores que Performam

### Paletas de Alto Engajamento

**Profissional/Tech:**
- Primária: `#6C5CE7` (roxo)
- Fundo: `#1A1A2E` (dark navy)
- Texto: `#FFFFFF`
- Accent: `#00CEC9` (turquesa)

**Energia/Motivação:**
- Primária: `#E91E63` (rosa vibrante)
- Secundária: `#FF5722` (laranja)
- Fundo: `#FFFFFF` ou degradê
- Texto: `#2D3436`

**Confiança/Autoridade:**
- Primária: `#0984E3` (azul)
- Fundo: `#FAFAFA` (off-white)
- Texto: `#2D3436`
- Accent: `#00B894` (verde)

**Premium/Luxo:**
- Primária: `#2D3436` (quase preto)
- Accent: `#D4A574` (dourado)
- Fundo: `#FFFFFF`
- Texto: `#2D3436`

### Regras de Cor
1. **Máximo 3 cores** por carrossel (primária + secundária + neutro)
2. **Consistência** — mesma paleta em todos os slides
3. **Contraste** — texto sempre legível (mín 4.5:1)
4. **Fundo escuro** tende a performar melhor em feeds (se destaca)
5. **Gradientes** chamam atenção mas devem ser sutis

---

## Erros Fatais

1. **Slide 1 fraco** — se não para o scroll, nada mais importa
2. **Texto demais** — slide com parágrafo inteiro = abandono
3. **Sem CTA** — o leitor termina e não sabe o que fazer
4. **Inconsistência visual** — parece que cada slide é de um post diferente
5. **Fonte pequena** — ilegível no celular = skip
6. **Sem indicador de deslize** — usuário pode não saber que é carrossel
7. **CTA genérico** — "Gostou? Curta!" é fraco. Seja específico
8. **Informação demais por slide** — respeite: 1 slide = 1 ideia

---

## Checklist Pré-Publicação

```
□ Slide 1 tem gancho forte (curiosidade/dor/resultado)?
□ Indicador de "deslize" está visível?
□ Cada slide tem no máximo 1 ideia?
□ Texto é legível em tela de celular?
□ Hierarquia visual está clara (título > corpo)?
□ Paleta de cores consistente em todos os slides?
□ Emojis usados com moderação (máx 2 por slide)?
□ CTA no último slide é específico e claro?
□ Total de slides entre 7-10?
□ Arroba/branding presente (capa e/ou CTA)?
□ Sem erros de português?
□ Conteúdo entrega valor real (não é raso)?
```
