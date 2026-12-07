import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class StreamHandler(BaseHTTPRequestHandler):
    store = None
    template_path = None

    def log_message(self, format, *args):
        return

    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_html()
        elif self.path == '/stream/raw':
            self.stream_mjpeg('raw')
        elif self.path == '/stream/processed':
            self.stream_mjpeg('processed')
        elif self.path == '/status':
            self.send_status()
        else:
            self.send_error(404)

    def send_html(self):
        try:
            with open(self.template_path, 'rb') as template:
                content = template.read()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except Exception:
            self.send_error(404)

    def send_status(self):
        now = time.monotonic()
        raw, raw_time = self.store.get('raw')
        processed, processed_time = self.store.get('processed')
        with self.store._lock:
            status = self.store.status
        linear, angular, _, emergency_stop, command_status = self.store.get_command()
        navigation = self.store.navigation_status()
        import json
        body = json.dumps({
            'raw_connected': raw is not None and now - raw_time < 2.0,
            'processed_connected': processed is not None and now - processed_time < 2.0,
            'detection_status': status,
            'linear': linear,
            'angular': angular,
            'emergency_stop': emergency_stop,
            'command_status': command_status,
            **navigation,
        }).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def stream_mjpeg(self, name):
        self.send_response(200)
        self.send_header('Age', '0')
        self.send_header('Cache-Control', 'no-cache, private')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Content-Type', 'multipart/x-mixed-replace; boundary=frame')
        self.end_headers()

        while True:
            jpeg, _ = self.store.get(name)
            if jpeg is not None:
                try:
                    self.wfile.write(b'--frame\r\n')
                    self.wfile.write(b'Content-Type: image/jpeg\r\n')
                    self.wfile.write(('Content-Length: %d\r\n\r\n' % len(jpeg)).encode('ascii'))
                    self.wfile.write(jpeg)
                    self.wfile.write(b'\r\n')
                    self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError):
                    break
            time.sleep(0.033)

    def do_POST(self):
        if self.path not in ('/control', '/autonomous'):
            self.send_error(404)
            return
        try:
            length = int(self.headers.get('Content-Length', '0'))
            import json
            payload = json.loads(self.rfile.read(length).decode('utf-8'))
            if self.path == '/autonomous':
                if 'active' not in payload:
                    raise ValueError('active is required')
                if not isinstance(payload['active'], bool):
                    raise ValueError('active must be a boolean')
                if not self.store.set_autonomous(bool(payload['active'])):
                    body = b'{"ok":false,"error":"Reset emergency stop before enabling autonomy"}'
                    self.send_response(409)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Content-Length', str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                    return
                body = b'{"ok":true}'
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if payload.get('emergency_stop'):
                self.store.set_command(0.0, 0.0, emergency_stop=True)
            elif payload.get('clear'):
                self.store.clear_command()
            else:
                linear = max(-1.0, min(1.0, float(payload.get('linear', 0.0))))
                angular = max(-1.0, min(1.0, float(payload.get('angular', 0.0))))
                linear_scale = float(payload.get('linear_scale', 0.5))
                angular_scale = float(payload.get('angular_scale', 1.0))
                linear *= max(0.0, linear_scale)
                angular *= max(0.0, angular_scale)
                self.store.set_command(linear, angular)
            body = b'{"ok":true}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except Exception as error:
            body = ('{"ok":false,"error":"%s"}' % str(error)).encode('utf-8')
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)


def start_server(store, template_path, host='0.0.0.0', port=8000):
    handler = type('RescueRoverHandler', (StreamHandler,), {
        'store': store,
        'template_path': template_path,
    })
    server = ThreadingHTTPServer((host, port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server
