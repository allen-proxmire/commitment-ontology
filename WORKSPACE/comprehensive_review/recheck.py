"""Reproduce the eight pinned CO desk implementations and lattice control.

Run with Python, NumPy and SciPy:
    python WORKSPACE/comprehensive_review/recheck.py
Optionally pass a directory containing the pinned WORKSPACE subdirectories.
A changed source or reference output is not a reproduction of this baseline.
"""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

BASELINE = "e3b4af945a0c2ec7a02a4d4398bf5a8c0634d0ec"
BLOBS = {
    "c8_chain/c8_chain.py": "6114c8a53a4f31c17c73e520dbbd663212d4ff77",
    "c8_chain/results.txt": "48ec5aceabacf55b38c4ad03ee5fef84233116ab",
    "causal_cone/causal_tests.py": "31c2f36dedbb8fee16020e582dfc7a769687ab24",
    "causal_cone/control_64.txt": "8ab74498a78e92c9a7102a22dc0a7072a8385e16",
    "causal_cone/results.txt": "52126faa5e14c7be3eb330f59210de23299539e5",
    "engagement_residual/engagement_residual.py": "1c6d574c2eeb7841daead3dc5781397c5f745dd2",
    "engagement_residual/results.txt": "8f8d9a716d937658f3465c2342dec568d35cc222",
    "organized_source/results.txt": "c70fc37c038eb94b32cba4e61cad9297b7bcc4ec",
    "organized_source/source_tests.py": "54a643679e9318a27c064760ded4bc5310a77f39",
    "physical_record/record_source.py": "05708cf506a5c6463d0680def691a8136d1f74b3",
    "physical_record/results.txt": "34649857bad861649642ab367d57586bafa74456",
    "relation_feeding/feed_tests.py": "665f8fb2170a256fb937f7dd8a49b289c5d9eca8",
    "relation_feeding/results.txt": "3a131e273358b729126660680f6ecf4d10570e01",
    "relational_flow/relational_flow.py": "ec672c7402467db678afbe1081fb97cd86dae566",
    "relational_flow/results.txt": "9cc4f4716756cf89975e3d718d00e71fdb9d0120",
    "relational_order/event_order.py": "0436f6637cd4d2a3a9eed7922039decd1e1224dd",
    "relational_order/results.txt": "588132f3f6970e5a21b7b54a27a4a0efc0031865",
}

def git_blob_hash(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def main():
    import numpy
    import scipy

    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    print("Pinned source baseline", BASELINE)
    print("Python", sys.version.split()[0])
    print("NumPy", numpy.__version__, "SciPy", scipy.__version__)
    for path, expected in BLOBS.items():
        actual = git_blob_hash((root / path).read_bytes())
        if actual != expected:
            print(f"Baseline mismatch: {path}; {actual} != {expected}", file=sys.stderr)
            return 1
    print(f"Pinned Git blobs verified: {len(BLOBS)}/{len(BLOBS)}")
    jobs = [(p, "results.txt", {}) for p in sorted(BLOBS) if p.endswith(".py")]
    jobs.append(("causal_cone/causal_tests.py", "control_64.txt", {"CO_CUBE_N": "64"}))
    passed = 0
    for path, output_name, overrides in jobs:
        script = root / path
        env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
                   PYTHONIOENCODING="utf-8", CO_CUBE_N="48")
        env.update(overrides)
        result = subprocess.run([sys.executable, str(script)], cwd=script.parent,
                                env=env, capture_output=True, timeout=300)
        expected = (script.parent / output_name).read_bytes()
        # Normalize OS line endings only; compare complete output, not rounded subsets.
        actual = result.stdout.replace(b"\r\n", b"\n")
        same = actual == expected.replace(b"\r\n", b"\n")
        passed += int(result.returncode == 0 and same)
        digest = hashlib.sha256(actual).hexdigest()
        tail = actual.decode("utf-8", errors="replace").splitlines()
        name = str(Path(path).parent / output_name)
        print(f"{name}: exit={result.returncode}; exact output match={same}; SHA256={digest}; last line={tail[-1] if tail else ''}",
              flush=True)
        if result.stderr:
            print("stderr:", result.stderr.decode("utf-8", errors="replace"), file=sys.stderr)
    print(f"Passed: {passed}/{len(jobs)}")
    return int(passed != len(jobs))

if __name__ == "__main__":
    sys.exit(main())
