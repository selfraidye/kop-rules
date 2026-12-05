"""Publish a signed rules.json using a GitHub Actions repository secret."""

from __future__ import annotations

import base64
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from sign_policy import sign


def validate_domains(policy: dict[str, object]) -> None:
    total = 0
    for field in ("domains", "suffixes"):
        values = policy.get(field, [])
        if not isinstance(values, list):
            raise ValueError(f"{field} must be a JSON array")
        total += len(values)
        for domain in values:
            if not isinstance(domain, str) or len(domain) > 253 or "." not in domain:
                raise ValueError(f"{field} contains an invalid domain")
            if domain != domain.lower() or any(
                not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                for label in domain.split(".")
            ):
                raise ValueError(f"{field} must contain lowercase domains, without URLs or *")
            if re.fullmatch(r"[0-9.]+", domain):
                raise ValueError(f"{field} must contain domains, not IP addresses")
    if not 1 <= total <= 10000:
        raise ValueError("The whitelist must contain 1-10000 domains")


def publish(root: Path, private_pem: str) -> None:
    if not private_pem.strip():
        raise ValueError("Add the RULES_SIGNING_KEY repository secret before publishing")
    try:
        key = serialization.load_pem_private_key(private_pem.encode(), password=None)
    except (ValueError, TypeError):
        raise ValueError("RULES_SIGNING_KEY must contain the complete PEM private key") from None
    if not isinstance(key, Ed25519PrivateKey):
        raise ValueError("RULES_SIGNING_KEY must be an Ed25519 private key")
    public = key.public_key()
    expected = base64.b64decode((root / "public-key.txt").read_text().strip(), validate=True)
    actual = public.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    if actual != expected:
        raise ValueError("The signing secret does not match public-key.txt")
    policy = json.loads((root / "policy.json").read_text(encoding="utf-8-sig"))
    if not isinstance(policy, dict) or policy.get("mode") != "whitelist":
        raise ValueError("policy.json must be an object with mode whitelist")
    if type(policy.get("version")) is not int:
        raise ValueError("version must be a positive integer")
    validate_domains(policy)
    output = root / "rules.json"
    if output.exists():
        envelope = json.loads(output.read_text())
        payload = base64.b64decode(envelope["payload"], validate=True)
        public.verify(base64.b64decode(envelope["signature"], validate=True), payload)
        previous = json.loads(payload)
        if policy["version"] < previous["version"] or (
            policy["version"] == previous["version"] and policy != previous
        ):
            raise ValueError("Increase version whenever policy.json changes")
    # Reuse the firmware project's signer. No private key is written into the checkout.
    with tempfile.TemporaryDirectory(prefix="karma-sign-") as directory:
        private = Path(directory) / "key.pem"
        with os.fdopen(os.open(private, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as f:
            f.write(private_pem)
        candidate = Path(directory) / "rules.json"
        sign(root / "policy.json", private, candidate)
        envelope = json.loads(candidate.read_text())
        public.verify(base64.b64decode(envelope["signature"]),
                      base64.b64decode(envelope["payload"]))
        output.write_bytes(candidate.read_bytes())


def main() -> None:
    try:
        publish(Path.cwd(), os.environ.get("RULES_SIGNING_KEY", ""))
    except Exception as error:
        if isinstance(error, ValueError):
            print(str(error), file=sys.stderr)
        else:
            print("Policy signing failed; check JSON, the existing signature and file paths.",
                  file=sys.stderr)
        raise SystemExit(1) from None
    print("Signed policy validated; rules.json is ready.")


if __name__ == "__main__":
    main()
