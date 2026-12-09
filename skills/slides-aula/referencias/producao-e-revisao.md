# Produção em partes e revisão com print

## Preparar a pasta
```bash
mkdir -p <materia>-aula-NN/{src,parts,img}
cp <skill>/scripts/monta.py <materia>-aula-NN/src/      # ajuste TITULO e HUD
cp <aula anterior>/src/base.css <materia>-aula-NN/src/  # e troque a identidade (paleta, objetos)
```
Escreva `ROTEIRO.md` e `BRIEF.md` (ver `pesquisa-e-planejamento.md`).

## Delegar as partes em paralelo (CLIs)
Prompt padrão (troque a letra):
> Leia BRIEF.md e ROTEIRO.md nesta pasta. Escreva SOMENTE a Parte A do ROTEIRO: crie parts/a.html, parts/a.css e parts/a.js (prefixe TODAS as classes com 'a-'). Siga cada regra do BRIEF. Não edite outros arquivos. No fim rode python src/monta.py.

```bash
codex exec --skip-git-repo-check --sandbox workspace-write -C "<pasta>" "<prompt A>" > _a.log 2>&1 &
cmd //c cursor-agent.cmd -p --force "<prompt B>" > _b.log 2>&1 &        # Windows; no Mac/Linux: cursor-agent -p --force
agy -p "<prompt C>" --dangerously-skip-permissions > _c.log 2>&1 &
codex exec --skip-git-repo-check --sandbox workspace-write -C "<pasta>" "<prompt D>" > _d.log 2>&1 &
wait
```
Papéis que deram certo: agy para pesquisa e didática, Codex para imagens e partes, Cursor para revisão ou partes. **O resultado das CLIs é rascunho**: você revisa tudo.

## Imagem da capa
```bash
codex exec --skip-git-repo-check --sandbox workspace-write -C "<pasta>" "Gere UMA imagem fotográfica realista 16:9 (1600x900) e salve como img/capa.jpg: <cena>; metade ESQUERDA é parede lisa clara vazia (espaço para texto). Luz de dia, sem pessoas, sem texto, sem logos. Use sua ferramenta de geração de imagem. Não edite nenhum outro arquivo."
```
Alternativa: `agy -p "Use o Nano Banana para gerar …" --dangerously-skip-permissions`. Abra a imagem e confira. Deixe-a com 200–400 KB. No HTML, use `onerror="this.style.display='none'"`.

## Montar
`python src/monta.py` gera `index.html`. Correções pontuais vão num bloco no fim da última parte (ex.: `/* correções da revisão */` em `d.css`) ou na parte certa. **Nunca edite `index.html` à mão.**

## Pré-visualizar
```bash
python <skill>/scripts/serve.py 8790 C:/Users/Igor/Desktop/slides
# abre http://localhost:8790/<pasta>/?r=1   (?r=N muda a cada rebuild para furar cache)
```

## Revisão obrigatória: TODOS os slides, com print
A varredura automática não basta. Abra no navegador embutido (1600×900 ou proporção 16:9) e, para cada slide, dispare os passos com **seta real** e tire o print **sem `scale`** (o `scale` corta a imagem):

```js
// helper K: vai ao slide i e aperta → uma vez por passo, como o professor
window.K = i => { Deck.ir(i); const s = document.querySelectorAll('.slide')[i];
  const n = new Set([...s.querySelectorAll('[data-s]')].map(e => e.dataset.s)).size;
  for (let j = 0; j < n; j++) setTimeout(() => dispatchEvent(new KeyboardEvent('keydown', {key: 'ArrowRight'})), 900 + j*600);
  return s.id + ' ' + n };
K(5)   // espere ~1 s por passo e tire o print
```
Ligar `.on` à mão **não** dispara o JS dos passos e dá falso defeito.

Confira em cada print:
- nada fora de 1600×900;
- nada passando de ~1504px à direita (barra de dinâmicas);
- nada sobreposto e nenhum título de 2 linhas atropelando o que vem embaixo;
- nenhum elemento vazio, fantasma, rabisco ou objeto parado na borda;
- passos aparecem na ordem certa;
- código nunca em maiúsculas;
- texto legível (≥ 26px de corpo);
- escala verdadeira;
- termos já ensinados;
- zero emoji (`grep` no HTML);
- console sem erro (`read_console_messages`).

Corrija, remonte e **refaça o print** dos slides mexidos. Só entregue quando tudo passar.

## Entrega ao Igor
Envie o link local, o número de slides, o que entrou de novo e o que foi corrigido. Diga o que ficou de fora e pergunte se aprova para publicar. Nada é publicado antes do "Publica".

## Quando o Igor diz "está com erros, revise tudo"
1. Print de cada slide com K.
2. Lista de defeitos confirmados.
3. Conteúdo que faltou (inserir slides novos com um script Python que localiza `<section id="...">` e insere depois).
4. Corrigir, remontar e revisar de novo.
5. Atualizar resumos (estojo, checklist, checagem) com o conteúdo novo.
6. Registrar no `ROTEIRO.md` o que mudou.
