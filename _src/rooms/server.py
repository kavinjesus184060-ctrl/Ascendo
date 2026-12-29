import http.server,os,re
R=os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=R,**k)
    def do_POST(s):
        n=re.sub(r'[^a-z0-9-]','',s.path.split('/')[-1]); b=s.rfile.read(int(s.headers['Content-Length']))
        open(os.path.join(R,n+'.png'),'wb').write(b); s.send_response(200); s.end_headers(); s.wfile.write(b'ok')
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1',8770),H).serve_forever()
