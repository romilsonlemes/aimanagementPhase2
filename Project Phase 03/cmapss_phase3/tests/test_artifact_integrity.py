import pytest

from security.artifact_integrity import (
    create_manifest,
    verify_model
)


def test_valid_model(tmp_path):
    model = tmp_path / "model.joblib"
    manifest = tmp_path / "MANIFEST.json"

    model.write_bytes(b"original model")

    create_manifest(model, manifest)

    assert verify_model(model, manifest)


def test_tampered_model(tmp_path):
    model = tmp_path / "model.joblib"
    manifest = tmp_path / "MANIFEST.json"

    model.write_bytes(b"original model")

    create_manifest(model, manifest)

    model.write_bytes(b"modified model")

    with pytest.raises(RuntimeError):
        verify_model(model, manifest)

