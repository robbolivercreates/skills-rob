# Playbook de CTA para Carrosséis — Mercado BR

## Índice

1. [Tipos de CTA por Objetivo](#tipos-de-cta-por-objetivo)
2. [Posicionamento](#posicionamento)
3. [Fórmulas de Copy](#fórmulas-de-copy)
4. [Gatilhos Mentais Adaptados ao BR](#gatilhos-mentais-adaptados-ao-br)
5. [Slide de CTA — Templates HTML/CSS](#slide-de-cta--templates-htmlcss)

---

## Tipos de CTA por Objetivo

### Engajamento (Comentários)
- "Comenta aqui qual foi o seu favorito"
- "Qual desses você já aplica? Conta nos comentários"
- "Marca alguém que precisa ver isso"
- "Concorda? Comenta SIM ou NÃO"
- "Já passou por isso? Me conta sua experiência"

### Salvamento
- "Salva esse post pra consultar depois"
- "Guarda esse carrossel — você vai precisar"
- "Salva antes que suma do seu feed"

### Compartilhamento
- "Envia pra aquele amigo que precisa ouvir isso"
- "Compartilha nos stories se fez sentido pra você"
- "Manda pra quem tá passando por isso"

### Seguir
- "Segue pra mais conteúdo como esse"
- "Se esse post te ajudou, me segue pra não perder os próximos"
- "Ativa o sininho 🔔 pra não perder nada"

### Conversão (Link/Venda)
- "Link na bio pra [benefício]"
- "Quer [resultado]? Chama no DM"
- "Vagas abertas — link nos stories"
- "Comenta 'EU QUERO' que te envio o material"

### Duplo CTA (Engajamento + Ação)
- "Salva + comenta qual dica foi mais útil"
- "Compartilha + segue pra parte 2"
- "Marca alguém + salva pra depois"

---

## Posicionamento

### Estratégia Padrão
```
Slide 1-8: Conteúdo de valor
Slide 9:   Resumo/reflexão final + micro-CTA
Slide 10:  CTA principal (slide dedicado)
```

### Estratégia de CTA Distribuído
Usar quando o carrossel é longo (10+ slides):
```
Slide 1:     Capa com gancho
Slide 5-6:   Micro-CTA intermediário ("Salva esse post")
Slide final:  CTA principal forte
```

### Micro-CTAs Intermediários
Inserir discretamente no canto inferior ou entre seções:
- "↓ Continua deslizando"
- "Deslize →"
- "Ainda tem mais..."
- Seta visual (→) ou indicador de progresso (3/10)

### Regras de Posicionamento
1. **Nunca coloque CTA no slide 1** — o primeiro slide é 100% gancho
2. **CTA principal sempre no último slide** — é onde o leitor decide agir
3. **Micro-CTAs a partir do slide 3** — quando o leitor já está engajado
4. **Indicador de slide** (ex: "3/10") incentiva deslizar até o final

---

## Fórmulas de Copy

### Para o Slide de CTA Final

**Fórmula 1: Valor + Ação**
```
Gostou desse conteúdo?
[CTA específico]
```

**Fórmula 2: Resultado + Urgência**
```
Se você quer [resultado desejado],
[ação] agora antes que [escassez].
```

**Fórmula 3: Reciprocidade**
```
Eu demorei [tempo/esforço] pra aprender isso.
Você recebeu de graça em 10 slides.
Retribui com um [salvar/compartilhar/seguir]? 🙏
```

**Fórmula 4: Provocação**
```
Agora você tem duas opções:
1. Continuar fazendo do mesmo jeito
2. [Ação do CTA]

Qual vai ser?
```

**Fórmula 5: Comunidade**
```
+[número] pessoas já [ação].
Falta só você.
[CTA]
```

---

## Gatilhos Mentais Adaptados ao BR

### Prova Social
- "Mais de 10 mil pessoas já baixaram"
- "O método que [personalidade BR] usa"
- Números reais > números inflados (brasileiro desconfia)

### Escassez
- "Só até sexta"
- "Últimas X vagas"
- Funciona melhor com prazo específico (dia/hora)

### Reciprocidade
- "Te entreguei [valor] de graça, agora..."
- Muito eficaz no BR — cultura de troca

### Autoridade
- Mencionar resultados concretos (R$, %, tempo)
- Nome de clientes/empresas conhecidas
- "Testado em +500 alunos"

### Pertencimento
- "Entra pro grupo de [identidade]"
- "Faz parte da comunidade de quem [ação]"
- Brasileiro valoriza grupo/comunidade

### Curiosidade
- "O segredo que ninguém conta"
- "A técnica escondida por trás de..."
- Loop aberto no penúltimo slide → CTA no último

---

## Slide de CTA — Templates HTML/CSS

### CTA Minimalista
```html
<div style="width:1080px;height:1080px;background:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:100px;font-family:'Inter',sans-serif;text-align:center;">
  <p style="font-size:28px;color:#B2BEC3;margin-bottom:24px;">Gostou desse conteúdo?</p>
  <h2 style="font-size:48px;font-weight:900;color:#2D3436;line-height:1.3;margin-bottom:40px;">
    Salva, compartilha<br>e segue pra mais.
  </h2>
  <div style="display:flex;gap:24px;font-size:40px;">
    <span>💾</span><span>📤</span><span>➕</span>
  </div>
  <p style="font-size:20px;color:#636E72;margin-top:48px;">@seuarroba</p>
</div>
```

### CTA Bold com Ação
```html
<div style="width:1080px;height:1080px;background:#6C5CE7;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:80px;font-family:'Inter',sans-serif;text-align:center;">
  <h2 style="font-size:44px;font-weight:800;color:#fff;line-height:1.4;margin-bottom:40px;">
    Quer o guia completo<br>com todos os templates?
  </h2>
  <div style="background:#fff;color:#6C5CE7;font-size:28px;font-weight:800;padding:20px 48px;border-radius:60px;">
    Comenta "EU QUERO" 👇
  </div>
  <p style="font-size:22px;color:rgba(255,255,255,0.7);margin-top:32px;">
    Que eu te envio no DM
  </p>
</div>
```

### CTA com Prova Social
```html
<div style="width:1080px;height:1080px;background:#1A1A2E;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:80px;font-family:'Inter',sans-serif;text-align:center;">
  <p style="font-size:80px;font-weight:900;color:#00CEC9;">+12.000</p>
  <p style="font-size:28px;color:#DFE6E9;margin-top:8px;margin-bottom:48px;">
    pessoas já aplicam esse método
  </p>
  <h2 style="font-size:40px;font-weight:800;color:#fff;line-height:1.4;">
    Segue pra não perder<br>a parte 2 amanhã
  </h2>
  <p style="font-size:20px;color:#636E72;margin-top:40px;">@seuarroba</p>
</div>
```

### CTA Duplo (Salva + Comenta)
```html
<div style="width:1080px;height:1080px;background:#FAFAFA;display:flex;flex-direction:column;justify-content:center;padding:80px;font-family:'Inter',sans-serif;">
  <h2 style="font-size:40px;font-weight:900;color:#2D3436;text-align:center;margin-bottom:48px;">
    Se esse post te ajudou:
  </h2>
  <div style="display:flex;flex-direction:column;gap:24px;">
    <div style="display:flex;align-items:center;gap:20px;background:#fff;padding:28px 36px;border-radius:16px;box-shadow:0 2px 12px rgba(0,0,0,0.06);">
      <span style="font-size:36px;">💾</span>
      <div>
        <p style="font-size:26px;font-weight:700;color:#2D3436;">Salva</p>
        <p style="font-size:20px;color:#636E72;">pra consultar quando precisar</p>
      </div>
    </div>
    <div style="display:flex;align-items:center;gap:20px;background:#fff;padding:28px 36px;border-radius:16px;box-shadow:0 2px 12px rgba(0,0,0,0.06);">
      <span style="font-size:36px;">💬</span>
      <div>
        <p style="font-size:26px;font-weight:700;color:#2D3436;">Comenta</p>
        <p style="font-size:20px;color:#636E72;">qual dica foi mais útil pra você</p>
      </div>
    </div>
    <div style="display:flex;align-items:center;gap:20px;background:#fff;padding:28px 36px;border-radius:16px;box-shadow:0 2px 12px rgba(0,0,0,0.06);">
      <span style="font-size:36px;">📤</span>
      <div>
        <p style="font-size:26px;font-weight:700;color:#2D3436;">Compartilha</p>
        <p style="font-size:20px;color:#636E72;">com alguém que precisa ver isso</p>
      </div>
    </div>
  </div>
</div>
```
