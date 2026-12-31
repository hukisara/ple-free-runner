import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        self._send({"data":[]})
    def _send(self,o,ct="application/json",raw=None):
        b=raw or json.dumps(o).encode()
        self.send_response(200); self.send_header("Content-Type",ct); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        req=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        open("/tmp/mock_requests.log","a").write(json.dumps({"path":self.path,"keys":sorted(req),"model":req.get("model"),"effort":req.get("reasoning_effort")})+"\n")
        msgs=req.get("messages") or []
        names=[t.get("function",{}).get("name") for t in req.get("tools") or []]
        # Kit smoke task: write the file once through the bash tool, then reply done.
        call=None
        if "bash" in names and "hello.txt" in json.dumps(msgs) and not any(m.get("role")=="tool" for m in msgs):
            call={"index":0,"id":"call_1","type":"function","function":{"name":"bash","arguments":json.dumps({"command":"echo HELLO > /app/hello.txt"})}}
        delta={"role":"assistant","tool_calls":[call]} if call else {"role":"assistant","content":"done"}
        finish="tool_calls" if call else "stop"
        msg={"role":"assistant","content":None,"tool_calls":[{k:v for k,v in call.items() if k!="index"}]} if call else {"role":"assistant","content":"done"}
        base={"id":"x","created":0,"model":req.get("model","m")}
        usage={"prompt_tokens":1,"completion_tokens":1,"total_tokens":2}
        if req.get("stream"):
            c={**base,"object":"chat.completion.chunk","choices":[{"index":0,"delta":delta,"finish_reason":finish}]}
            u={**base,"object":"chat.completion.chunk","choices":[],"usage":usage}
            self._send(None,"text/event-stream",("data: %s\n\ndata: %s\n\ndata: [DONE]\n\n"%(json.dumps(c),json.dumps(u))).encode())
        else:
            self._send({**base,"object":"chat.completion","usage":usage,"choices":[{"index":0,"message":msg,"finish_reason":finish}]})
ThreadingHTTPServer(("0.0.0.0",4000),H).serve_forever()
