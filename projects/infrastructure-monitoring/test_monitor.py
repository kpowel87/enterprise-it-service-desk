import unittest
from monitor import Monitor, sample, detect, demo


class MonitorTests(unittest.TestCase):
    def test_all_faults(self):
        expected = {'cpu': 'cpu_high', 'memory': 'ram_high', 'disk': 'disk_high',
                    'dns': 'dns_failure', 'network': 'network_failure',
                    'app': 'application_failure', 'agent': 'agent_unavailable',
                    'logs': 'error_burst'}
        for scenario, category in expected.items():
            with self.subTest(scenario=scenario):
                self.assertEqual(set(detect(sample(scenario))), {category})

    def test_healthy(self):
        self.assertEqual(detect(sample('healthy')), {})

    def test_correlation(self):
        self.assertEqual(len(detect(sample('network'))['network_failure']), 3)

    def test_transient(self):
        m = Monitor()
        self.assertEqual(m.observe(sample('cpu'), 0), [])
        self.assertEqual(m.observe(sample('healthy'), 1), [])
        self.assertEqual(m.events, [])

    def test_detection_and_recovery(self):
        events = demo()
        self.assertEqual(len(events), 2)
        self.assertEqual(events[0]['detected_tick'], 2)
        self.assertEqual(events[1]['cleared_tick'], 3)
        self.assertEqual(events[1]['status'], 'cleared')

    def test_no_duplicate(self):
        m = Monitor()
        for tick in range(5):
            m.observe(sample('disk'), tick)
        self.assertEqual(len(m.events), 1)

    def test_agent_loss_not_recovery(self):
        m = Monitor()
        m.observe(sample('cpu'), 0)
        m.observe(sample('cpu'), 1)
        m.observe(sample('agent'), 2)
        self.assertIn('cpu_high', m.active)
        m.observe(sample('agent'), 3)
        self.assertIn('agent_unavailable', m.active)
        m.observe(sample('healthy'), 4)
        self.assertEqual(m.active, {})


if __name__ == '__main__':
    unittest.main()
