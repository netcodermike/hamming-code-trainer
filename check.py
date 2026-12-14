from pathlib import Path
import json
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"

with TemporaryDirectory() as directory:
    path = Path(directory) / "pattern.json"

    def case(data, exit_code=0):
        path.write_text(json.dumps(data), encoding="utf-8")
        run = subprocess.run([*command, str(path)], cwd=root, capture_output=True, text=True)
        assert run.returncode == exit_code, run.stderr
        return json.loads(run.stdout) if exit_code == 0 else run.stderr

    case({"dataBits": "1011\n"}, 2)
    case({"received": "0000000\n"}, 2)
    case({"extended": "true", "dataBits": "1011"}, 2)
    original = case({"extended": True, "dataBits": "1011"})
    assert original["outcome"] == "no_error" and original["overallParity"] == "even"
    for position in range(1, 9):
        corrected = case({"extended": True, "dataBits": "1011", "flip": position})
        assert corrected["corrected"] == original["codeword"] and corrected["decoded"] == "1011"
        assert corrected["outcome"] == "corrected" and corrected["overallParity"] == "odd"
    for positions in ((0, 5), (0, 7)):
        bits = list(original["codeword"])
        for position in positions:
            bits[position] = "1" if bits[position] == "0" else "0"
        detected = case({"extended": True, "received": "".join(bits)})
        assert detected["outcome"] == "double_error" and detected["overallParity"] == "even"
        assert detected["corrected"] is detected["decoded"] is None

print("Sample, exact length, single-error correction and double-error detection checks passed.")
