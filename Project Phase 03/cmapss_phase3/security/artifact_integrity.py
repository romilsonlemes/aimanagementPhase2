import hashlib
import hmac
import json
from pathlib import Path


def sha256_file(file_path):
    digest = hashlib.sha256()

    with Path(file_path).open("rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            digest.update(block)

    return digest.hexdigest()


def create_manifest(model_path, manifest_path):
    model = Path(model_path)

    manifest = {
        "filename": model.name,
        "sha256": sha256_file(model)
    }

    Path(manifest_path).write_text(
        json.dumps(manifest, indent=4),
        encoding="utf-8"
    )

    return manifest


def verify_model(model_path, manifest_path):
    model = Path(model_path)

    manifest = json.loads(
        Path(manifest_path).read_text(encoding="utf-8")
    )

    if model.name != manifest["filename"]:
        raise RuntimeError("Unexpected model filename")

    actual_hash = sha256_file(model)

    if not hmac.compare_digest(
        actual_hash, manifest["sha256"]
    ):
        raise RuntimeError(
            "Model integrity verification failed"
        )

    return True

