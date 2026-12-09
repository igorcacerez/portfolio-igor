# Publicação em igorcacerez.com.br/materiais

**Só quando o Igor disser "Publica".** Nunca peça, digite, grave ou leia senha ou `.env`. Se ele mandar a senha no chat, não use e recomende trocá-la.

## Pelo navegador já logado (padrão)
1. Pasta limpa: `slides/publicar/<pasta>/` com `index.html` + as imagens realmente usadas em `img/`.
2. `scripts/serve.py 8790 <slides>` rodando (libera CORS para o site).
3. No Chrome do Igor, na aba `https://igorcacerez.com.br/materiais` já autenticada, rode na página:
```js
const L = 'http://localhost:8790/publicar/<pasta>/';
const b64 = async u => { const a = new Uint8Array(await (await fetch(u)).arrayBuffer()); let s = '';
  for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode(...a.subarray(i, i + 32768)); return btoa(s) };
const html = await (await fetch(L + 'index.html')).text();
const body = { title: 'Aula 05 · …', slug: 'lm-aula-05-…', description: '…', published: true,
  subject: 'Linguagem de Marcação', html,
  files: [{ path: 'img/capa.jpg', data: await b64(L + 'img/capa.jpg') }], replaceFiles: false };
const r = await fetch('/api/slides', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
[r.status, (await r.text()).slice(0, 200)]
```
   - Para **atualizar**: `PUT /api/slides/<id>` com o mesmo slug e `replaceFiles: true`. Se só o HTML mudou, mande só `html`.
4. Confira `https://igorcacerez.com.br/slide/<slug>/`: `typeof Deck === 'object'`, o número de `.slide` certo e as imagens carregando.
5. Registre id e slug (memória ou `<materia>-base/`).

## Alternativas
- `scripts/publicar.mjs <pasta> --titulo "…" --slug …` com `MATERIAIS_USER`/`MATERIAIS_PASS` no ambiente. Só se o Igor configurar as variáveis ele mesmo.
- O Igor arrasta a pasta em `/materiais`.

## Convenções
- Slug: `<materia>-aula-NN-<tema-curto>` (ex.: `lm-aula-04-significado-css`).
- `subject` = nome da matéria exatamente como no site (agrupa e ordena).
- O link final é `https://igorcacerez.com.br/slide/<slug>/`.
