#!/usr/bin/env python3
"""Run local Eshkol exercise files with eshkol-run or print browser workbench links."""
import argparse, glob, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def list_exercises():
    return sorted(glob.glob(os.path.join(ROOT, "exercises", "*", "*.esk")))

def ex_id_from_path(path):
    base = os.path.splitext(os.path.basename(path))[0]
    if base.startswith("ex"):
        return base[2:].replace("_", ".")
    return base.replace("_", ".")

def main():
    ap = argparse.ArgumentParser(description="Run SICP in Eshkol starter exercises locally.")
    ap.add_argument("target", nargs="?", help="Path to a .esk file (or omit with --list / --all)")
    ap.add_argument("--list", action="store_true", help="List available starter exercises")
    ap.add_argument("--all", action="store_true", help="Run all starter exercises")
    args = ap.parse_args()

    files = list_exercises()
    if args.list or (not args.target and not args.all):
        print(f"SICP in Eshkol Starter ({len(files)} exercises):")
        for f in files:
            rel = os.path.relpath(f, ROOT)
            eid = ex_id_from_path(f)
            print(f"  {rel:28s}  https://sicp.eshkol.ai/run.html?{eid}")
        return

    runner = shutil.which("eshkol-run")
    targets = files if args.all else [args.target]
    if not runner:
        print("eshkol-run not found on PATH.")
        print("Install native Eshkol:  brew install tsotchke/eshkol/eshkol")
        for t in targets:
            print(f"Or run in your browser: https://sicp.eshkol.ai/run.html?{ex_id_from_path(t)}")
        sys.exit(0)

    failed = 0
    for t in targets:
        print(f"==> Running {t}")
        r = subprocess.run([runner, t], text=True)
        if r.returncode != 0:
            failed += 1
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
