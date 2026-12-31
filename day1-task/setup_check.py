import sys
from importlib.metadata import version

ok = sys.version_info >= (3, 10)
print("Python:", sys.version.split()[0], "OK" if ok else "TOO OLD")
print("Virtual environment:", "OK" if sys.prefix != sys.base_prefix else "NOT ACTIVE")

for name in ["pandas", "pytest"]:
    try:
        print(f"{name}: {version(name)} OK")
    except Exception:
        print(f"{name}: MISSING")