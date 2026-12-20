from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit
from pathlib import Path
import webbrowser,threading,time
ROOT=Path(__file__).resolve().parent
assets={'/'+i.relative_to(ROOT).as_posix():i for i in (ROOT/'player').iterdir() if i.suffix in ('.wasm','.js')}
assets.update({f'/zh-TW/MARDEK{i}.swf':ROOT/'zh-TW'/f'MARDEK{i}.swf' for i in (1,2,3)})
assets['/']=ROOT/'index.html'
class Handler(BaseHTTPRequestHandler):
 protocol_version = 'HTTP/1.1'
 def log_message(self,*x):pass
 def do_GET(self):
  p=assets.get(urlsplit(self.path).path)
  if not p or not p.exists():return self.send_error(404)
  data=p.read_bytes()
  self.send_response(200)
  self.send_header('Content-Type',{'.html':'text/html; charset=utf-8','.wasm':'application/wasm','.js':'text/javascript','.swf':'application/x-shockwave-flash'}[p.suffix])
  self.send_header('Cache-Control','no-cache')
  self.send_header('Content-Length',str(len(data)))
  self.end_headers()
  try:self.wfile.write(data)
  except ConnectionError:pass
if __name__=='__main__':
 port=18473
 url=f'http://127.0.0.1:{port}/'
 try:srv=ThreadingHTTPServer(('127.0.0.1',port),Handler)
 except OSError:
  import urllib.request
  if urllib.request.urlopen(url,timeout=2).read(300)==(ROOT/'index.html').read_bytes()[:300]:
   webbrowser.open(url)
   raise SystemExit
  raise
 print('MARDEK RPG',url)
 print('遊戲期間請保留此視窗。遊戲結束後關閉視窗即可。')
 webbrowser.open(url)
 try:srv.serve_forever()
 except KeyboardInterrupt:pass
