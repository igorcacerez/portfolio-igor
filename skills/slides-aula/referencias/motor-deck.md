# O motor do deck (`motor/deck.js` + `motor/deck.css`)

Cópia do motor em produção. A fonte da verdade fica no repositório `portfolio-igor`, em `public/deck/`, publicado em `https://igorcacerez.com.br/deck/`. Ao mudar o motor, atualize as duas cópias e suba a versão `?v=N` (o site tem cache Cloudflare de até 4 h). Versão atual: **v=2**.

**Nunca copie o mecanismo para dentro do slide.** O deck só referencia:
```html
<link rel="stylesheet" href="/deck/deck.css?v=2">
<script src="/deck/deck.js?v=2"></script>
```
Em pré-visualização local, `scripts/serve.py` serve `/deck/` a partir de `motor/`.

## O que o motor já faz
- Escala o palco fixo **1600×900** para qualquer tela.
- Navega por teclado (→ ↓ PageDown espaço Enter / ← ↑ PageUp Backspace), passador, clique e swipe.
- Passos, corte animado entre slides com o nome do slide, HUD com progresso, visão geral (**O**), tela cheia (**F**) e laser (**L**).
- **Dinâmicas de sala** em todos os slides: **G** placar de equipes, **R** roleta de nomes, **T** cronômetro, **V** votação 3-2-1, **?** ajuda.

## Estrutura
```html
<body data-titulo="Matéria · Aula 05" data-tema="papel">
<div id="stage">
  <section class="slide liso" id="capa" data-nome="Capa" data-sem-hud> … </section>
</div>
```
- `data-tema="papel"` sempre (tema claro). `.liso` tira a grade de fundo. `data-sem-hud` esconde o HUD (use na capa e no fim).
- Todo filho direto de `.slide` é `position:absolute`: posicione com left/top/width em px. Margem lateral 96px.
- Variáveis: `--papel --papel2 --branco --tinta --tinta2 --cinza --linha --acento --acento2 --ok --frio`; fontes `--tit --txt --mono`; easing `--ease`, `--mola`. Sobrescreva no `:root` do `base.css` da aula.

## Animação
- **Entradas** ao entrar no slide: `.en` (sobe), `.enx` (da esquerda), `.enr` (da direita), `.zoom`, `.pop`, `.carimbo`, `.cortina`, `.sobe`, `.glitch`. Escalone com `style="--d:300"` (ms).
- **Contínuas**: `.flutua`, `.gira`; SVG com `.desenha` (traço sendo desenhado).
- **Passos**: `data-s="1"`, `data-s="2"`… O elemento aparece a cada →. Quando ligado, ganha `.on`. Para animar filhos: `#id [data-s].on .x { animation: … }`. Variações: `.de-baixo`, `.cresce`.
- **Atributos**:
  - `data-conta="56"` (contador; `data-mil` põe separador de milhar; `<small>` vira sufixo);
  - `data-digita="texto" data-atraso="600"` (máquina de escrever);
  - `data-scr` (embaralha letras);
  - `data-ic="codigo"` (ícone de traço: relogio, pessoas, prazo, celular, quadro, conversa, pasta, codigo, terminal, banco, nuvem, ia, raio, alvo, foguete, livro, lampada, selo, dinheiro, olho, caneta, repete, seta, ok, x; `data-corta` risca).

## JavaScript por slide
```js
Deck.on('lanternas', {
  entra(slide) { /* reinicia o estado e começa a animação */ },
  sai(slide)   { /* limpa timers e intervalos */ }
});
addEventListener('deck:passo', e => {
  const { slide, indice, passo } = e.detail;   // reage ao passo atual
});
```
- API: `Deck.ir(n, passo?)`, `Deck.proximo()`, `Deck.anterior()`, `Deck.slides`, `Deck.conta`, `Deck.digita`, `Deck.embaralha`, `Deck.W`, `Deck.H`. Eventos: `deck:entra`, `deck:passo`.
- Cada parte roda numa IIFE própria (o `monta.py` embrulha). Sem dependências externas.
- **Um erro de console quebra a aula inteira**: verifique sempre.

## Blocos prontos do motor
`.cab > .cod + .tit` (cabeçalho), `.mega`, `.destaque`, `.texto`, `.cx`/`.canto`, `.escuro` (não use: tema claro), `.grade2/3/4` + `.card` (`.icw`, `h3`, `p`), `.lista`, `.code` (`.k .s .c .f .n`), `.term-cursor`, `.chip`, `.foto > img + .tag` (Ken Burns), `.din` (selo de dinâmica: `<div class="din"><b>V</b>votação</div>`, definido no `base.css` das aulas).

Esses nomes são **reservados**. Classe nova da aula leva prefixo (`a-`, `b-`, `x-`, ou o id do slide).

## Dois jeitos de montar
1. **Arquivo único** (aula curta): copie `modelos/index-simples.html`.
2. **Em partes** (padrão para aulas de 4 h): `src/base.css` + `parts/*.html|css|js`, juntados por `scripts/monta.py`. Ver `producao-e-revisao.md`.
