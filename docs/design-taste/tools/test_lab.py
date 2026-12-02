"""Protocol tests; synthetic metadata/votes are for testing only, never evidence of model performance."""
import json,tempfile,unittest
from pathlib import Path
import lab
class LabTests(unittest.TestCase):
    def test_registry(self):
        cases=lab.load('cases/cases.json');tasks=lab.load('benchmarks/tasks.json')
        self.assertEqual(len({x['id'] for x in cases}),8)
        self.assertEqual(len({x['id'] for x in tasks}),12)
        self.assertEqual(sum(x['split']=='screen' for x in tasks),6)
        self.assertTrue(all(c['preferred'] in 'AB' for c in cases))
    def test_prepare_and_review(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);lab.prepare(root,'screen',['A','F']);m=json.loads((root/'manifest.json').read_text())
            for c in m['tasks']:
                a=root/c['id']/'A';b=root/c['id']/'F';self.assertEqual((a/'index.html').read_bytes(),(b/'index.html').read_bytes());self.assertEqual((a/'BRIEF.md').read_bytes(),(b/'BRIEF.md').read_bytes())
                for p in [a,b]:(p/'capture.png').write_bytes(b'placeholder used only in this unit test')
            with self.assertRaises(ValueError):lab.blind(root,42)
            lab.blind(root,42,True)
            with self.assertRaises(ValueError):lab.score(root,root/'blind/ballot.json')
    def test_score(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);lab.dump(root/'blind/review-mode.json',{'mode':'comparative'});lab.dump(root/'private-key.json',[{'pair':'p','case':'x','baseline':'A','candidate':'F','left':'F','right':'A'},{'pair':'q','case':'x','baseline':'B','candidate':'F','left':'B','right':'F'}]);v=[{'pair':'p','reviewer':'synthetic','task_preference':'left','visual_preference':'tie'},{'pair':'q','reviewer':'synthetic','task_preference':'left','visual_preference':'right'}];lab.dump(root/'votes.json',v);lab.score(root,root/'votes.json');r=json.loads((root/'preference-summary.json').read_text())['results'];self.assertEqual(r['A:F']['task_preference']['win'],1);self.assertEqual(r['B:F']['task_preference']['loss'],1);self.assertEqual(r['B:F']['visual_preference']['win'],1);lab.dump(root/'votes.json',v+v)
            with self.assertRaises(ValueError):lab.score(root,root/'votes.json')
if __name__=='__main__':unittest.main()
