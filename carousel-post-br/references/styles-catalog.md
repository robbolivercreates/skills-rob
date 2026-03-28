# Catálogo de Estilos de Carrossel

## Índice

1. [Educativo/Tutorial](#1-educativotutorial)
2. [Storytelling](#2-storytelling)
3. [Lista/Listicle](#3-listalisticle)
4. [Antes vs Depois](#4-antes-vs-depois)
5. [Mito vs Realidade](#5-mito-vs-realidade)
6. [Sketch Notes](#6-sketch-notes)
7. [Minimalista/Clean](#7-minimalistaclean)
8. [Bold/Impactante](#8-boldimpactante)
9. [Infográfico](#9-infográfico)
10. [Quote/Citação](#10-quotecitação)
11. [Problema → Solução](#11-problema--solução)
12. [Passo a Passo Visual](#12-passo-a-passo-visual)

---

## 1. Educativo/Tutorial

**Quando usar:** Ensinar algo prático, construir autoridade, gerar salvamentos.

**Estrutura (7-10 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | Título provocativo + "Deslize →" |
| 2 | Contextualização do problema |
| 3-8 | Passo a passo (1 conceito por slide) |
| 9 | Resumo visual |
| 10 | CTA |

**Exemplo de capa:**
```
"Você está perdendo vendas porque
ignora ISSO no seu Instagram"

Deslize para aprender →
```

**Regras visuais:**
- Numeração grande e destacada em cada passo (01, 02, 03...)
- Ícones simples acompanhando cada passo
- Cor de destaque consistente para os números
- Fundo claro, texto escuro — máxima legibilidade

**HTML/CSS exemplo (slide de passo):**
```html
<div style="width:1080px;height:1080px;background:#FAFAFA;display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Inter',sans-serif;">
  <span style="font-size:120px;font-weight:900;color:#6C5CE7;opacity:0.15;position:absolute;top:40px;left:60px;">03</span>
  <h2 style="font-size:42px;font-weight:800;color:#2D3436;margin-bottom:24px;line-height:1.2;">
    Use gatilhos de escassez
  </h2>
  <p style="font-size:28px;color:#636E72;line-height:1.6;">
    Frases como "últimas vagas" ou "só até sexta" aumentam a urgência e aceleram a decisão de compra.
  </p>
  <div style="margin-top:40px;padding:24px;background:#6C5CE720;border-radius:16px;">
    <p style="font-size:24px;color:#6C5CE7;font-weight:600;">💡 Dica: Combine escassez + prova social para 2x mais conversão</p>
  </div>
</div>
```

---

## 2. Storytelling

**Quando usar:** Gerar conexão emocional, aumentar tempo de leitura, compartilhamentos.

**Estrutura (8-12 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | Gancho emocional/curiosidade |
| 2-3 | Contexto — "quem sou" ou "a situação" |
| 4-6 | Conflito — o problema, a dor, o fracasso |
| 7-9 | Virada — a descoberta, a solução |
| 10-11 | Resultado — prova, transformação |
| 12 | CTA emocional |

**Exemplo de capa:**
```
"Eu quebrei minha empresa
3 vezes antes de faturar
R$ 1 milhão"

Essa é minha história →
```

**Regras visuais:**
- Tom mais intimista — cores quentes ou escuras
- Uma frase de impacto por slide (máximo 3 linhas)
- Pode usar foto pessoal na capa ou no slide de virada
- Tipografia com peso — bold nos momentos-chave

---

## 3. Lista/Listicle

**Quando usar:** Entregar valor rápido, alto potencial de salvamento.

**Estrutura (7-10 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | "X [coisas] que [resultado]" |
| 2-8 | 1 item por slide com explicação curta |
| 9 | Recapitulação (opcional) |
| 10 | CTA |

**Fórmulas de título BR que funcionam:**
- "7 erros que estão matando seu [X]"
- "5 coisas que ninguém te conta sobre [X]"
- "10 ferramentas gratuitas para [X]"
- "3 hacks que mudaram meu [X]"
- "8 sinais de que você precisa [X]"

**Regras visuais:**
- Número grande + título do item em destaque
- Descrição curta abaixo (máx 2 linhas)
- Cores alternadas ou gradiente sutil entre slides
- Ícone ou ilustração por item

**HTML/CSS exemplo (slide de item):**
```html
<div style="width:1080px;height:1080px;background:linear-gradient(135deg,#0984E3,#6C5CE7);display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Inter',sans-serif;">
  <span style="font-size:160px;font-weight:900;color:#fff;opacity:0.1;position:absolute;top:20px;right:60px;">04</span>
  <div style="background:rgba(255,255,255,0.15);border-radius:20px;padding:48px;">
    <h2 style="font-size:40px;font-weight:800;color:#fff;margin-bottom:16px;">
      Automatize o follow-up
    </h2>
    <p style="font-size:26px;color:rgba(255,255,255,0.85);line-height:1.6;">
      80% das vendas acontecem depois do 5º contato. Use automação para não perder nenhum lead.
    </p>
  </div>
</div>
```

---

## 4. Antes vs Depois

**Quando usar:** Mostrar transformação, provar resultados, gerar desejo.

**Estrutura (5-8 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | "Antes vs Depois de [X]" |
| 2-3 | O "antes" — dor, situação ruim |
| 4 | Transição — "Aí eu descobri..." |
| 5-6 | O "depois" — resultado, transformação |
| 7 | Prova/dados |
| 8 | CTA |

**Regras visuais:**
- Contraste visual forte: cores frias/apagadas no "antes", cores vibrantes no "depois"
- Split-screen funciona bem (metade esquerda vs direita)
- Setas ou linha divisória entre antes/depois

---

## 5. Mito vs Realidade

**Quando usar:** Desconstruir crenças, gerar debate nos comentários, posicionar autoridade.

**Estrutura (7-10 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | "Mitos sobre [X] que você ainda acredita" |
| 2-8 | Mito ❌ → Realidade ✅ (1 por slide ou 2 slides por par) |
| 9 | Reflexão final |
| 10 | CTA |

**Formato por slide:**
```
❌ MITO
"Postar todo dia garante crescimento"

✅ REALIDADE
Consistência > frequência. 3 posts
de qualidade valem mais que 7 medianos.
```

**Regras visuais:**
- Vermelho/cinza para mito, verde/azul para realidade
- Ícones ❌ e ✅ grandes e visíveis
- Divisão clara entre as duas seções

**HTML/CSS exemplo:**
```html
<div style="width:1080px;height:1080px;background:#1A1A2E;display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Inter',sans-serif;gap:40px;">
  <div style="background:rgba(255,71,87,0.1);border-left:6px solid #FF4757;border-radius:0 16px 16px 0;padding:32px 40px;">
    <p style="font-size:20px;font-weight:700;color:#FF4757;margin-bottom:8px;">❌ MITO</p>
    <p style="font-size:30px;color:#fff;font-weight:600;">"Você precisa de milhares de seguidores para vender"</p>
  </div>
  <div style="background:rgba(0,206,201,0.1);border-left:6px solid #00CEC9;border-radius:0 16px 16px 0;padding:32px 40px;">
    <p style="font-size:20px;font-weight:700;color:#00CEC9;margin-bottom:8px;">✅ REALIDADE</p>
    <p style="font-size:30px;color:#fff;font-weight:600;">Perfis com 1K seguidores engajados vendem mais que perfis com 100K seguidores fantasmas.</p>
  </div>
</div>
```

---

## 6. Sketch Notes

> Guia detalhado em [sketch-notes.md](sketch-notes.md)

**Quando usar:** Explicar conceitos complexos de forma leve, gerar alto salvamento, diferenciar visualmente.

**Características:**
- Estilo hand-drawn (fontes manuscritas, bordas irregulares)
- Ícones desenhados à mão (setas, estrelas, balões)
- Fundo tipo papel/caderno
- Mistura de texto e ilustrações simples
- Sensação de "anotação pessoal"

---

## 7. Minimalista/Clean

**Quando usar:** Conteúdo denso que precisa de respiro visual, público premium/corporativo.

**Estrutura:** Flexível — adapta qualquer formato acima.

**Regras visuais:**
- Máximo 20 palavras por slide
- Muito espaço em branco (60%+ do slide vazio)
- 1-2 cores no máximo
- Tipografia como elemento visual principal
- Sem ícones decorativos — só texto

**HTML/CSS exemplo:**
```html
<div style="width:1080px;height:1080px;background:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:120px;font-family:'Inter',sans-serif;text-align:center;">
  <p style="font-size:22px;color:#B2BEC3;font-weight:500;letter-spacing:4px;text-transform:uppercase;margin-bottom:32px;">
    a verdade é
  </p>
  <h2 style="font-size:52px;font-weight:900;color:#2D3436;line-height:1.3;">
    Quem não aparece,<br>não é lembrado.
  </h2>
  <div style="width:60px;height:4px;background:#6C5CE7;margin-top:40px;border-radius:2px;"></div>
</div>
```

---

## 8. Bold/Impactante

**Quando usar:** Parar o scroll, gerar compartilhamento, posicionamento forte.

**Regras visuais:**
- Fontes GRANDES (60px+ no título)
- Cores vibrantes e contrastantes
- Fundos escuros com texto claro (ou vice-versa)
- 1 frase por slide — máximo 10 palavras
- Pode usar degradê ou cores neon
- Texto centralizado, sem distrações

**HTML/CSS exemplo:**
```html
<div style="width:1080px;height:1080px;background:linear-gradient(135deg,#E91E63,#FF5722);display:flex;justify-content:center;align-items:center;padding:80px;font-family:'Inter',sans-serif;text-align:center;">
  <h1 style="font-size:72px;font-weight:900;color:#fff;line-height:1.2;text-shadow:0 4px 20px rgba(0,0,0,0.3);">
    Pare de pedir<br>permissão para<br>crescer.
  </h1>
</div>
```

---

## 9. Infográfico

**Quando usar:** Apresentar dados, estatísticas, comparações — gera alto salvamento.

**Estrutura (5-8 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | Título + dado principal |
| 2-6 | 1 dado/estatística por slide com visual |
| 7 | Conclusão/insight |
| 8 | CTA |

**Regras visuais:**
- Números ENORMES como elemento visual (80px+)
- Barras, círculos de progresso, ícones de dados
- Fonte do dado sempre visível (credibilidade)
- Paleta consistente — 2-3 cores

**HTML/CSS exemplo:**
```html
<div style="width:1080px;height:1080px;background:#2D3436;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:80px;font-family:'Inter',sans-serif;text-align:center;">
  <p style="font-size:24px;color:#B2BEC3;font-weight:500;margin-bottom:16px;">Sabia que</p>
  <p style="font-size:140px;font-weight:900;color:#00CEC9;line-height:1;">73%</p>
  <p style="font-size:32px;color:#DFE6E9;font-weight:600;margin-top:16px;line-height:1.4;">
    dos brasileiros compram<br>por indicação nas redes sociais
  </p>
  <p style="font-size:18px;color:#636E72;margin-top:40px;">Fonte: Opinion Box, 2024</p>
</div>
```

---

## 10. Quote/Citação

**Quando usar:** Inspirar, gerar compartilhamento, preencher calendário editorial.

**Estrutura (3-5 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 | Frase de impacto |
| 2 | Contexto ou reflexão |
| 3 | Sua interpretação/aplicação |
| 4 | CTA |

**Regras visuais:**
- Aspas grandes decorativas ("") como elemento visual
- Autor/fonte abaixo da citação
- Tipografia serif para elegância ou sans-serif bold para impacto
- Fundo sólido ou textura sutil

---

## 11. Problema → Solução

**Quando usar:** Vender produto/serviço de forma indireta, gerar identificação.

**Estrutura (7-10 slides):**

| Slide | Conteúdo |
|-------|----------|
| 1 (Capa) | Pergunta provocativa sobre a dor |
| 2-3 | Descrição do problema (gerar identificação) |
| 4 | "Mas e se existisse uma forma de..." |
| 5-8 | Solução em passos |
| 9 | Prova/resultado |
| 10 | CTA |

**Fórmulas de capa BR:**
- "Cansado de [dor]?"
- "Por que [problema] continua acontecendo?"
- "Isso está destruindo seu [X] — e você nem percebe"

---

## 12. Passo a Passo Visual

**Quando usar:** Tutoriais de ferramentas, receitas, processos visuais.

**Estrutura:** 1 ação por slide com captura de tela ou ilustração.

**Regras visuais:**
- Numeração clara (Passo 1, Passo 2...)
- Screenshot ou mockup ocupando 60% do slide
- Seta/destaque apontando para o elemento importante
- Instrução curta abaixo (máx 1 linha)
