# BRIEF — Aula 05 de Linguagem de Marcação · "Cores e CSS em arquivo separado"

Você é um motion designer + dev front-end sênior. Vai escrever UMA PARTE de uma apresentação de aula em HTML/CSS/JS.
Público: adolescentes de 16–17 anos, muitos ali obrigados, com quase nenhum conhecimento de computador além de usar celular. A apresentação precisa ser mais interessante que o TikTok: cada slide é uma CENA animada, nunca "título + bullets".

Pasta: `C:\Users\Igor\Desktop\slides\lm-aula-05\`. Leia antes: `ROTEIRO.md` (sua parte e o exemplo do Brasa Burger), `src/base.css` (classes prontas da identidade). Referência de qualidade e de padrão de código: a aula anterior em `..\lm-aula-04\parts\` (a.html/a.css/a.js etc.) — veja como os slides foram escritos, mas NÃO copie a identidade dela (aquela era "camarim"; esta é "loja de tintas").

## Regras ABSOLUTAS
1. **Palco 1600×900.** Cada slide é `<section class="slide liso" id="ID" data-nome="Nome curto">`. Todo filho direto de `.slide` é `position:absolute` (o motor já faz isso) — posicione com left/top/width em px. Margem lateral 96px. NADA pode passar de 1600×900.
2. **Tema claro.** Fundo papel (#F0F0EC). Texto escuro, contraste alto. Nunca fundo escuro de slide inteiro.
3. **ZERO emoji.** Ícones = SVG inline desenhado por você, ou formas em CSS.
4. **Pouco texto**: no máximo ~25 palavras por slide, uma ideia por slide. Corpo de texto ≥ 26px. Títulos curtos e gigantes.
5. **O aluno já sabe** (aulas 01–04): site, servidor, navegador, arquivo, pasta, extensão, DEV CODE, salvar (Ctrl+S; o Live Server atualiza sozinho); HTML, tag, elemento, h1–h6, `<br>`, comentário, F12; aninhamento, esqueleto (`<!DOCTYPE html>`, html, head, body, title, meta), atributo nome="valor"; `<p>`, strong/b, em/i, mark, sub/sup, code, blockquote, small, del/ins, `<hr>`, `<span>`, entidades; CSS, `<style>` no head, regra, seletor de tag, propriedade, valor, `color`, `background-color`, `font-size` em px, `text-align`, cores por NOME (red, tomato, wheat…). Página de exemplo: `sobre.html` do Brasa Burger.
   **Termos novos desta aula:** pixel, RGB, `rgb()`, 0–255, hexadecimal `#RRGGBB`, `rgba()` e alfa, `hsl()` (tom, saturação, luminosidade), psicologia das cores, contraste (4.5:1, WCAG), CSS inline (atributo `style`), interno (`<style>`), externo (arquivo `.css`), `<link rel="stylesheet" href="css/style.css">`, caminho de arquivo (só "pasta/arquivo").
   **PROIBIDO:** classe, id, cascata/especificidade explicada, margin/padding/borda/box model, font-family, listas, links `<a>` (é a próxima aula), imagens, tabelas, unidades além de px, Emmet/autocomplete/snippet, logos ou nomes de marcas reais. Editor é sempre **DEV CODE** (menus só Arquivo e Terminal), nunca "VS Code".
   **FATO DO DEV CODE:** o projeto HTML já vem com `css/style.css` (vazio) e o `index.html` com este esqueleto (o `<link>` JÁ ESTÁ lá):
```
<!DOCTYPE html>
<html lang="pt-BR">
<head>
	<meta charset="UTF-8">
	<meta name="viewport" content="width=device-width, initial-scale=1.0">
	<title>Brasa Burger</title>
	<link rel="stylesheet" href="css/style.css">
</head>
<body>

	<script src="js/script.js"></script>
</body>
</html>
```
   **FATO DO CHROME:** no F12 (aba Elements, painel Styles), cada valor de cor tem um quadradinho; clicar nele abre o seletor de cor com conta-gotas.
   O DEV CODE faz uma **pergunta de múltipla escolha antes de executar** (ex.: "o que o seletor `p` seleciona?") — pode aparecer em mock (pop-up claro, acento vermelho #D7141D).
6. **Tom**: adulto, direto, com humor. Nada infantil, nada de "galera!!". Sem foto de pessoa real, sem logo de marca registrada.
7. **Precisão**: não invente fato. RGB vai de 0 a 255; hex usa 0–9 e A–F, 2 dígitos por canal, FF = 255; alfa de 0 a 1; H de 0 a 360, S e L em %; contraste mínimo WCAG AA para texto comum = 4.5:1. tomato = #FF6347 = rgb(255, 99, 71) = hsl(9, 100%, 64%). Psicologia das cores: diga 'costuma passar', não é regra científica.
8. **Nunca copie o mecanismo do motor** (navegação, escala, HUD). Ele já existe: `/deck/deck.js` e `/deck/deck.css`.
9. Escreva APENAS nos seus 3 arquivos: `parts/X.html`, `parts/X.css`, `parts/X.js` (X = sua letra). Não edite nenhum outro arquivo.
10. Todo seletor CSS deve começar pelo id do slide (`#capa .algo {}`) para não vazar entre partes. Keyframes com prefixo da sua letra (`@keyframes a-voa`). Classes novas com prefixo da letra (`a-espelho`).

## Recursos do motor (use muito)
- Entradas ao entrar no slide: `.en` (sobe), `.enx` (da esquerda), `.enr` (da direita), `.zoom`, `.pop`, `.carimbo`, `.cortina`, `.sobe`, `.glitch`; contínuas `.flutua`, `.gira`; SVG com `.desenha`. Escalone com `style="--d:300"` (ms).
- Passos: `data-s="1"`, `data-s="2"`… o elemento aparece quando o professor aperta →. Quando ligado ganha a classe `.on` — anime filhos com `#id [data-s].on .x { animation: … }`.
- `data-conta="56"` contador · `data-digita="texto" data-atraso="600"` máquina de escrever · `data-scr` embaralha letras.
- JS por slide: `Deck.on('id', { entra(slide){ … }, sai(slide){ … } })` — SEMPRE limpe timers no `sai` e reinicie tudo no `entra` (a animação precisa recomeçar quando voltar ao slide). Evento `addEventListener('deck:passo', e => { e.detail.slide, e.detail.passo })`.
- Dinâmicas do motor (teclas): **G** placar, **R** roleta, **T** cronômetro, **V** votação 3-2-1. Quando o roteiro pede: `<div class="din"><b>V</b>votação</div>`.
- Seu JS roda dentro de uma IIFE própria, depois do deck.js. Sem dependências externas. Sem erros de console (um erro quebra a aula inteira).

## Identidade desta aula: "LOJA DE TINTAS" (classes em src/base.css)
Balcão de loja de tintas: leque/cartela de amostras (`.amo` com `--c` e `<i>` cor, `<b>` nome, `<code>` código), latas com etiqueta de código (desenhe em CSS/SVG), máquina de mistura, conta-gotas, três lanternas `.lant` (`--c:var(--r)` / `var(--g)` / `var(--b)`) para a luz RGB. Feixes de luz = círculos com `mix-blend-mode: screen` sobre fundo claro NÃO funcionam bem: use sobreposição desenhada (círculos com as cores resultantes calculadas) ou `mix-blend-mode: multiply` só se ficar correto — confira no print. Etiquetas penduradas `.etq` (`<b>` rótulo), carimbos `.k-carimbo`/`.ok`, cards `.nb`. Código em `<pre class="k-cod">`: HTML `.k-tg .k-at .k-vl .k-ct .k-cm .k-en`; CSS `.k-sl .k-pr .k-va .k-ch`. Mocks `.dc` (+`.dc-top/.dc-tab/.dc-ed/.dc-status`) e `.nav` (+`.nav-abas/.nav-aba/.nav-bar/.nav-pg`). Títulos `.tt` (`<em>` laranja), `.sub`, capítulo `.ato-n/.ato-t/.ato-s`, pergunta `.pg`, `.din`, `.k-tt` para tag em título. Paleta: `--acento` #E4572E, `--r --g --b`, `--azul`, `--verm`, `--verde`, `--mt`, `--ink`, `--madeira`.

**REGRA DE NOMES:** o motor `/deck/deck.css` já define classes genéricas (ex.: `.cod`, `.card`, `.lista`). NUNCA crie classe com nome genérico solto. Código HTML/CSS exibido NUNCA pode aparecer em maiúsculas: confira `text-transform` e `letter-spacing` herdados. Para mostrar `<` e `>` dentro do seu HTML use `&lt;` e `&gt;`; para mostrar uma entidade literal (ex.: o texto `&lt;`) escreva `&amp;lt;`.

## Lições das aulas anteriores (não repita)
- Títulos começam em `top` ≥ 92px (o HUD ocupa o topo) e nada encosta no HUD.
- `h1/h2/p` já vêm com `margin:0`. Não confie em margem padrão.
- Nunca deixe dois textos se sobrepondo: confira a altura real de títulos de 2 linhas antes de posicionar o que vem embaixo.
- Nenhuma tela escura, nem como efeito final. Texto nunca branco sobre fundo claro.
- Corpo de texto ≥ 26px. Labels de mock ≥ 17px.
- (Revisão da aula 04) Nada de enfeite sem função: rabiscos, elipses soltas, aspas gigantes, objetos que ficam parados na borda depois da animação. Se um desenho não explica nada, não desenhe.
- (Revisão da aula 04) Etiqueta `.etq` precisa de `position:absolute` + left/top explícitos (o display inline-block dela não deve ficar empurrando nada). Nada pode passar da direita em 1504px (a barra de dinâmicas do motor fica ali).
- (Revisão da aula 04) Passos controlados por JS precisam funcionar apertando → de verdade (evento `deck:passo`). Teste voltando e avançando: o estado tem que reiniciar.
- (Revisão da aula 04) Escala tem que ser verdadeira: se o slide diz "56px" ou "0 a 255", o desenho obedece.

## Imagem disponível
`img/loja.jpg` (balcão de loja de tintas com leque de amostras e latas à direita, metade esquerda parede clara para texto). Pode não existir ainda: use `onerror="this.style.display='none'"` e garanta que o slide funcione sem ela.

## Pré-visualização
Servidor local: `http://127.0.0.1:8790/lm-aula-05/` (o `/deck/` vem do site). Depois de `python src/monta.py`, abra `http://127.0.0.1:8790/lm-aula-05/#ID-DO-SLIDE` se você tiver como abrir/fotografar o navegador (headless Chrome/Edge serve: `msedge --headless --screenshot=... --window-size=1600,900 URL`).

## Revisão obrigatória antes de terminar
Abra cada slide seu e confira com todos os `data-s` ligados: nada fora de 1600×900, nada sobreposto, nenhum elemento vazio ou "quebrado", nenhuma seta apontando para o lugar errado, nenhum elemento estourando o card que o contém, console sem erro.

## Entrega
Ao terminar, rode `python src/monta.py` (na pasta lm-aula-05) e confirme que não deu erro. Responda só "PRONTO X" com a lista de ids criados e qualquer ponto em que ficou em dúvida.
