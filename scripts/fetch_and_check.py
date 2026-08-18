#!/usr/bin/env python3
"""Fetch-and-check — the center verifies only the relationship.

For every pinned corner: clone at the pinned commit, assert HEAD equals the
pin, assert the pins here match ATTESTATION.md, and — where the corner carries
kernel.txt — verify the seal (217 bytes, nine lines, the Codex hash).

Deterministic. Stdlib + git only. Exit 1 on any failure; prints PASS/FAIL per corner.
"""

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

SEAL = "feaa46b4147d4e023cdd3fd59c051d063e8ec654ee7b38a481dcd5e4c781859b"
SEAL_BYTES = 217
SEAL_LINES = 9

PINS = {
    "circle (tdm-5f)": {
        "url": "https://github.com/5qln/tdm-5f.git",
        "commit": "091c955b91106596ab8ae1be2c958574f4d998ae",
    },
    "machine (fractal-resolved)": {
        "url": "https://github.com/5qln/fractal-resolved.git",
        "commit": "4411779191a5c37c503d5fcd3af07291f047aa07",
    },
    "brand (hermes-5qln-plugin)": {
        "url": "https://github.com/5qln/hermes-5qln-plugin.git",
        "commit": "17c9b7fa917151b85cd139c30360a4945788d8a7",
    },
}

REPO_ROOT = Path(__file__).resolve().parent.parent


def seal_ok(data: bytes) -> tuple[bool, str]:
    if len(data) != SEAL_BYTES:
        return False, f"{len(data)} bytes (want {SEAL_BYTES})"
    if data.count(b"\n") != SEAL_LINES:
        return False, f"{data.count(b'\n')} newlines (want {SEAL_LINES})"
    if hashlib.sha256(data).hexdigest() != SEAL:
        return False, "hash mismatch"
    return True, "sealed"


def attestation_consistent() -> bool:
    att = (REPO_ROOT / "ATTESTATION.md").read_text(encoding="utf-8")
    idx = (REPO_ROOT / "INDEX.md").read_text(encoding="utf-8")
    for name, pin in PINS.items():
        prefix = pin["commit"][:12]
        if prefix not in att:
            print(f"FAIL attestation-chain: pin {name} ({prefix}) absent from ATTESTATION.md")
            return False
        if prefix not in idx:
            print(f"FAIL index: pin {name} ({prefix}) absent from INDEX.md")
            return False
    return True


def main() -> int:
    print("=== fetch-and-check: the center verifies the relationship ===")
    if not attestation_consistent():
        return 1
    print("PASS attestation-chain: every pin named in INDEX.md and ATTESTATION.md")
    failures = 0
    for name, pin in PINS.items():
        with tempfile.TemporaryDirectory() as td:
            clone = subprocess.run(
                ["git", "clone", "-q", "--filter=blob:none", pin["url"], td],
                capture_output=True, text=True, timeout=300,
            )
            if clone.returncode != 0:
                print(f"FAIL {name}: clone failed — {clone.stderr.strip()[:200]}")
                failures += 1
                continue
            head = subprocess.run(
                ["git", "-C", td, "rev-parse", "HEAD"],
                capture_output=True, text=True, timeout=60,
            ).stdout.strip()
            if head != pin["commit"]:
                print(f"FAIL {name}: HEAD {head[:12]} != pin {pin['commit'][:12]}")
                failures += 1
                continue
            k = Path(td) / "kernel.txt"
            if k.exists():
                ok, why = seal_ok(k.read_bytes())
                if not ok:
                    print(f"FAIL {name}: kernel.txt {why}")
                    failures += 1
                    continue
                print(f"PASS {name}: pin holds; kernel.txt {why} ({SEAL_BYTES} bytes)")
            else:
                print(f"PASS {name}: pin holds")
    print(f"=== {'ALL PASS' if failures == 0 else f'{failures} FAILURE(S)'} ===")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
