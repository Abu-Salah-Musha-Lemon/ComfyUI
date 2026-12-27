"""PyTorch runtime checks."""
import subprocess
import sys


def verify_torch(require_cuda):
    code = "import sys; import torch, torchvision, torchaudio; print(torch.__version__, torch.version.cuda); "
    if require_cuda:
        code += "torch.cuda.is_available() or sys.exit('ERROR: No CUDA GPU detected. Open Runtime > Change runtime type > select a GPU > Save, then rerun. For CPU execution, use the dedicated CPU notebook.'); print(torch.cuda.get_device_name(0)); torch.zeros(1, device='cuda')"
    else:
        code += "torch.zeros(1, device='cpu')"
    subprocess.run([sys.executable, "-c", code], check=True)
