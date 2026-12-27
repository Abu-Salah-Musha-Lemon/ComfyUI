"""Google Drive persistence helpers."""
from pathlib import Path
import shutil


def link_to_drive(local_path, drive_path, label):
    """Preserve local data and refuse conflicting destinations."""
    local = Path(local_path)
    target = Path(drive_path)
    target.mkdir(parents=True, exist_ok=True)
    if local.is_symlink():
        if local.resolve() != target.resolve():
            raise RuntimeError(f"Unexpected symlink: {local}")
        return
    if local.exists():
        if not local.is_dir():
            raise RuntimeError(f"Expected directory: {local}")
        backup = local.with_name(local.name + ".local-backup")
        if backup.exists() or backup.is_symlink():
            raise RuntimeError(f"Backup already exists: {backup}")
        # Preflight conflicts before copying anything.
        for item in local.rglob("*"):
            dest = target / item.relative_to(local)
            if item.is_symlink() or dest.is_symlink():
                raise RuntimeError(f"Unexpected symlink: {item}")
            if dest.exists() and (not item.is_dir() or not dest.is_dir()):
                raise RuntimeError(f"File conflict: {dest}; resolve manually before retrying")
        for item in local.rglob("*"):
            dest = target / item.relative_to(local)
            if item.is_dir():
                dest.mkdir(parents=True, exist_ok=True)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                with item.open("rb") as src, dest.open("xb") as dst:
                    try:
                        shutil.copyfileobj(src, dst)
                    except BaseException:
                        dst.close()
                        dest.unlink()
                        raise
        local.rename(backup)
        try:
            local.symlink_to(target, target_is_directory=True)
        except OSError:
            backup.rename(local)
            raise
        print(f"Original files preserved at {backup}")
    else:
        local.symlink_to(target, target_is_directory=True)
    print(f"{label} points to Google Drive: {target}")
