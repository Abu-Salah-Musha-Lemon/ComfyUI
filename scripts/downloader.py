"""Model download and structural validation helpers."""


def valid_safetensors(path):
    import json
    try:
        with path.open("rb") as f:
            header_size = int.from_bytes(f.read(8), "little")
            if not 0 < header_size <= 100_000_000:
                return False
            header = json.loads(f.read(header_size))
        offsets = [v["data_offsets"] for k, v in header.items() if k != "__metadata__"]
        return bool(offsets) and max(end for start, end in offsets) == path.stat().st_size - 8 - header_size
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        return False


def download_model(url, relative_path, workspace):
    """Download to a temporary file; publish only after validation."""
    import subprocess
    from pathlib import Path
    from safetensors import safe_open

    target = Path(workspace) / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)

    def validate(path):
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Missing or empty model: {path}")
        if target.suffix == ".safetensors":
            with safe_open(str(path), framework="np") as model:
                if not model.keys():
                    raise ValueError(f"Empty tensor index: {path}")

    if target.exists():
        validate(target)
        if target.suffix == ".safetensors":
            print(f"Existing model passed structural validation: {target.name}")
            return
        raise RuntimeError(f"Existing model cannot be fully verified: {target}; move it aside to download again")

    partial = target.with_name(target.name + ".part")
    if partial.exists() or partial.is_symlink():
        raise RuntimeError(f"Temporary file already exists: {partial}; inspect or remove it before retrying")
    try:
        subprocess.run(["wget", "--tries=3", "--timeout=60", "-O", str(partial), url], check=True)
        validate(partial)
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)
        partial.rename(target)
    except BaseException:
        if partial.is_file():
            partial.unlink()
        raise
    print(f"Download completed: {target.name}")
