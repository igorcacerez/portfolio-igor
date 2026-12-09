# Prompt — criar os slides de uma nova matéria no padrão do Igor

> Copie tudo abaixo da linha e cole para a IA. Troque o que está entre [colchetes].

---

Você vai criar as apresentações da matéria **[NOME DA MATÉRIA]** (curso técnico SENAI, turma de **[idade/turma]**, **[nº] aulas** de **[duração]**). A ementa/material de base está em **[caminho do PDF/plano]**.

Antes de escrever qualquer coisa, **leia a pasta `C:\Users\Igor\Desktop\slides\`** inteira para entender o padrão. A referência principal é o curso de Sistemas Operacionais, que já está no estilo certo:

- `so-aula-12\` e `so-aula-10\` — **o modelo a copiar** (versão em "cenas").
- `so-aula-XX\src\cenas.html`, `cena.css`, `cena.js` — como cada slide vira uma cena animada.
- `_turbo\` — a base comum: `cena-base.css`, `cena-base.js`, `turbo.py`, `prepara.py`.
- `PLANO-REVISAO-SO.md` — como planejei a revisão do curso.
- Inspiração de estilo: os decks **psicologia-cores** e **conhecendo-dev-code** (também nessa pasta).
- O motor: `C:\Users\Igor\Desktop\projetos\portfolio-igor\public\deck\` (`deck.js` e `deck.css`).

Leia também a skill `C:\Users\Igor\.claude\skills\slides-aula\SKILL.md` e o `template\index.html` dela.

## 1. Quem é o público (isso guia tudo)

- Adolescentes de ~17 anos que **muitas vezes estão ali obrigados** e não querem fazer o curso.
- Cada slide precisa **prender a atenção sozinho**. Se parece PowerPoint, falhou.
- Fale a língua deles, mas com **tom adulto**: nada infantil, nada de "galera!!", nada forçado.

## 2. Regras visuais (não negociáveis)

- **Sempre tema claro** (`data-tema="papel"`). É projetado, e escuro fica ilegível. Cor de destaque laranja `#E8400C`. Contraste alto.
- **Zero emoji.** Use ícones SVG próprios (`data-ic="..."` do motor ou SVG desenhado no slide).
- **Pouquíssimo texto**: no máximo ~25 palavras por slide, uma ideia por slide, letra grande (corpo ≥ 22px).
- **Nunca texto em cima de foto sem placa/gradiente**. Se não dá para ler, está errado.
- **Nunca crie slide de "Intervalo"**: o horário real é imprevisível.
- **Não é slide padrão**: nada de "título + bullets de um lado, imagem do outro". Cada slide é uma **cena**:
  - objetos desenhados em CSS (terminal, celular, notificação, janela, mesa, prédio, radar, cadeado…);
  - mock de interface real (app, sistema, site, log);
  - cards neo-brutalistas (`.nb`: borda preta grossa e sombra dura);
  - tela dividida (A × B), números gigantes com contador, carimbos, glitch no título;
  - linha do tempo/trilho no roteiro e capítulos ("atos") abrindo cada parte.
- **Muito movimento com propósito**: entradas escalonadas (`--d`), passos (`data-s`) para revelar na hora certa, animações contínuas que contam a ideia (cano levando peças, gaveta abrindo, alarme piscando). As animações devem reiniciar ao voltar ao slide.

## 3. Como usar o motor (deck)

- Cada aula é **uma pasta** (`<materia>-aula-XX\`) com `index.html` + `img\`.
- Use **só** `<link rel="stylesheet" href="/deck/deck.css">` e `<script src="/deck/deck.js"></script>`. **Nunca copie o mecanismo do motor para dentro do slide.**
- Palco fixo **1600×900**, e os filhos de `.slide` usam `position:absolute` (left/top/width em px, margem lateral 96px).
- Slide: `<section class="slide liso" id="nome" data-nome="Nome no corte">`. Use `data-sem-hud` na capa e no fim.
- Recursos do motor:
  - classes de entrada: `.en`, `.enx`, `.pop`, `.carimbo`, `.glitch` etc.;
  - atributos: `data-s`, `data-conta`, `data-digita`, `data-scr` e `data-ic`;
  - ganchos: `Deck.on('id',{entra(s){}, sai(s){}})` para animar por JS, eventos `deck:entra`/`deck:passo`.
- **Dinâmicas de sala já vêm no motor, em todos os slides**: **G** placar de equipes, **R** roleta de nomes, **T** cronômetro, **V** votação 3-2-1, **?** ajuda. Planeje a aula para usá-las (disputas por equipe, sorteio de quem responde, desafios cronometrados, votação antes de revelar).
- Fluxo de montagem igual ao do SO:
  1. `python _turbo\prepara.py <pasta>`;
  2. escreva as cenas em `src\cenas.html`, `src\cena.css` e `src\cena.js` (use `@@id` para reaproveitar uma seção pronta de `src\velho.html`);
  3. monte com `python src\monta.py && python ..\_turbo\turbo.py index.html`.

## 4. Pesquisa profunda (antes de criar)

Para cada aula, antes do roteiro:

1. **Pesquise o conteúdo de verdade**, em fontes atuais e confiáveis: documentação oficial, dados recentes, casos reais. Use busca na web e o `agy` (Antigravity) para pesquisas longas. Anote as fontes.
2. **Ache ganchos reais** que conversem com adolescentes: notícias, golpes, vazamentos, jogos, apps que eles usam, números chocantes, casos de empresas. Confira cada dado e cada número, sem inventar estatística.
3. **Crie uma situação-problema** que atravesse a aula (no SO foi a empresa fictícia "NovaByte"), para o aluno ter papel ativo (suporte, detetive, investigador).
4. Monte o **roteiro**: lista de slides com id, ideia única, cena/efeito principal e dinâmica usada. Alterne impacto, cena, quiz e desafio, com uma pergunta gigante ou dinâmica a cada 4–6 slides.

## 5. Atividades

- **Complexas e à prova de IA**: nada que o ChatGPT resolva colando o enunciado. Use dados da própria aula/empresa fictícia, evidências para analisar, decisões com justificativa, prática no computador da sala, entrega em etapas e defesa oral.
- Inclua quizzes interativos dentro do slide, laboratório prático, critérios de avaliação claros e uma saída ("o que levo daqui").

## 6. Processo de entrega

- **Uma aula por vez.** Termine, revise e entregue o link de teste local. Espere o Igor aprovar. Só então passe para a próxima.
- Antes de entregar, passe por **todos** os slides e passos e confira:
  - nada estourando 1600×900;
  - texto legível;
  - console sem erro (um erro de JS quebra todos os widgets seguintes);
  - nenhum slide vazio.
- Imagens só quando acrescentam: gere com Codex CLI ou agy (Nano Banana), sem texto na imagem e com paleta clara.
- **Publicação só com aprovação explícita do Igor.** Ele publica em `igorcacerez.com.br/materiais`, ou usa o fluxo da skill. Nunca digite nem grave a senha do painel.

Comece lendo a pasta e me devolva: (1) o que entendeu do padrão e (2) o plano/roteiro da **aula 01** para eu aprovar.
