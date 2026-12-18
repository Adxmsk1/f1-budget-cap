
import subprocess
import sys

STEPS = ["build_db", "check_data", "export_processed"]


def main():
    steps = (["ingest"] if "--ingest" in sys.argv else []) + STEPS
    for step in steps:
        print(f"\n--- {step} ---", flush=True)
        result = subprocess.run([sys.executable, f"scripts/{step}.py"])
        if result.returncode != 0:
            print(f"\nstopped at {step}")
            sys.exit(result.returncode)
    print("\ndone - data/processed is up to date")


if __name__ == "__main__":
    main()
