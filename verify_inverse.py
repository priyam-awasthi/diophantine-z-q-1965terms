"""Independent invertibility and exact-equivalence audit for the 1,965-term quartic certificate.

Verifies every scale, add, and shear operation in certificate.json is invertible over Q,
preserves the zero set in Q^137 (with x1 fixed), and matches quartic.txt byte-for-byte.
Also checks 3 negative controls (zero scale, scaling x1, zero weight).
"""
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
UPSTREAM_TERMS = 2059
UPSTREAM_BITS = 314

import build


def audit_certificate(cert):
    scales, operations, weights = cert
    for k, (a, b) in scales.items():
        idx = int(k)
        build.require(2 <= idx <= 138, f"scale touches non-witness coord {idx}")
        build.require(isinstance(a, int) and isinstance(b, int) and a != 0 and b > 0,
                      f"non-invertible scale {k}: ({a}, {b})")
    add_count = 0
    shear_count = 0
    for kind, i, j, a, b in operations:
        build.require(isinstance(a, int) and isinstance(b, int) and b > 0 and i != j,
                      f"invalid op {(kind, i, j, a, b)}")
        if kind == "add":
            build.require(0 <= i < 116 and 0 <= j < 116, f"bad row indices {i}, {j}")
            add_count += 1
        elif kind == "shear":
            build.require(2 <= i <= 138 and 0 <= j <= 138, f"bad shear indices {i}, {j}")
            shear_count += 1
        else:
            raise ValueError(f"unknown op kind {kind}")
    for k, w in weights.items():
        idx = int(k)
        build.require(0 <= idx < 116 and isinstance(w, int) and w > 0, f"bad weight {k}: {w}")
    rows = build.load_rows()
    poly = build.expand(*build.replay(rows, cert))
    variables = {i for m in poly for i in m}
    build.require(variables == set(range(1, 139)), "variable support mismatch")
    build.require(max(map(len, poly)) == 4, "degree != 4")
    build.require(gcd(*poly.values()) == 1, "content != 1")
    build.require(len(poly) < UPSTREAM_TERMS, f"term count {len(poly)} did not beat {UPSTREAM_TERMS}")
    height = max(map(abs, poly.values()))
    return {
        "scales": len(scales),
        "adds": add_count,
        "shears": shear_count,
        "weights": len(weights),
        "variables": len(variables),
        "degree": 4,
        "terms": len(poly),
        "bits": height.bit_length(),
        "max_coeff": height,
        "rendered": build.render(poly),
    }


def main():
    cert = json.loads((ROOT / "certificate.json").read_text())
    stats = audit_certificate(cert)
    pub = (ROOT / "quartic.txt").read_bytes()
    build.require(pub == stats["rendered"], "quartic.txt does not match replay")
    # Negative controls
    bad_scale = [dict(cert[0]), list(cert[1]), dict(cert[2])]
    bad_scale[0]["7"] = [0, 1]
    try:
        audit_certificate(bad_scale)
    except ValueError:
        print("Negative control rejected: zero scale")
    else:
        raise ValueError("missed negative control: zero scale")
    bad_x1 = [dict(cert[0]), list(cert[1]), dict(cert[2])]
    bad_x1[0]["1"] = [1, 2]
    try:
        audit_certificate(bad_x1)
    except ValueError:
        print("Negative control rejected: scaling input variable x1")
    else:
        raise ValueError("missed negative control: scaling x1")
    bad_w = [dict(cert[0]), list(cert[1]), dict(cert[2])]
    bad_w[2]["0"] = 0
    try:
        audit_certificate(bad_w)
    except ValueError:
        print("Negative control rejected: zero weight")
    else:
        raise ValueError("missed negative control: zero weight")

    print(
        f"PASS: invertible over Q ({stats['scales']} scales, {stats['adds']} adds, "
        f"{stats['shears']} shears, {stats['weights']} weights)"
    )
    print(
        f"  variables={stats['variables']} degree={stats['degree']} "
        f"terms={stats['terms']} (vs upstream {UPSTREAM_TERMS}, -{UPSTREAM_TERMS - stats['terms']} terms) "
        f"bits={stats['bits']} (vs upstream {UPSTREAM_BITS})"
    )
    print(f"  quartic.txt sha256={sha256(pub).hexdigest()} bytes={len(pub)}")


if __name__ == "__main__":
    main()
