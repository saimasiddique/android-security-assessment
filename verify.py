"""Run the local examples without sending any data to a service."""
from pathlib import Path
import subprocess
import sys
import shutil

root = Path(__file__).resolve().parent
if __name__ == "__main__":
    subprocess.run([sys.executable, "test_controls.py"], cwd=root, check=True)
    for name in ["java", "node"]:
        if not shutil.which(name):
            sys.exit(f"Missing {name}. Install JDK 17+ and Node.js 18+ to complete the checks.")
    events = subprocess.run(["java", "SafeDiagnostics.java"], cwd=root, check=True,
                            stdout=subprocess.PIPE).stdout
    subprocess.run(["node", "audit-events.js", "--test"], cwd=root, check=True)
    subprocess.run(["node", "audit-events.js"], cwd=root, input=events, check=True)
    print("PASS: storage, lookup and diagnostic examples")
