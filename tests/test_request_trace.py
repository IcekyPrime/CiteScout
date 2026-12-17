import json
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import Mock, patch

import requests

from backend.agent.trace import TraceWriter, cache_hit, request_trace
from backend.providers.http import HttpClient, settings


class RequestTraceTests(unittest.TestCase):
    def test_retries_cache_and_redaction(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            trace = TraceWriter('test', root / 'trace.jsonl')
            client = HttpClient()
            secret = 'PRIVATE-marker'
            url = 'https://example.org/' + secret + '?api_key=' + secret
            response = Mock(status_code=200, text=secret)
            response.json.return_value = {'result': secret}
            response.iter_content.return_value = [b'%PDF-' + b'0' * 2048]
            client.session.get = Mock(side_effect=[requests.Timeout(secret), Mock(status_code=429), response, response, response])
            client.session.post = Mock(return_value=response)
            with request_trace(trace), patch.multiple(settings, http_max_retries=3, http_cache_dir=root), patch('backend.providers.http.time.sleep'):
                for _ in range(2):
                    client.get_json(url, {'mailto': secret}, source='openalex', headers={'Authorization': secret})
                for _ in range(2):
                    client.get_text(url, source='acl')
                client.post_json(url, {'body': secret}, source='semanticscholar')
                for _ in range(2):
                    client.download_pdf(url, root / 'paper.pdf', source='open_access')
            raw = trace.path.read_text(encoding='utf-8')
            self.assertNotIn(secret, raw)
            self.assertNotIn('https:', raw)
            rows = [json.loads(line) for line in raw.splitlines()]
            sends = [r for r in rows if r['action'] == 'HTTP_ATTEMPT']
            self.assertEqual(len(sends), client.session.get.call_count + client.session.post.call_count)
            self.assertEqual([(r['tool_args']['attempt'], r['tool_args'].get('status')) for r in sends[:3]], [(1, None), (2, 429), (3, 200)])
            self.assertEqual(sends[0]['result'], 'request_error')
            self.assertEqual([r['tool_args']['operation'] for r in rows if r['action'] == 'CACHE_HIT'], ['get_json', 'get_text', 'download_pdf'])

    def test_concurrent_run_isolation_and_exception_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            gate = threading.Barrier(2)

            def job(source):
                trace = TraceWriter(source, Path(tmp) / source)
                with self.assertRaises(ValueError), request_trace(trace):
                    gate.wait(timeout=5)
                    cache_hit(source, 'get_json')
                    raise ValueError()
                cache_hit('http', 'get_text')
                return trace

            with ThreadPoolExecutor(2) as pool:
                traces = list(pool.map(job, ['openalex', 'acl']))
            for trace in traces:
                row = json.loads(trace.path.read_text(encoding='utf-8'))
                self.assertEqual((row['run_id'], row['tool']), (trace.run_id, trace.run_id))
