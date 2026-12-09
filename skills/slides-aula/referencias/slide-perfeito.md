# Como fazer um slide perfeito

## A regra
Cada slide é uma **cena**: um objeto, um mock ou uma situação que se mexe para contar UMA ideia. Se parece PowerPoint (título + bullets + imagem do lado), falhou.

## Anatomia
- **Título-gancho** curto em `.tt` (Anton, caixa alta, ~72–84px, `top` ≥ 92px). A palavra-chave vai em `<em>` (cor de acento). Tag ou código dentro de título vai em `<code class="k-tt">` para não virar maiúscula.
- **Uma cena** no centro: mock de navegador (`.nav`), mock do editor (`.dc`), código grande (`pre.k-cod`), objetos desenhados em CSS/SVG, cartões neo-brutalistas (`.nb`: borda preta 3px + sombra dura).
- **No máximo uma frase** de apoio (`.sub`, ≥ 26px).
- **Passos** (`data-s`) para revelar na hora em que o professor fala: pergunta primeiro, resposta depois.

## Tipos de cena (varie, nunca repita o mesmo layout seguido)
| Tipo | Exemplo |
|---|---|
| Código → resultado | `pre.k-cod` à esquerda, `.nav` mostrando o que o navegador desenha à direita |
| Antes × depois | Tela dividida; o "depois" entra num passo |
| Objeto-metáfora | Lanternas RGB, odômetro hexadecimal, etiqueta de roupa pendurada, caixa de mudança |
| Número gigante | `data-conta` subindo (140 → 16.777.216) |
| Erro comum | Código errado + página quebrada + `.k-carimbo` vermelho; correção em passo com carimbo `.ok` verde |
| Quiz | 3 opções A/B/C, `.din` com V (votação), resposta destacada em passo |
| Capítulo (ato) | Número gigante `.ato-n`, título `.ato-t`, subtítulo `.ato-s` |
| Pergunta gigante | `.pg` centralizada |
| Mock da ferramenta | Pop-up do DEV CODE perguntando antes de executar |

## Motion com propósito
- Toda animação **guia o olho para a ideia**. Se não explica nada, não anima.
- Entradas escalonadas com `--d` (100–200 ms entre itens). 2–4 elementos animados por slide.
- Movimento que **conta a ideia**: lanterna acendendo, rolo pintando o fundo, régua medindo, odômetro girando, preço riscado e o novo aparecendo.
- Animações por JS **reiniciam** ao voltar ao slide (`entra` reinicia, `sai` limpa timers).
- **Escala verdadeira**: se o slide diz 56px ou 0–255, o desenho obedece.
- Easing do motor (`var(--ease)`, `var(--mola)`); nada piscando sem motivo.

## Design chamativo
- **Identidade única por aula**: um cenário-metáfora ligado ao tema (camarim para "o CSS veste o HTML", loja de tintas para cores, caixas de mudança para estrutura). Defina em `src/base.css`: paleta (`--acento` próprio), objetos reutilizáveis (`.etq` etiqueta pendurada, `.amo` amostra de tinta, `.lant` lanterna…), carimbo, mocks.
- Neo-brutalismo: borda preta grossa, sombra dura deslocada, cantos levemente arredondados, cores chapadas.
- Tipografia: `--tit` (Anton) para títulos, `--txt` (Inter) para texto, `--mono` (JetBrains Mono) para código. Código **nunca** em maiúsculas (cuidado com `text-transform` e `letter-spacing` herdados).
- Realce de código: HTML `.k-tg .k-at .k-vl .k-ct .k-cm .k-en`; CSS `.k-sl .k-pr .k-va .k-ch`.
- Página "crua" no mock do navegador = Times preto em fundo branco (como o navegador mostra HTML sem CSS).
- Capa com foto editorial realista gerada (metade esquerda livre para o texto), sem pessoas, sem texto, sem marcas.

## Proibido (defeitos já cometidos)
- Enfeite sem função: rabisco, elipse solta, aspas gigantes, objeto parado na borda depois da animação, desenho sobreposto à foto que não bate com ela.
- Elemento vazio ou "fantasma" (container sem conteúdo, variante que nunca aparece).
- Texto sobreposto; título de 2 linhas empurrando o resto sem ajuste.
- Algo além de 1504px à direita (barra de dinâmicas do motor) ou fora de 1600×900.
- Classe com nome genérico (o motor já tem `.cod`, `.card`, `.lista`…): prefixe pela parte ou pelo id do slide.
