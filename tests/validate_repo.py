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
    data = json.loads((ROOT / "Z_Turbo_Dual_Drive_Studio.ipynb").read_text())
    sources = ["".join(c["source"]) for c in data["cells"] if c["cell_type"] == "code"]
    cell3 = next(s for s in sources if "def resolve_official(" in s)
    tree = ast.parse(cell3)
    wanted = {"drive_entries", "try_drive", "resolve_official", "matches_drive"}
    fns = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in wanted]
    assert {f.name for f in fns} == wanted, "fallback helpers missing from notebook"
    with TemporaryDirectory() as work:
        calls = []
        def copy(e, p):
            calls.append(e["source"])
            if e["source"] == "Drive 1":
                raise OSError("mock network error")
            p.write_bytes(b"valid")
        def download(url, p):
            calls.append("HF")
            p.write_bytes(b"valid")
        def valid(p):
            return p.exists() and p.read_bytes() == b"valid"
        e = {"name": "model.safetensors", "path": "model.safetensors", "size": "5"}
        env = dict(WORKSPACE=Path(work), LABELS=["Drive 1", "Drive 2"],
                   connected={"Drive 1", "Drive 2"},
                   drive_catalog={"Drive 1": [dict(e, source="Drive 1")],
                                  "Drive 2": [dict(e, source="Drive 2")]},
                   ORDER=["drive", "hf"], copy_drive=copy, download=download,
                   valid=valid, status=lambda *a: None, maybe_save=lambda p: None,
                   BASE="https://example.invalid/", save_plan={})
        exec(compile(ast.Module(body=fns, type_ignores=[]), "mock", "exec"), env)
        resolve = env["resolve_official"]
        target = Path(work) / "models" / "vae" / "model.safetensors"

        # 1. Drive 1 fails, Drive 2 succeeds
        path, label = resolve("vae", "model.safetensors")
        assert Path(path).exists() and label == "Drive 2 (copied)", label
        assert calls == ["Drive 1", "Drive 2"], calls

        # 2. Existing valid local copy is reused without any network call
        calls.clear()
        resolve("vae", "model.safetensors")
        assert not calls, calls

        # 3. Nothing in Drive, Hugging Face order -> download
        target.unlink()
        env["drive_catalog"] = {"Drive 1": [], "Drive 2": []}
        calls.clear()
        resolve("vae", "model.safetensors")
        assert calls == ["HF"], calls

        # 4. Drive only and the file is not in Drive -> clear failure, no download
        env["ORDER"] = ["drive"]
        target.unlink()
        calls.clear()
        try:
            resolve("vae", "model.safetensors")
        except RuntimeError:
            pass
        else:
            raise AssertionError("Drive-only mode must fail when the file is missing")
        assert not calls, calls
    print("PASS fallback: Drive 1 error to Drive 2, local reuse, Hugging Face fallback, Drive-only failure")

if __name__=="__main__":
    validate_notebooks()
    validate_workflows()
    test_fallback()
