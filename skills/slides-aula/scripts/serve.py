# Servidor local de pré-visualização dos decks.
# Uso: python serve.py [porta] [pasta-dos-slides]
#   /deck/*  -> motor/ desta skill (ou DECK_DIR, se definido: ex. portfolio-igor/public/deck)
#   resto    -> pasta dos slides (padrão: pasta atual)
# Libera CORS para https://igorcacerez.com.br (publicação pela página /materiais logada).
import http.server, os, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
DECK = pathlib.Path(os.environ.get('DECK_DIR') or AQUI.parent / 'motor')
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8790
SL = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else os.getcwd()).resolve()
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split('?')[0].split('#')[0]
        if p.startswith('/deck/'):
            return str(DECK / p[len('/deck/'):])
        return str(SL / p.lstrip('/'))
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Access-Control-Allow-Origin', 'https://igorcacerez.com.br')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        super().end_headers()
    def do_OPTIONS(self):
        self.send_response(204); self.send_header('Access-Control-Allow-Methods', 'GET'); self.send_header('Access-Control-Allow-Headers', '*'); self.end_headers()
print(f'http://127.0.0.1:{port}/  slides={SL}  deck={DECK}')
http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
