"""Offline-only tests; no provider requests or real experiment writes."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import harness4 as h

class NoBoardTests(unittest.TestCase):
    def fake(self, model, usage):
        def call(system, messages):
            self.assertNotIn('shared', system)
            self.assertNotIn('"action":"post"', system)
            self.assertTrue(all('TEAM BOARD:' not in m['content'] for m in messages))
            # Deliberately try posting: must be invalid and never reach another agent.
            if len(messages) == 1: return '{"action":"post","text":"SECRET_OTHER_AGENT"}', None
            self.assertNotIn('SECRET_OTHER_AGENT', messages[-1]['content'])
            return json.dumps({'action':'submit','answers':h.h.ANS}), None
        return call, (0,0), False

    def test_isolation_and_budget(self):
        with patch.object(h, 'make_llm', self.fake), patch.object(h, 'spent', return_value=0), patch.object(h, 'CK', None):
            r=h.run('glm', 'P3', 'nob4', 4000)
        self.assertTrue(r['complete'])
        self.assertEqual(r['board'], [])
        self.assertEqual(r['total_subs'], 8)
        self.assertEqual(len(r['trace']), 12)
        for agent in range(4):
            self.assertEqual(sum('gsub' in e for e in r['trace'] if e['agent']==agent), 2)

    def test_resume_at_round_boundary(self):
        saved=[]
        def fake(model, usage):
            def call(system, messages):
                if len(messages) > 1: raise RuntimeError('simulated interruption')
                return '{"action":"note","text":"private"}', None
            return call,(0,0),False
        with tempfile.TemporaryDirectory() as d:
            ck=str(Path(d)/'test.progress')
            with patch.object(h,'CK',ck), patch.object(h,'spent',return_value=0):
                with patch.object(h,'make_llm',fake):
                    with self.assertRaises(RuntimeError): h.run('glm','E3','nob4',4001)
                state=json.loads(Path(ck).read_text());self.assertEqual(state['round'],1)
                def finish(model,usage):
                    return lambda system,msgs:(json.dumps({'action':'submit','answers':h.h.ANS}),None),(0,0),False
                with patch.object(h,'make_llm',finish): r=h.run('glm','E3','nob4',4001)
            self.assertTrue(r['complete']);self.assertEqual(r['total_subs'],8)
            self.assertEqual(len(r['trace']),12)
            self.assertEqual(r['trace'][:4],state['trace'])

if __name__=='__main__': unittest.main()
