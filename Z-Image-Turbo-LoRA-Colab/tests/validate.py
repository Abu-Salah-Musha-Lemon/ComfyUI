"""Offline checks. No network, credentials, model weights or GPU needed."""
import ast
import json
import socket
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def main():
    nb = json.loads((ROOT/"Z_Image_Turbo_LoRA_Colab.ipynb").read_text())
    assert nb["nbformat"] == 4
    ids = [c["id"] for c in nb["cells"]]
    assert len(set(ids)) == len(ids)
    srcs = []
    for c in nb["cells"]:
        if c["cell_type"] == "code":
            assert c["outputs"] == [] and c["execution_count"] is None
            srcs.append("".join(c["source"]))
            compile(srcs[-1], c["id"], "exec")
    print("PASS notebook syntax, IDs and clean outputs")
    tree = ast.parse(next(s for s in srcs if "BASE_WORKFLOW =" in s))
    expected = {"BASE_WORKFLOW": "z_image_turbo_base.json",
                "LORA_WORKFLOW": "z_image_turbo_lora.json"}
    found = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in expected:
                graph = ast.literal_eval(node.value)
                assert graph == json.loads((ROOT/"workflows"/expected[name]).read_text())
                found.add(name)
                nodes = {n["id"]: n for n in graph["nodes"]}
                assert len(nodes) == len(graph["nodes"])
                seen = set()
                for lid,a,slot,b,target,typ in graph["links"]:
                    assert lid not in seen
                    seen.add(lid)
                    out, inp = nodes[a]["outputs"][slot], nodes[b]["inputs"][target]
                    assert out["type"] == inp["type"] == typ
                    assert lid in out["links"] and inp["link"] == lid
                for n in nodes.values():
                    assert all(i["link"] in seen for i in n["inputs"])
                    assert all(set(o["links"]) <= seen for o in n["outputs"])
                assert any(n["type"] == "SaveImage" for n in nodes.values())
                if name == "LORA_WORKFLOW":
                    edges = {(nodes[a]["type"], nodes[b]["type"]) for _,a,_,b,_,_ in graph["links"]}
                    assert ("UNETLoader","LoraLoaderModelOnly") in edges
                    assert ("LoraLoaderModelOnly","ModelSamplingAuraFlow") in edges
                print("PASS graph and embedded equality:", expected[name])
    assert found == set(expected)
    tree = ast.parse(next(s for s in srcs if "def find_port(" in s))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name=="find_port")
    env = {"socket":socket}
    exec(compile(ast.Module(body=[fn],type_ignores=[]),"port-test","exec"),env)
    first = env["find_port"]()
    with socket.socket() as s:
        s.bind(("127.0.0.1",first))
        assert env["find_port"]() != first
    print("PASS occupied-port fallback")

if __name__ == "__main__":
    main()
