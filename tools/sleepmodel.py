"""Stand-in model for the disk probe: asks for `sleep 50` SLEEPS times, then answers done. No API quota."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
LEFT = [int(os.environ.get("SLEEPS", "40"))]
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        names = [t.get("function", {}).get("name") for t in req.get("tools") or []]
        call = None
        if "bash" in names and LEFT[0] > 0:
            LEFT[0] -= 1
            call = {"index": 0, "id": f"c{LEFT[0]}", "type": "function",
                    "function": {"name": "bash", "arguments": json.dumps({"command": "sleep 50"})}}
        finish = "tool_calls" if call else "stop"
        base = {"id": "x", "created": 0, "model": req.get("model", "m")}
        usage = {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}
        if req.get("stream"):
            delta = {"role": "assistant", "tool_calls": [call]} if call else {"role": "assistant", "content": "done"}
            c = {**base, "object": "chat.completion.chunk", "choices": [{"index": 0, "delta": delta, "finish_reason": finish}]}
            u = {**base, "object": "chat.completion.chunk", "choices": [], "usage": usage}
            body, ct = ("data: %s\n\ndata: %s\n\ndata: [DONE]\n\n" % (json.dumps(c), json.dumps(u))).encode(), "text/event-stream"
        else:
            msg = {"role": "assistant", "content": None if call else "done"}
            if call: msg["tool_calls"] = [{k: v for k, v in call.items() if k != "index"}]
            body, ct = json.dumps({**base, "object": "chat.completion", "usage": usage,
                                   "choices": [{"index": 0, "message": msg, "finish_reason": finish}]}).encode(), "application/json"
        self.send_response(200); self.send_header("Content-Type", ct); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
ThreadingHTTPServer(("0.0.0.0", 8090), H).serve_forever()
