"""Entrypoint for the friendly-robot-bakes-bread one-image entry.

The rendered image (entry.png, drawn by render_image.py) sits next to
this script in the repo root. Running this script places an exact copy
of it into the grader's output directory, so the delivered image is
always the one we authored and eyeballed. The source is verified first:
it must exist and be a PNG — a missing or truncated render fails loudly
instead of shipping a broken entry.
"""
from pathlib import Path
import hashlib
import os

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def source_image() -> Path:
    """Path of the rendered image sitting beside this script."""
    return Path(__file__).resolve().parent / "entry.png"


def destination_dir() -> Path:
    """Grader output dir from the environment, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def checked_image_bytes(path: Path) -> bytes:
    """Read the entry image, refusing a missing or non-PNG file."""
    if not path.is_file():
        raise SystemExit(f"entry image missing: {path}")
    data = path.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit(f"entry image is not a PNG: {path}")
    return data


def deliver() -> Path:
    """Copy entry.png byte-for-byte into the output directory."""
    data = checked_image_bytes(source_image())
    out = destination_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    target.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"delivered {target} ({len(data)} bytes, sha256 {digest})")
    return target


if __name__ == "__main__":
    deliver()
