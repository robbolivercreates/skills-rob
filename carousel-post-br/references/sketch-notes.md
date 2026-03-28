# Guia Completo: Estilo Sketch Notes para Carrosséis

## Índice

1. [O que são Sketch Notes](#o-que-são-sketch-notes)
2. [Elementos Visuais Essenciais](#elementos-visuais-essenciais)
3. [Técnica Simplificada de Criação](#técnica-simplificada-de-criação)
4. [Templates HTML/CSS Prontos](#templates-htmlcss-prontos)
5. [Vocabulário Visual (Ícones Hand-Drawn em CSS)](#vocabulário-visual)
6. [Quando Usar vs Não Usar](#quando-usar-vs-não-usar)

---

## O que são Sketch Notes

Sketch notes são anotações visuais que combinam texto, desenhos simples, setas e containers para comunicar ideias. No formato carrossel, simulam a sensação de "caderno pessoal" — como se alguém tivesse anotado as ideias à mão.

**Por que funcionam:**
- Parecem autênticos e pessoais (anti-template)
- Facilitam compreensão de conceitos complexos
- Geram alto salvamento (as pessoas querem "guardar a anotação")
- Se destacam no feed por serem visualmente diferentes

---

## Elementos Visuais Essenciais

### 1. Fundo
- Papel branco levemente texturizado
- Papel craft (bege `#F5E6D3`)
- Quadriculado sutil (grid de caderno)
- Pautado (linhas de caderno)

### 2. Tipografia
Usar fontes que simulam escrita à mão:
- **Google Fonts:** Caveat, Patrick Hand, Kalam, Indie Flower, Architects Daughter
- **Peso:** Variar entre regular e bold para hierarquia
- **Tamanho:** Títulos 48-60px, corpo 28-36px

### 3. Containers (caixas de conteúdo)
- Retângulos com bordas irregulares (border-radius variado)
- Balões de fala/pensamento
- Banners/fitas (ribbon)
- Nuvens
- Post-its (quadrados amarelos inclinados)

### 4. Conectores
- Setas desenhadas à mão (curvas, não retas)
- Linhas pontilhadas
- Caminhos curvos entre elementos

### 5. Ícones Simples
- Lâmpada 💡 (ideia)
- Estrela ⭐ (destaque)
- Seta circular 🔄 (processo)
- Check ✓ (confirmação)
- X ✗ (negação)
- Coração (importante)
- Raio ⚡ (insight)

### 6. Destaques
- Sublinhado irregular (wavy underline)
- Círculo ao redor de palavra-chave
- Highlight amarelo (marca-texto)
- Caixa alta para ênfase

---

## Técnica Simplificada de Criação

### Princípio: Imperfeição Proposital
Sketch notes funcionam PORQUE parecem imperfeitos. Não tente alinhar tudo perfeitamente.

### Passo a Passo

1. **Definir o conteúdo** — Escrever todos os pontos antes de "desenhar"
2. **Escolher o layout** — Esquema de posicionamento dos elementos no slide
3. **Hierarquizar** — Título grande > subtítulo médio > corpo pequeno
4. **Adicionar containers** — Agrupar informações relacionadas em caixas
5. **Conectar** — Usar setas entre conceitos relacionados
6. **Decorar** — Adicionar ícones, sublinhados e destaques por último

### Layouts Comuns

**Layout Central:**
```
┌─────────────────────┐
│                     │
│    ┌───────────┐    │
│    │  TÍTULO   │    │
│    └───────────┘    │
│   /      |      \   │
│  📦      📦      📦 │
│ ponto1  ponto2  ponto3
│                     │
└─────────────────────┘
```

**Layout Fluxo:**
```
┌─────────────────────┐
│ TÍTULO              │
│                     │
│ [caixa 1] ──→       │
│        [caixa 2] ──→│
│              [caixa 3]
│                     │
└─────────────────────┘
```

**Layout Lista Visual:**
```
┌─────────────────────┐
│ TÍTULO              │
│ ─────────           │
│ ★ item 1            │
│ ★ item 2            │
│ ★ item 3            │
│                     │
│ 💡 insight final    │
└─────────────────────┘
```

---

## Templates HTML/CSS Prontos

### Template 1: Slide de Conteúdo — Fundo Caderno

```html
<div style="width:1080px;height:1080px;background:#FFFEF7;background-image:repeating-linear-gradient(0deg,transparent,transparent 39px,#E8E4DC 39px,#E8E4DC 40px);display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Caveat',cursive;position:relative;">
  <!-- Margem vermelha do caderno -->
  <div style="position:absolute;left:100px;top:0;bottom:0;width:2px;background:#E74C3C;opacity:0.3;"></div>

  <h2 style="font-size:56px;font-weight:700;color:#2D3436;transform:rotate(-1deg);margin-bottom:32px;">
    3 formas de validar sua ideia
  </h2>

  <div style="background:#FFF9C4;padding:24px 32px;border-radius:4px 16px 4px 16px;transform:rotate(0.5deg);margin-bottom:20px;box-shadow:2px 3px 8px rgba(0,0,0,0.08);">
    <p style="font-size:34px;color:#2D3436;">
      ⭐ <strong>Converse com 10 pessoas</strong> que teriam o problema
    </p>
  </div>

  <div style="background:#C8E6C9;padding:24px 32px;border-radius:16px 4px 16px 4px;transform:rotate(-0.3deg);margin-bottom:20px;box-shadow:2px 3px 8px rgba(0,0,0,0.08);">
    <p style="font-size:34px;color:#2D3436;">
      ⭐ <strong>Crie uma landing page</strong> e meça o interesse
    </p>
  </div>

  <div style="background:#BBDEFB;padding:24px 32px;border-radius:4px 16px 4px 16px;transform:rotate(0.7deg);box-shadow:2px 3px 8px rgba(0,0,0,0.08);">
    <p style="font-size:34px;color:#2D3436;">
      ⭐ <strong>Venda antes de construir</strong> — pré-venda valida demanda
    </p>
  </div>

  <!-- Seta decorativa -->
  <p style="font-size:40px;color:#E74C3C;position:absolute;bottom:60px;right:80px;transform:rotate(-5deg);">
    isso aqui é ouro! ↑
  </p>
</div>
```

### Template 2: Capa Sketch Notes

```html
<div style="width:1080px;height:1080px;background:#F5E6D3;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:80px;font-family:'Caveat',cursive;position:relative;">
  <!-- Fita adesiva decorativa no topo -->
  <div style="position:absolute;top:40px;left:50%;transform:translateX(-50%) rotate(2deg);width:180px;height:40px;background:rgba(255,235,150,0.7);border-radius:2px;"></div>

  <div style="border:3px dashed #8D6E63;border-radius:8px;padding:60px;text-align:center;transform:rotate(-1deg);">
    <p style="font-size:28px;color:#8D6E63;margin-bottom:16px;">📓 minhas anotações sobre</p>
    <h1 style="font-size:64px;font-weight:700;color:#3E2723;line-height:1.2;margin-bottom:24px;">
      Como criar<br>conteúdo que<br>vende
    </h1>
    <p style="font-size:30px;color:#5D4037;text-decoration:underline wavy #E74C3C;text-underline-offset:8px;">
      (sem ser chato)
    </p>
  </div>

  <p style="font-size:26px;color:#8D6E63;position:absolute;bottom:60px;right:80px;">
    deslize → → →
  </p>
</div>
```

### Template 3: Slide com Containers e Setas

```html
<div style="width:1080px;height:1080px;background:#FFFEF7;display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Caveat',cursive;position:relative;">
  <h2 style="font-size:48px;font-weight:700;color:#2D3436;text-align:center;margin-bottom:48px;text-decoration:underline wavy #6C5CE7;text-underline-offset:12px;">
    O funil simplificado
  </h2>

  <!-- Funil visual -->
  <div style="display:flex;flex-direction:column;align-items:center;gap:16px;">
    <div style="background:#BBDEFB;padding:20px 60px;border-radius:40px;transform:rotate(-1deg);width:80%;text-align:center;">
      <p style="font-size:36px;color:#1565C0;font-weight:700;">👀 ATENÇÃO</p>
      <p style="font-size:26px;color:#1565C0;">Reels, carrosséis, stories</p>
    </div>

    <p style="font-size:48px;transform:rotate(5deg);">↓</p>

    <div style="background:#C8E6C9;padding:20px 48px;border-radius:40px;transform:rotate(0.5deg);width:65%;text-align:center;">
      <p style="font-size:36px;color:#2E7D32;font-weight:700;">🤝 CONEXÃO</p>
      <p style="font-size:26px;color:#2E7D32;">DMs, comentários, lives</p>
    </div>

    <p style="font-size:48px;transform:rotate(-3deg);">↓</p>

    <div style="background:#FFF9C4;padding:20px 36px;border-radius:40px;transform:rotate(-0.5deg);width:50%;text-align:center;">
      <p style="font-size:36px;color:#F57F17;font-weight:700;">💰 CONVERSÃO</p>
      <p style="font-size:26px;color:#F57F17;">Link, DM, lançamento</p>
    </div>
  </div>

  <p style="font-size:28px;color:#E74C3C;position:absolute;bottom:50px;left:80px;transform:rotate(-3deg);">
    ← começa por aqui!
  </p>
</div>
```

### Template 4: Slide Mito vs Realidade — Sketch Style

```html
<div style="width:1080px;height:1080px;background:#FFFEF7;background-image:repeating-linear-gradient(0deg,transparent,transparent 39px,#E8E4DC 39px,#E8E4DC 40px);display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Caveat',cursive;gap:40px;">
  <div style="background:#FFCDD2;padding:28px 36px;border-radius:4px 20px 4px 20px;transform:rotate(-0.5deg);border-left:6px solid #E74C3C;">
    <p style="font-size:28px;color:#C62828;font-weight:700;margin-bottom:8px;">✗ MITO</p>
    <p style="font-size:36px;color:#3E2723;">
      "Preciso postar todo dia pra crescer"
    </p>
  </div>

  <p style="font-size:60px;text-align:center;transform:rotate(5deg);">↕</p>

  <div style="background:#C8E6C9;padding:28px 36px;border-radius:20px 4px 20px 4px;transform:rotate(0.5deg);border-left:6px solid #2E7D32;">
    <p style="font-size:28px;color:#2E7D32;font-weight:700;margin-bottom:8px;">✓ REALIDADE</p>
    <p style="font-size:36px;color:#3E2723;">
      3 posts <u>estratégicos</u> por semana > 7 posts sem propósito
    </p>
  </div>

  <p style="font-size:26px;color:#8D6E63;text-align:right;transform:rotate(-2deg);">
    qualidade > quantidade, sempre! ⭐
  </p>
</div>
```

### Template 5: CTA Sketch Notes

```html
<div style="width:1080px;height:1080px;background:#F5E6D3;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:80px;font-family:'Caveat',cursive;text-align:center;position:relative;">
  <p style="font-size:36px;color:#5D4037;margin-bottom:32px;">
    se essas anotações te ajudaram...
  </p>

  <div style="border:3px solid #3E2723;border-radius:50%;width:200px;height:200px;display:flex;justify-content:center;align-items:center;transform:rotate(-3deg);margin-bottom:32px;">
    <p style="font-size:48px;font-weight:700;color:#3E2723;">SALVA<br>💾</p>
  </div>

  <p style="font-size:40px;color:#3E2723;font-weight:700;line-height:1.4;">
    e <u style="text-decoration-color:#E74C3C;">compartilha</u> com alguém<br>que precisa dessas dicas
  </p>

  <p style="font-size:26px;color:#8D6E63;position:absolute;bottom:60px;">
    @seuarroba ✏️
  </p>
</div>
```

---

## Vocabulário Visual

### Elementos CSS para Efeito Hand-Drawn

**Bordas irregulares:**
```css
border-radius: 4px 16px 4px 16px; /* alterna valores */
```

**Rotação leve (parecer "colado à mão"):**
```css
transform: rotate(-1deg); /* entre -3deg e 3deg */
```

**Sublinhado ondulado:**
```css
text-decoration: underline wavy #cor;
text-underline-offset: 8px;
```

**Sombra de "adesivo":**
```css
box-shadow: 2px 3px 8px rgba(0,0,0,0.08);
```

**Fundo de caderno pautado:**
```css
background-image: repeating-linear-gradient(
  0deg, transparent, transparent 39px,
  #E8E4DC 39px, #E8E4DC 40px
);
```

**Fundo quadriculado:**
```css
background-image:
  linear-gradient(rgba(0,0,0,0.05) 1px, transparent 1px),
  linear-gradient(90deg, rgba(0,0,0,0.05) 1px, transparent 1px);
background-size: 40px 40px;
```

**Post-it:**
```css
background: #FFF9C4;
padding: 24px 32px;
transform: rotate(2deg);
box-shadow: 2px 3px 8px rgba(0,0,0,0.1);
```

### Paleta Sketch Notes
| Elemento | Cor | Hex |
|----------|-----|-----|
| Fundo papel | Creme | `#FFFEF7` |
| Fundo craft | Bege | `#F5E6D3` |
| Texto principal | Marrom escuro | `#3E2723` |
| Texto secundário | Marrom médio | `#5D4037` |
| Destaque 1 | Vermelho | `#E74C3C` |
| Destaque 2 | Azul | `#1565C0` |
| Destaque 3 | Verde | `#2E7D32` |
| Post-it | Amarelo | `#FFF9C4` |
| Highlight | Rosa claro | `#FFCDD2` |
| Highlight | Verde claro | `#C8E6C9` |
| Highlight | Azul claro | `#BBDEFB` |

---

## Quando Usar vs Não Usar

### ✅ Usar Sketch Notes quando:
- Explicar conceitos, frameworks, funis ou processos
- Conteúdo educativo que precisa parecer "acessível"
- Público casual/criativo
- Diferenciar-se de concorrentes com design polido demais
- Resumos de livros, palestras, cursos

### ❌ Não usar quando:
- Público corporativo formal (B2B enterprise)
- Conteúdo que requer credibilidade visual séria (finanças, saúde)
- Muitos dados numéricos (infográfico é melhor)
- Antes/depois com fotos reais
- Marca premium/luxo
