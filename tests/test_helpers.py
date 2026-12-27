import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from scripts import dependencies, downloader, launcher, tunnel, workspace

class Helpers(unittest.TestCase):
    def test_cpu(self):
        with patch.object(dependencies.subprocess, 'run') as run:
            dependencies.verify_torch(False)
            self.assertIn("device='cpu'", run.call_args.args[0][2])
            self.assertTrue(run.call_args.kwargs['check'])
    def test_gpu(self):
        with patch.object(dependencies.subprocess, 'run') as run:
            dependencies.verify_torch(True)
            self.assertIn('torch.cuda.is_available()', run.call_args.args[0][2])
    def test_tensor_header(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'model.safetensors'
            h = json.dumps({'x': {'dtype':'U8','shape':[2],'data_offsets':[0,2]}}).encode()
            p.write_bytes(len(h).to_bytes(8,'little')+h+b'ab')
            self.assertTrue(downloader.valid_safetensors(p))
            p.write_bytes(p.read_bytes()[:-1])
            self.assertFalse(downloader.valid_safetensors(p))
    def test_missing_tensor(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(downloader.valid_safetensors(Path(d)/'missing'))
    def test_workspace_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            a,b = Path(d)/'local',Path(d)/'drive'
            a.mkdir(); b.mkdir()
            (a/'x').write_text('local'); (b/'x').write_text('drive')
            with self.assertRaises(RuntimeError): workspace.link_to_drive(a,b,'test')
            self.assertEqual((a/'x').read_text(),'local')
            self.assertEqual((b/'x').read_text(),'drive')
    def test_stop_running(self):
        p=Mock(); p.poll.return_value=None
        launcher.stop_process(p)
        p.terminate.assert_called_once(); p.wait.assert_called_once_with(timeout=10)
    def test_stop_exited(self):
        p=Mock(); p.poll.return_value=0
        launcher.stop_process(p); p.terminate.assert_not_called()
    def test_server_exited(self):
        p=Mock(); p.poll.return_value=1
        with self.assertRaises(RuntimeError): launcher.wait_for_server(p,8188,Path('log'))
    def test_server_timeout(self):
        with self.assertRaises(TimeoutError): launcher.wait_for_server(Mock(),8188,Path('log'),timeout=0)
    def test_tunnel_url(self):
        p=Mock(); p.poll.return_value=None
        log=Mock(); log.read_text.return_value='https://example.trycloudflare.com'
        self.assertEqual(tunnel.wait_for_tunnel(p,log),'https://example.trycloudflare.com')
    def test_tunnel_timeout(self):
        with self.assertRaises(TimeoutError): tunnel.wait_for_tunnel(Mock(),Mock(),timeout=0)
    def test_config(self):
        data=json.loads((Path(__file__).resolve().parents[1]/'configs/models.json').read_text(encoding='utf-8'))
        self.assertEqual(data['schema_version'],1)
        self.assertTrue(data['models'])
        for model in data['models'].values():
            self.assertTrue(model['url'].startswith('https://'))
            path=Path(model['destination'])
            self.assertFalse(path.is_absolute()); self.assertNotIn('..',path.parts)
