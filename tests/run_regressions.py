"""Run each offline regression script in its own process."""

from pathlib import Path
import subprocess
import sys


def main():
    scripts = sorted(Path(__file__).parent.glob("test_*.py"))
    if not scripts:
        print("No regression scripts found", file=sys.stderr)
        return 1

    failed = []
    for script in scripts:
        print(f"\nRunning {script.name}", flush=True)
        try:
            result = subprocess.run([sys.executable, str(script)], timeout=120)
        except subprocess.TimeoutExpired:
            print(f"{script.name} timed out", file=sys.stderr, flush=True)
            failed.append(script.name)
        else:
            if result.returncode:
                failed.append(script.name)

    if failed:
        print("Failed regression files: " + ", ".join(failed), file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
