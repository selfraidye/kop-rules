"""Sign a versioned Karma allowlist for publishing on an HTTPS server."""

from __future__ import annotations

import argparse
import base64
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def generate(private: Path, public: Path) -> None:
    key = Ed25519PrivateKey.generate()
    private.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(private, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "wb") as stream:
        stream.write(key.private_bytes(
            serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ))
    data = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    public.write_text(base64.b64encode(data).decode() + "\n", encoding="utf-8")


def sign(source: Path, private: Path, output: Path, china_cidrs: Path | None = None) -> None:
    policy = json.loads(source.read_text(encoding="utf-8-sig"))
    if china_cidrs is not None:
        policy["china_cidrs"] = [
            line.strip() for line in china_cidrs.read_text().splitlines() if line.strip()
        ]
    if not isinstance(policy.get("version"), int) or policy["version"] < 1:
        raise ValueError("Policy version must be a positive integer")
    expires = datetime.fromisoformat(policy["expires"].replace("Z", "+00:00"))
    if expires <= datetime.now(timezone.utc):
        raise ValueError("Policy must expire in the future")
    if policy.get("mode") not in ("gfw-whitelist", "china-direct", "whitelist"):
        raise ValueError("Mode must be whitelist (legacy modes are also accepted)")
    if not policy.get("domains") and not policy.get("suffixes"):
        raise ValueError("At least one allowed domain is required")
    payload = json.dumps(policy, ensure_ascii=False, separators=(",", ":")).encode()
    key = serialization.load_pem_private_key(private.read_bytes(), password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError("Expected an Ed25519 private key")
    envelope = {
        "payload": base64.b64encode(payload).decode(),
        "signature": base64.b64encode(key.sign(payload)).decode(),
    }
    output.write_text(json.dumps(envelope, indent=4) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="action", required=True)
    keygen = subparsers.add_parser("keygen")
    keygen.add_argument("private", type=Path)
    keygen.add_argument("public", type=Path)
    signing = subparsers.add_parser("sign")
    signing.add_argument("source", type=Path)
    signing.add_argument("private", type=Path)
    signing.add_argument("output", type=Path)
    signing.add_argument("--china-cidrs", type=Path)
    args = parser.parse_args()
    if args.action == "keygen":
        generate(args.private, args.public)
    else:
        sign(args.source, args.private, args.output, args.china_cidrs)


if __name__ == "__main__":
    main()
