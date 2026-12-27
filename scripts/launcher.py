"""Local server process and readiness helpers."""
import subprocess
import time
from urllib.request import urlopen


def stop_process(process):
    if process is not None and process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)


def start_process(command, log_path, workspace):
    with log_path.open('w') as log:
        return subprocess.Popen(command, cwd=workspace, stdout=log, stderr=subprocess.STDOUT)


def wait_for_server(process, port, log_path, timeout=240):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f'ComfyUI exited ({process.returncode}). See {log_path}')
        try:
            with urlopen(f'http://127.0.0.1:{port}/system_stats', timeout=2) as response:
                if response.status == 200:
                    return
        except OSError:
            pass
        time.sleep(1)
    raise TimeoutError(f'ComfyUI startup timed out. See {log_path}')
