"""Run the unmodified supplied exact checks and validate their printed results."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


HERE = Path(__file__).resolve().parent
SCRIPTS = ("verify_85.py", "verify_covers.py", "verify_entropy.py")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def validate(name: str, output: str) -> str:
    """Check actual results: the supplied scripts do not assert all of them."""
    if name == "verify_85.py":
        require(len(re.findall(r"failures = 0", output)) == 2,
                "Both 128-coalition checks must report zero failures")
        require("Table 1 mismatches: 0" in output and
                " product mod 17 = 11" in output,
                "The reconstruction determinant table or product differs")
        require(len(re.findall(r"paper=\s*\d+ OK", output)) == 14,
                "All fourteen reconstruction determinants must match")
        for marker in (
            "share ranks: [8, 8, 8, 8, 8, 8, 8]",
            "singleton (full, rand): (8, 8)  adjacent pair: (13, 13)  nonadjacent pair: (16, 11)",
            "rank of generator (dim C) = 18 of 61 coordinates",
            "dim C-perp = 43",
            "dual dealer rank = 5  dual share ranks = [8, 8, 8, 8, 8, 8, 8]",
            "randomness dimension of dual = 38",
        ):
            require(marker in output, "Missing or incorrect rank/dimension: " + marker)
        return "Two 128-coalition checks, fourteen determinants, and dimensions match"

    if name == "verify_covers.py":
        require("TOTAL FAILURES: 0" in output and
                len(re.findall(r"failures 0", output)) == 12,
                "All six graph constructions and six cyclic duals must pass")
        for dimension in (25, 31, 37, 44, 36, 46):
            require("randomness dim " + str(dimension) in output,
                    "Missing expected randomness dimension: " + str(dimension))
        require(output.count("ratio 4/2") == 6 and
                output.count("ratio 7/4") == 6,
                "The reported construction ratios differ")
        return "Twelve sufficient extremal-coalition checks pass across six constructions"

    if name == "verify_entropy.py":
        require(len(re.findall(r"elemental violations = 0", output)) == 3 and
                "elemental violations = 2" in output,
                "The three valid endpoint samples or deliberate invalid control differ")
        require("I(XA;XB|XC) = 0   I(XA;XC|XB) = 0" in output and
                "mask 90 = Q+2 for Q = mask 86: True" in output,
                "The representative Double Markov or rotation check differs")
        require(len(re.findall(r"identity OK, authorization premises OK", output)) == 8,
                "All eight finite-j nine-inequality tests must match")
        require(output.count("identity HOLDS") == 4 and
                "FAILS" not in output and "DOES NOT HOLD" not in output,
                "Appendix B/C exact coefficient identities must match")
        return "Endpoint samples and control, eight finite-j identities, and four B/C expansions match"

    raise ValueError("Unexpected script: " + name)


def run(output_directory: Path | None) -> dict:
    supplied = json.loads((HERE / "source_hashes.json").read_text(encoding="utf-8"))
    hashes = {}
    for name, expected in supplied["files"].items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        require(actual == expected, "Supplied source hash mismatch: " + name)
        hashes[name] = actual

    if output_directory is not None:
        output_directory.mkdir(parents=True, exist_ok=True)

    results = []
    for name in SCRIPTS:
        completed = subprocess.run(
            [sys.executable, str(HERE / name)], cwd=HERE,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="strict", timeout=120,
        )
        output = completed.stdout + completed.stderr
        if output_directory is not None:
            (output_directory / (name + ".log")).write_text(output, encoding="utf-8")
        require(completed.returncode == 0,
                name + " exited with status " + str(completed.returncode) + "\n" + output)
        conclusion = validate(name, output)
        results.append({
            "script": name, "exit_code": completed.returncode,
            "validated": True, "conclusion": conclusion,
        })

    report = {
        "status": "passed",
        "checks": results,
        "source_hashes": hashes,
        "scope": "Three supplied exact-arithmetic programs with explicit output validation; numerical LP programs excluded",
        "provenance": "External AI-assisted review, not independent human peer review",
    }
    if output_directory is not None:
        (output_directory / "results.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        help="Optional directory for stdout/stderr logs and results.json")
    args = parser.parse_args()
    try:
        report = run(args.output)
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
        print("External exact review checks failed: " + str(error), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
