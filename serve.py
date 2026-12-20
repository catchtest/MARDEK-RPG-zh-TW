from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit
from pathlib import Path
import webbrowser,threading,time
ROOT=Path(__file__).resolve().parent
assets={'/'+i.relative_to(ROOT).as_posix():i for i in (ROOT/'player').iterdir() if i.suffix in ('.wasm','.js')}
assets.update({f'/zh-TW/MARDEK{i}.swf':ROOT/'zh-TW'/f'MARDEK{i}.swf' for i in (1,2,3)})
assets['/']=ROOT/'index.html'
assets['/guide.html']=ROOT/'guide.html'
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
def check_running_server(url):
 import urllib.request
 for path in ('/', '/guide.html'):
  expected=assets[path].read_bytes()
  try:
   with urllib.request.urlopen(url+path[1:],timeout=3) as response:
    if response.status==200 and response.read(len(expected)+1)==expected:
     continue
  except OSError:
   pass
  if path=='/guide.html':
   raise SystemExit('目前執行的舊版遊戲服務無法提供新版攻略。請先存檔，關閉先前的「開始遊戲」命令視窗，再重新執行「開始遊戲.cmd」。')
  raise SystemExit('連接埠 18473 正由其他服務或不同版本的遊戲使用，無法啟動。')

if __name__=='__main__':
 port=18473
 url=f'http://127.0.0.1:{port}/'
 if not assets['/guide.html'].is_file():
  raise SystemExit('找不到攻略檔案 guide.html，請確認已完整解壓縮遊戲資料夾。')
 try:srv=ThreadingHTTPServer(('127.0.0.1',port),Handler)
 except OSError:
  check_running_server(url)
  webbrowser.open(url)
  raise SystemExit
 print('MARDEK RPG',url)
 print('遊戲期間請保留此視窗。遊戲結束後關閉視窗即可。')
 webbrowser.open(url)
 try:srv.serve_forever()
 except KeyboardInterrupt:pass
