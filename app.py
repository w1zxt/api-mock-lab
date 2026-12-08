import argparse,json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

def resolve(routes,method,path):
    record=routes.get(method+" "+urlsplit(path).path)
    if record is None: return 404,{"error":"not found"}
    status=int(record.get("status",200))
    if not 200<=status<=599: raise ValueError("Invalid response status")
    return status,record.get("body")
def serve(routes,port):
    class Handler(BaseHTTPRequestHandler):
        def reply(self):
            status,body=resolve(routes,self.command,self.path)
            data=json.dumps(body,ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type","application/json; charset=utf-8")
            self.send_header("Content-Length",str(len(data)))
            self.end_headers();self.wfile.write(data)
        do_GET=reply
        do_POST=reply
        do_PUT=reply
        do_DELETE=reply
    ThreadingHTTPServer(("127.0.0.1",port),Handler).serve_forever()
def main():
    p=argparse.ArgumentParser();p.add_argument("routes",type=Path);p.add_argument("--port",type=int,default=8080)
    a=p.parse_args();serve(json.loads(a.routes.read_text()),a.port)
if __name__=="__main__": main()
