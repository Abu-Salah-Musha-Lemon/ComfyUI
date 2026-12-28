"""Offline validation; no credentials, network, GPU or model downloads needed."""
import ast
import json
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]

def validate_notebooks():
    for path in ROOT.rglob("*.ipynb"):
        data = json.loads(path.read_text())
        assert data["nbformat"] == 4
        ids = [c["id"] for c in data["cells"]]
        assert len(ids) == len(set(ids))
        for i, cell in enumerate(data["cells"]):
            if cell["cell_type"] == "code":
                assert cell["outputs"] == [] and cell["execution_count"] is None
                compile("".join(cell["source"]), f"{path.name}:{i}", "exec")
        print(f"PASS notebook: {path.relative_to(ROOT)}")

def validate_workflows():
    for path in (ROOT/"workflows").glob("*.json"):
        data = json.loads(path.read_text())
        nodes = {n["id"]: n for n in data["nodes"]}
        assert len(nodes) == len(data["nodes"])
        seen = set()
        for lid, a, slot, b, targetslot, typ in data["links"]:
            assert lid not in seen; seen.add(lid)
            out = nodes[a]["outputs"][slot]
            inp = nodes[b]["inputs"][targetslot]
            assert out["type"] == inp["type"] == typ
            assert lid in out["links"] and inp["link"] == lid
        for n in nodes.values():
            for inp in n["inputs"]:
                assert inp["link"] in seen
            for out in n["outputs"]:
                assert set(out["links"]) <= seen
        assert any(n["type"] == "SaveImage" for n in nodes.values())
        print(f"PASS graph: {path.name}")

def test_fallback():
    data = json.loads((ROOT/"Z_Turbo_Dual_Drive_Studio.ipynb").read_text())
    sources = ["".join(c["source"]) for c in data["cells"] if c["cell_type"]=="code"]
    tree = ast.parse(next(s for s in sources if "def resolve_file(" in s))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name=="resolve_file")
    with TemporaryDirectory() as work:
        calls = []
        def copy(e, p):
            calls.append(e["source"])
            if e["source"]=="Drive 1": raise OSError("mock network error")
            p.write_bytes(b"valid")
        def download(url, p):
            calls.append("HF"); p.write_bytes(b"valid")
        def valid(p): return p.exists() and p.read_bytes()==b"valid"
        e = {"name":"model.safetensors","path":"model.safetensors"}
        env = dict(WORKSPACE=Path(work), FOLDERS=[("Drive 1","a"),("Drive 2","b")],
                   drive_catalog={"Drive 1":[dict(e,source="Drive 1")],"Drive 2":[dict(e,source="Drive 2")]},
                   connected={"Drive 1","Drive 2"},status=lambda *x:None,
                   valid=valid,matches_drive=lambda *x:False,copy_drive=copy,
                   maybe_save=lambda p:None,download=download,BASE="https://example.invalid/")
        exec(compile(ast.Module(body=[fn],type_ignores=[]),"mock","exec"),env)
        resolve = env["resolve_file"]
        assert Path(resolve("vae","model.safetensors",True)).exists()
        assert calls == ["Drive 1","Drive 2"]
        env["drive_catalog"]={"Drive 1":[],"Drive 2":[]}; calls.clear()
        assert Path(resolve("vae","model.safetensors",True)).exists() and not calls
        assert Path(resolve("vae","missing.safetensors",True)).exists() and calls==["HF"]
        try: resolve("loras","custom.safetensors",False)
        except FileNotFoundError: pass
        else: raise AssertionError("Do not download unknown custom LoRA")
        assert calls==["HF"]
    print("PASS simulated Drive 1 error, Drive 2 fallback, cache reuse, HF fallback, missing custom LoRA")

if __name__=="__main__":
    validate_notebooks()
    validate_workflows()
    test_fallback()
