import time
import unittest
from fastapi.testclient import TestClient
from demo.api import create_app


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app('replay'))

    def test_static_health_and_actual_examples(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertEqual(self.client.get('/static/app.js').status_code, 200)
        health = self.client.get('/api/health').json()
        self.assertFalse(health['live_available'])
        rows = self.client.get('/api/examples').json()['items']
        self.assertEqual(len(rows), 6)
        self.assertEqual(sum(r['correct'] for r in rows), 3)
        for row in rows:
            actual = self.client.get('/api/examples/'+row['id']).json()
            self.assertEqual(actual['prediction'],row['prediction'])
            self.assertEqual(actual['mode'],'replay')
            self.assertAlmostEqual(sum(actual['label_scores'].values()),1,places=5)
        self.assertEqual(self.client.get('/api/examples/not-found').status_code,404)

    def test_live_disabled_never_returns_replay(self):
        response = self.client.post('/api/verify',json={'claim':'Câu mới','evidence':'Bằng chứng mới'})
        self.assertEqual(response.status_code,503)
        self.assertNotIn('prediction',response.json())

    def test_metrics_match_saved_predictions(self):
        data = self.client.get('/api/metrics').json()
        self.assertEqual(data['test']['correct'],3022)
        self.assertEqual(data['test']['n'],3538)
        self.assertAlmostEqual(data['test']['accuracy'],3022/3538)
        self.assertEqual(sum(sum(row) for row in data['test']['confusion']),3538)

    def test_invalid_input(self):
        for data in [{'claim':' ','evidence':'abc'},{'claim':4,'evidence':'abc'},
                     {'claim':'a','evidence':'b','gold_label':'Supports'},
                     {'claim':'a'*4001,'evidence':'b'},{'claim':'a','evidence':'b'*60001}]:
            self.assertEqual(self.client.post('/api/verify',json=data).status_code,422)


class FakePredictor:
    def predict(self,claim,evidence):
        return {'prediction':'Refutes','label_scores':{'Supports':0.1,'Refutes':0.8,'Not_Enough_Information':0.1},
                'evidence_used':evidence,'evidence_truncated':False,'retrieval_applied':False}


class LiveContractTests(unittest.TestCase):
    # Fake predictor tests ONLY HTTP routing/lifecycle; these are not model tests.
    def test_ready_live_route_and_busy_guard(self):
        app = create_app('live',predictor_factory=FakePredictor)
        with TestClient(app) as client:
            for _ in range(100):
                if client.get('/api/health').json()['live_available']:
                    break
                time.sleep(0.01)
            self.assertTrue(client.get('/api/health').json()['live_available'])
            data = client.post('/api/verify',json={'claim':'a','evidence':'b'}).json()
            self.assertEqual(data['mode'],'live')
            self.assertEqual(data['prediction'],'Refutes')
            self.assertIn('request_id',data)
            self.assertGreaterEqual(data['latency_ms'],0)
            app.state.inference_busy=True
            self.assertEqual(client.post('/api/verify',json={'claim':'a','evidence':'b'}).status_code,429)

    def test_remote_mode_contract_and_error(self):
        app = create_app('remote', predictor_factory=FakePredictor)
        with TestClient(app) as client:
            for _ in range(100):
                if client.get('/api/health').json()['live_available']:
                    break
                time.sleep(0.01)
            health = client.get('/api/health').json()
            self.assertEqual(health['mode'], 'remote')
            self.assertTrue(health['live_available'])
            data = client.post('/api/verify', json={'claim': 'a', 'evidence': 'b'}).json()
            self.assertEqual(data['mode'], 'live')
            self.assertEqual(data['prediction'], 'Refutes')

        bad_app = create_app('remote', remote_url='not-a-url')
        with TestClient(bad_app) as client:
            for _ in range(100):
                if client.get('/api/health').json()['model_status'] == 'error':
                    break
                time.sleep(0.01)
            self.assertFalse(client.get('/api/health').json()['live_available'])
            self.assertEqual(client.post('/api/verify', json={'claim': 'a', 'evidence': 'b'}).status_code, 503)


if __name__ == '__main__':
    unittest.main()
