"""
Meet Auto Invoice — Windows Launcher
Run: python MeetAuto_Invoice_windows.py
Or compile: pyinstaller --onefile --noconsole --name MeetAuto_Invoice MeetAuto_Invoice_windows.py
"""
import os, sys, threading, webbrowser, time
try:
    from http.server import HTTPServer, BaseHTTPRequestHandler
except ImportError:
    import BaseHTTPServer as http

PORT = 7438
BASE = os.path.dirname(sys.executable if getattr(sys,'frozen',False) else os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE, 'meet_auto_invoice.html')

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(HTML_FILE,'rb') as f: data=f.read()
            self.send_response(200)
            self.send_header('Content-Type','text/html;charset=utf-8')
            self.end_headers()
            self.wfile.write(data)
        except:
            self.send_response(404); self.end_headers()
    def log_message(self,*a): pass

def run():
    s=HTTPServer(('127.0.0.1',PORT),H)
    s.serve_forever()

if __name__=='__main__':
    threading.Thread(target=run,daemon=True).start()
    time.sleep(1)
    webbrowser.open(f'http://127.0.0.1:{PORT}')
    try:
        while True: time.sleep(1)
    except: pass
