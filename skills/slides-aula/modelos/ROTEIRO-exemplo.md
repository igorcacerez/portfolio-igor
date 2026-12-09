# Aula 05 · Cores e CSS em arquivo separado
Ementa 4.7, 4.7.1–4.7.3, 5.1. Identidade "LOJA DE TINTAS". Site de exemplo: Brasa Burger (sobre.html da aula 04).
Cada slide: uma ideia, ≤ 25 palavras, cena animada. Ids exatos abaixo.

## Parte A (parts/a.*) · Ato 1 — Luz e pixel
1. `capa` — foto img/loja.jpg (balcão de loja de tintas, leque de amostras). "CORES DE VERDADE." / "+ o CSS ganha arquivo próprio". prof. Igor Cacerez.
2. `revisao` — aula passada: `color: tomato;` funcionou. Leque abre com red, tomato, wheat, navy (nomes).
3. `limite` — "Cerca de 140 nomes. A tela mostra mais de 16 milhões de cores." Contador 140 → 16.777.216 (data-conta). Pergunta: como pedir a cor exata?
4. `pixel` — zoom numa tela: lupa sobre a foto vira grade de quadradinhos. "Pixel = o menor ponto da tela." Cada pixel tem 3 luzinhas: vermelha, verde, azul.
5. `lanternas` — três lanternas (vermelha, verde, azul) numa parede clara; feixes se sobrepõem: R+G = amarelo, G+B = ciano, R+B = magenta, as três = branco (passos data-s).
6. `tinta-luz` — quebra da metáfora: lado esquerdo tinta (misturar tudo = marrom escuro), lado direito luz (tudo = branco). "Na tela é luz, não tinta."
7. `rgb` — `rgb(255, 0, 0)`: três números, um por lanterna. Cada um vai de 0 (apagada) a 255 (no máximo).
8. `regua-255` — slider: lanterna vermelha de 0 a 255, a amostra vai do preto ao vermelho (JS anima). "256 níveis por lanterna."
9. `rgb-misturas` — tabela de amostras: rgb(0,0,0) preto, rgb(255,255,255) branco, rgb(255,255,0) amarelo, rgb(128,128,128) cinza.
10. `quiz-rgb` — `rgb(0, 0, 255)` é que cor? A vermelho B verde C azul. `.din` V votação. Resposta em data-s.
11. `ato2` — capítulo "02 · O CÓDIGO DA COR" (subtítulo: hexadecimal).

## Parte B (parts/b.*) · Ato 2 — Hexadecimal
12. `placa` — lata de tinta com etiqueta `#E4572E`: "Hexadecimal = a placa do carro da cor." 6 dígitos depois do #.
13. `odometro` — odômetro com 16 números: 0 1 2 3 4 5 6 7 8 9 A B C D E F. Gira até F e volta pro 0 somando 1 na casa ao lado (JS). "Depois do 9 vem o A."
14. `hex-pares` — `#FF0000` separado em pares coloridos: FF = vermelho, 00 = verde, 00 = azul. "2 dígitos por lanterna."
15. `hex-extremos` — `00` = apagada, `FF` = máximo (= 255). Amostras #000000 preto, #FFFFFF branco.
16. `hex-rgb` — mesma cor, duas escritas: `#FFA500` e `rgb(255, 165, 0)` → mesma amostra laranja. "Mesma cor, outro jeito de escrever."
17. `conta-gotas` — F12 no Chrome: clicar no quadradinho de cor ao lado de um valor CSS abre o seletor de cor com conta-gotas. Mock do seletor. "Não precisa decorar."
18. `quiz-hex` — `#00FF00` é? A vermelho B verde C azul. Votação V. Resposta data-s.
19. `ato3` — capítulo "03 · TRANSPARÊNCIA E TOM".

## Parte C (parts/c.*) · Ato 3 — rgba, HSL, cor com intenção
20. `rgba` — vidro fumê: carro com película na frente de um fundo; `rgba(0, 0, 0, 0.5)`. O 4º número é o alfa = quanto o vidro é escuro.
21. `alfa` — régua de 0 a 1: 0 = invisível, 0.5 = metade, 1 = sólido. Amostras sobre um fundo listrado (JS anima o alfa).
22. `hsl` — roda de cores tipo editor de foto do celular: `hsl(15, 80%, 55%)`. H = tom (0 a 360 na roda), S = saturação (quanto de cor), L = luminosidade (claro/escuro). Passos: um por letra.
23. `hsl-tons` — mesmo tom, só L muda: 20%, 40%, 60%, 80% → paleta de um tom só. "Bom pra criar variações."
24. `quatro-jeitos` — a mesma cor escrita 4 vezes: `tomato`, `#FF6347`, `rgb(255, 99, 71)`, `hsl(9, 100%, 64%)`. "O navegador entende todos."
25. `psicologia` — fachadas genéricas (sem marca): lanchonete vermelho+amarelo (fome, pressa), banco azul (confiança), farmácia/saúde verde. "Cor também comunica."
26. `brasa-paleta` — paleta do Brasa Burger: brasa #E4572E, carvão #1F1F1F, pão #F4E1C1, folha #2E9E5A. Cada lata com papel: fundo, texto, destaque.
27. `contraste` — ler o celular no sol: texto cinza claro sobre branco some; preto sobre branco lê. "Contraste = diferença entre texto e fundo."
28. `contraste-regra` — "Texto comum: contraste mínimo 4.5 : 1 (regra de acessibilidade WCAG)." Exemplos aprovado/reprovado com carimbo.
29. `quiz-contraste` — 3 cartões (amarelo sobre branco, branco sobre azul-escuro, cinza claro sobre cinza) — qual dá pra ler? V votação.
30. `ato4` — capítulo "04 · O CSS GANHA CASA" (subtítulo: arquivo separado).

## Parte D (parts/d.*) · Ato 4 — 3 formas de incluir CSS
31. `tres-formas` — guarda-roupa: inline = anotar na própria roupa; interno = guarda-roupa no quarto; externo = closet da casa toda. Três cartões entram.
32. `inline` — `<p style="color: tomato;">` — atributo `style` na própria tag. Só vale para aquela tag. "Bom pra teste, ruim pra site."
33. `interno` — `<style>` no `<head>` (o da aula passada). Vale para a página inteira, só aquela página.
34. `problema` — 10 páginas com o mesmo `<style>` copiado: mudar a cor = editar 10 arquivos. Carimbo "RETRABALHO".
35. `externo` — `css/style.css`: um arquivo só, todas as páginas usam. Closet da casa toda: setas de index.html, sobre.html, cardapio.html para o mesmo arquivo.
36. `link` — `<link rel="stylesheet" href="css/style.css">` decomposto: link = ligação; rel="stylesheet" = é folha de estilo; href = caminho do arquivo. Elemento vazio, mora no `<head>`.
37. `ja-estava` — mock DEV CODE: o projeto HTML já veio com `<link rel="stylesheet" href="css/style.css">` e a pasta css/ com style.css. "Ele estava aí desde a aula 02."
38. `arquivo-css` — mock DEV CODE com aba `style.css`: dentro do arquivo NÃO tem `<style>`, só as regras. `body { background-color: #F4E1C1; }`.
39. `mudanca` — salvou style.css → index.html E sobre.html mudam juntos (dois navegadores lado a lado mudando de cor). "Mudou um, mudou todos."
40. `erro-caminho` — `href="style.css"` (sem a pasta) → página crua, nada acontece, nenhum aviso. Carimbo "CAMINHO ERRADO". Correção `css/style.css`.
41. `erro-style-dentro` — escrever `<style>` dentro do style.css → quebra. Carimbo. "No .css só vai CSS."
42. `qual-usar` — régua: externo (padrão do site) > interno (página única/teste) > inline (só emergência).
43. `mao-massa` — checklist da prática: 1) abrir css/style.css 2) cor de fundo em hex 3) h1 em rgb 4) span de preço em hsl 5) conferir sobre.html e index.html com o mesmo visual 6) tirar o `<style>` interno do sobre.html.
44. `pergunta` — pop-up DEV CODE antes de executar: "Onde fica o CSS externo?" A dentro do `<body>` B em css/style.css C no atributo style. Certa B.
45. `checagem` — 5 perguntas com respostas data-s: quantas lanternas? (3: R, G, B) · #FFFFFF? (branco) · o 4º número do rgba? (alfa/transparência) · contraste mínimo do texto? (4.5:1) · tag que liga o CSS externo? (`<link>`). `.din` V e R.
46. `saida` — "Hoje você aprendeu": rgb, hex, rgba, hsl, contraste, CSS externo. Próxima aula: "Links: o hiper do hipertexto".
47. `fim` — encerramento curto.
