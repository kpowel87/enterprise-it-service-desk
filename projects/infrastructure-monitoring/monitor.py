"""Synthetic-only infrastructure monitoring lab. No real host telemetry."""
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = dict(cpu=20, ram=40, disk=35, dns=1, network=1, app=1, agent=1, errors=0)
FAULTS = {
    'healthy': {}, 'cpu': {'cpu': 95}, 'memory': {'ram': 95},
    'disk': {'disk': 97}, 'dns': {'dns': 0, 'app': 0},
    'network': {'network': 0, 'dns': 0, 'app': 0},
    'app': {'app': 0, 'errors': 15}, 'agent': {'agent': 0},
    'logs': {'errors': 15},
}


def sample(scenario):
    return {**BASE, **FAULTS[scenario]}


def detect(m):
    """Group related symptoms; suspected causes, not proven root causes."""
    if not m['agent']:
        return {'agent_unavailable': ['telemetry unavailable']}
    incidents = {}
    for field, threshold in [('cpu', 90), ('ram', 90), ('disk', 90)]:
        if m[field] >= threshold:
            incidents[field + '_high'] = [f'{field} >= {threshold}%']
    if not m['network']:
        incidents['network_failure'] = ['network check failed']
        if not m['dns']:
            incidents['network_failure'].append('DNS check failed')
        if not m['app']:
            incidents['network_failure'].append('application check failed')
    elif not m['dns']:
        incidents['dns_failure'] = ['DNS check failed']
        if not m['app']:
            incidents['dns_failure'].append('application check failed')
    elif not m['app']:
        incidents['application_failure'] = ['application check failed']
    if m['errors'] >= 10:
        key = 'application_failure' if 'application_failure' in incidents else 'error_burst'
        incidents.setdefault(key, []).append('>= 10 synthetic log errors per interval')
    return incidents


class Monitor:
    def __init__(self):
        self.streak = {}
        self.active = {}
        self.events = []

    def observe(self, metrics, tick):
        found = detect(metrics)
        for key in list(self.streak):
            if key not in found:
                del self.streak[key]
        for key in list(self.active):
            if key not in found:
                # Missing telemetry is not evidence of service recovery.
                if not metrics['agent'] and key != 'agent_unavailable':
                    continue
                old = self.active.pop(key)
                self.events.append({**old, 'status': 'cleared', 'cleared_tick': tick})
        for key, evidence in found.items():
            self.streak[key] = self.streak.get(key, 0) + 1
            if key in self.active:
                self.active[key]['evidence'] = evidence
            elif self.streak[key] >= 2:
                incident = {'id': f'{key}-{tick}', 'category': key,
                            'detected_tick': tick, 'evidence': evidence,
                            'status': 'open'}
                self.active[key] = incident
                self.events.append(dict(incident))
        return list(self.active.values())


def demo():
    monitor = Monitor()
    for tick, scenario in enumerate(['healthy', 'dns', 'dns', 'healthy', 'cpu', 'healthy']):
        monitor.observe(sample(scenario), tick)
    return monitor.events


def serve(scenario, port):
    monitor = Monitor()
    start = time.monotonic()
    last = -1
    metrics = sample(scenario)

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            nonlocal last
            tick = int((time.monotonic() - start) // 5)
            if tick != last:
                monitor.observe(metrics, tick)
                last = tick
            if self.path == '/metrics':
                body = '\n'.join(f'lab_{k} {v}' for k, v in metrics.items())
                body += f'\nlab_active_incidents {len(monitor.active)}\n'
                content_type = 'text/plain; version=0.0.4'
            elif self.path == '/incidents':
                body = json.dumps({'synthetic': True, 'active': list(monitor.active.values()),
                                   'events': monitor.events}, indent=2)
                content_type = 'application/json'
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.end_headers()
            self.wfile.write(body.encode())

    print(f'Synthetic scenario {scenario}: http://127.0.0.1:{port}/metrics', flush=True)
    HTTPServer(('127.0.0.1', port), Handler).serve_forever()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scenario', choices=FAULTS, default='healthy')
    parser.add_argument('--port', type=int, default=8090)
    parser.add_argument('--serve', action='store_true')
    args = parser.parse_args()
    if args.serve:
        serve(args.scenario, args.port)
    else:
        print(json.dumps(demo(), indent=2))
