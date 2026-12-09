# Monta <pasta-da-aula>/index.html juntando src/base.css + parts/*.html|css|js (ordem alfabética: a, b, c, d…).
# Copie para <pasta-da-aula>/src/monta.py e ajuste TITULO e HUD.
import pathlib
TITULO = 'Aula 00 · Título — Matéria'
HUD = 'Matéria · Aula 00'
V = 2  # versão do motor (/deck/deck.js?v=N) — suba quando o motor mudar (cache Cloudflare)
R = pathlib.Path(__file__).resolve().parent.parent
P = R / 'parts'
partes = sorted(p.stem for p in P.glob('*.html'))
html = '\n'.join((P / f'{n}.html').read_text(encoding='utf8') for n in partes)
css = (R / 'src' / 'base.css').read_text(encoding='utf8') + '\n'.join((P / f'{n}.css').read_text(encoding='utf8') for n in partes if (P / f'{n}.css').exists())
js = '\n'.join(';(()=>{\n' + (P / f'{n}.js').read_text(encoding='utf8') + '\n})();' for n in partes if (P / f'{n}.js').exists())
out = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{TITULO}</title>
<link rel="stylesheet" href="/deck/deck.css?v={V}">
<style>
{css}
</style>
</head>
<body data-titulo="{HUD}" data-tema="papel">
<div id="stage">
{html}
</div>
<script src="/deck/deck.js?v={V}"></script>
<script>
{js}
</script>
</body>
</html>
'''
(R / 'index.html').write_text(out, encoding='utf8')
print('ok', partes, len(out) // 1024, 'KB')
