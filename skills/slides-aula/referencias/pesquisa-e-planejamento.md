# Pesquisa profunda e organização em Markdown

## 1. Matéria nova: a pasta `<materia>-base/`
Antes de qualquer slide, crie `slides/<materia>-base/` com:

| Arquivo | Conteúdo |
|---|---|
| `PLANO-NN-AULAS.md` | Todas as aulas em ordem de pré-requisito. Por aula: título, tabela **Conceito → Metáfora** (com a "quebra" da metáfora), itens da ementa cobertos |
| `pesquisa-web-<autor>.md` | Como os grandes currículos ordenam o assunto (MDN, web.dev, The Odin Project, docs oficiais), erros reais de iniciante, fatos históricos **com link da fonte** e o que ficou "não confirmado" |
| `pesquisa-<cli>-tecnica.md` | Referência técnica atual (versões, sintaxe, compatibilidade) gerada por outra CLI |
| `pesquisa-<cli>-didatica.md` | Ganchos, metáforas e dinâmicas que funcionam com adolescentes |
| `<FERRAMENTA>.md` | Fatos verificados da ferramenta da turma (ex.: `DEV-CODE.md`, lido do código-fonte), com o impacto em cada aula |

O plano é aprovado pelo Igor antes da aula 01.

## 2. Pesquisa profunda em paralelo
Dispare três frentes ao mesmo tempo, cada uma escrevendo seu `.md`:
- **Você (busca web)**: currículos de referência, fontes primárias, números e datas.
- **Codex** (`codex exec ... -c tools.web_search=true`): referência técnica atual, com links.
- **agy** (Antigravity): didática, ganchos para adolescentes, metáforas, dinâmicas.

Depois **cruze** as três: todo número que vai para slide precisa de fonte; o que só uma CLI afirmou, confira (o agy já errou dado de Linux desktop). Marque no `.md` o que é "não confirmado" e não use.

Ganchos que funcionam: golpes, vazamentos, apps e jogos que eles usam, números chocantes, casos de empresa. Crie uma situação-problema que atravesse a aula para o aluno ter papel ativo.

## 3. Aula nova: `ROTEIRO.md`
Cabeçalho: título, itens da ementa, identidade visual, exemplo condutor. Depois, **um item por slide**:

```
## Parte A (parts/a.*) · Ato 1 — Nome do ato
1. `id-do-slide` — ideia única em uma linha. Cena: o que aparece e como anima. Passos: o que entra em data-s 1, 2… Dinâmica: V votação (se houver).
```

Estrutura típica (40–50 slides para 4 h):
- `capa` → `revisao` (aula passada) → gancho/problema
- 3 a 4 **atos**, cada um aberto por slide de capítulo (`ato1`…), com conceito → exemplo → erro comum → quiz
- a cada 4–6 slides: pergunta gigante, quiz com votação (V) ou roleta (R)
- slides de **erro comum** (o que acontece quando faz errado, com carimbo)
- `mao-massa` (checklist da prática, sem virar atividade), `pergunta` (mock do DEV CODE), `checagem` (5 perguntas com resposta em passo), `saida` (o que aprendeu + próxima aula), `fim`

Divida em partes A/B/C/D de ~10–12 slides para produzir em paralelo.

## 4. `BRIEF.md` (para quem escreve as partes)
Use `modelos/BRIEF-exemplo.md` e atualize por aula:
- **O aluno já sabe** (lista exata do que foi ensinado até aqui).
- **Termos novos desta aula**.
- **PROIBIDO** (o que só vem depois).
- **Fatos da ferramenta** (ex.: o esqueleto que o DEV CODE cria).
- **Precisão** (os números certos desta aula).
- **Identidade desta aula** (classes do `src/base.css`, paleta).
- **Lições das revisões anteriores** (acumule: cada defeito achado vira regra).
- Entrega: rodar `monta.py` e responder "PRONTO X".

## 5. Memória do projeto
Registre o que é durável: ids e slugs publicados, decisões do Igor (com data), fatos da ferramenta. Atualize o `PLANO` quando uma aula mudar de escopo.
