#!/usr/bin/env node
// Publica (cria ou atualiza) uma pasta de slide em igorcacerez.com.br/slide/<slug>
// Uso: node publicar.mjs <pasta> --titulo "Aula 03" [--slug aula-03] [--descricao "..."] [--oculto] [--site https://igorcacerez.com.br]
// Credenciais: variáveis MATERIAIS_USER e MATERIAIS_PASS (nunca grave a senha em arquivo).
import fs from 'node:fs'
import path from 'node:path'

const args = process.argv.slice(2), pasta = args[0]
const opt = k => { const i = args.indexOf('--' + k); return i > -1 ? args[i + 1] : undefined }
if (!pasta || !fs.existsSync(path.join(pasta, 'index.html'))) { console.error('Informe a pasta que contém index.html'); process.exit(1) }
const site = (opt('site') || 'https://igorcacerez.com.br').replace(/\/$/, '')
const user = process.env.MATERIAIS_USER || 'igor', pass = process.env.MATERIAIS_PASS
if (!pass) { console.error('Defina MATERIAIS_PASS no ambiente.'); process.exit(1) }

const html = fs.readFileSync(path.join(pasta, 'index.html'), 'utf8')
const titulo = opt('titulo') || (/<title>([^<]*)<\/title>/i.exec(html)?.[1] ?? path.basename(path.resolve(pasta)))
const files = []
;(function anda(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const f = path.join(d, e.name), rel = path.relative(pasta, f).split(path.sep).join('/')
    if (e.name.startsWith('.') || rel === 'index.html' || /\.(md|txt|psd)$/i.test(e.name)) continue
    e.isDirectory() ? anda(f) : files.push({ path: rel, data: fs.readFileSync(f).toString('base64') })
  }
})(pasta)

const login = await fetch(site + '/api/login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ user, pass }) })
if (!login.ok) { console.error('Login falhou:', (await login.json()).error); process.exit(1) }
const cookie = login.headers.get('set-cookie').split(';')[0]
const H = { 'Content-Type': 'application/json', Cookie: cookie }
const slug = opt('slug')
const lista = await (await fetch(site + '/api/slides', { headers: H })).json()
const existente = lista.find(s => s.slug === slug || (!slug && s.title === titulo))
const body = { title: titulo, slug: slug || existente?.slug, description: opt('descricao') ?? existente?.description ?? '', published: !args.includes('--oculto'), html, files, replaceFiles: !!existente }
const r = await fetch(site + '/api/slides' + (existente ? '/' + existente.id : ''), { method: existente ? 'PUT' : 'POST', headers: H, body: JSON.stringify(body) })
const d = await r.json()
if (!r.ok) { console.error('Erro:', d.error); process.exit(1) }
console.log(`${existente ? 'Atualizado' : 'Publicado'}: ${site}/slide/${d.slug}/  (${files.length} arquivo(s))`)
