"""Cloudflare tunnel URL discovery."""
import re
import time


def wait_for_tunnel(process, log_path, timeout=60):
    deadline = time.monotonic() + timeout
    pattern = re.compile(r'https://[a-zA-Z0-9-]+\.trycloudflare\.com')
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f'Cloudflare exited ({process.returncode}). See {log_path}')
        match = pattern.search(log_path.read_text(errors='replace'))
        if match:
            return match.group(0)
        time.sleep(1)
    raise TimeoutError(f'Tunnel URL timed out. See {log_path}')
