---
name: slides-aula
description: Cria apresentações de aula do professor Igor Cacerez em HTML/CSS/JS no estilo motion (cada slide é uma cena animada, uma ideia por slide, tema claro, design chamativo), usando o motor próprio /deck/deck.js + /deck/deck.css do site igorcacerez.com.br. Cobre pesquisa profunda, plano do curso e roteiro em Markdown, identidade visual única por aula, divisão em partes para Codex/Cursor/agy, revisão slide a slide com print e publicação em igorcacerez.com.br/slide/<slug>. Use quando o Igor pedir "cria/faz a aula X", "faz os slides", "monta uma apresentação", "planeja a matéria", "revisa/corrige a aula", ou publicar/atualizar um material em /materiais.
---

# Slides de aula do Igor: método completo

Esta skill é autossuficiente: o motor do deck está em `motor/`, os scripts em `scripts/` e os modelos em `modelos/`. Em outra conta, rode `scripts/instalar.ps1` (ou copie esta pasta para `~/.claude/skills/slides-aula`) e siga o fluxo abaixo.

Leia antes de começar, conforme a tarefa:

| Arquivo | Quando |
|---|---|
| `referencias/publico-e-regras.md` | Sempre: quem é o aluno e as regras que não se negociam |
| `referencias/pesquisa-e-planejamento.md` | Matéria nova ou aula nova: pesquisa profunda, plano, roteiro, organização dos `.md` |
| `referencias/slide-perfeito.md` | Antes de escrever ou revisar qualquer slide: anatomia, motion, design chamativo, identidade por aula |
| `referencias/motor-deck.md` | Ao escrever HTML/CSS/JS: API completa do motor (classes, `data-*`, `Deck.on`, dinâmicas) |
| `referencias/producao-e-revisao.md` | Montagem em partes, delegação às CLIs, revisão com print, erros já cometidos |
| `referencias/publicacao.md` | Só quando o Igor disser "publica" |

## Fluxo de uma aula (sempre uma por vez)

1. **Ler o plano** da matéria (`<materia>-base/PLANO-*.md`) e as aulas anteriores: o que o aluno já sabe e o que é proibido citar.
2. **Pesquisa profunda** do conteúdo (fatos conferidos em fonte oficial) e dos ganchos. Ver `pesquisa-e-planejamento.md`.
3. **Escolher a identidade visual da aula**: um cenário-metáfora novo (ex.: camarim, loja de tintas, mudança com caixas), paleta e objetos próprios em `src/base.css`.
4. **Escrever `ROTEIRO.md`** (todos os slides com id, ideia única, cena, passos, dinâmica), dividido em partes A/B/C/D, e **`BRIEF.md`** (regras para quem escreve as partes). Modelos em `modelos/`.
5. **Produzir as partes** em paralelo (`parts/a.*`, `b.*`, …) com Codex, Cursor e agy, ou você mesmo. Gerar a imagem da capa.
6. **Montar** com `python src/monta.py` → `index.html`.
7. **Revisar TODOS os slides com print**, com os passos disparados por seta real. Corrigir, remontar e repetir até não sobrar defeito.
8. **Entregar o link local** (`http://localhost:8790/<pasta>/`) e um resumo do que tem e do que mudou. Perguntar se aprova.
9. **Publicar só quando o Igor disser "Publica"**. Depois confirmar no site e registrar id/slug.
10. Só então começar a próxima aula.

## Estrutura de pastas

```
slides/
  _serve.py                      (= scripts/serve.py)
  <materia>-base/                PLANO-NN-AULAS.md, pesquisas, fatos da ferramenta (ex.: DEV-CODE.md)
  <materia>-aula-NN/
    BRIEF.md  ROTEIRO.md
    src/base.css  src/monta.py
    parts/a.html a.css a.js  b.*  c.*  d.*
    img/capa.jpg
    index.html                   (gerado; nunca editar à mão)
  publicar/<pasta>/              cópia limpa: index.html + img/
```

## Regras de ouro (resumo; detalhes nas referências)

- Tema claro sempre (`data-tema="papel"`), zero emoji, no máximo ~25 palavras por slide, corpo ≥ 26px.
- Cada slide é uma **cena animada** com propósito, nunca "título + bullets".
- Nunca usar um termo antes do slide que o ensina. Metáfora só quando ajuda, e dizendo onde ela quebra.
- Nunca copiar o mecanismo do motor para dentro do slide: use `/deck/deck.css?v=N` e `/deck/deck.js?v=N`.
- Sem slide de intervalo. Sem atividades nos slides de conteúdo, salvo pedido.
- Nunca usar senha, `.env` ou credencial: publicar só pela sessão já logada do navegador.
