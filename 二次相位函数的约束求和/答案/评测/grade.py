"""Run the archived public tests and, where available, the original judge."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

EVAL = Path(__file__).resolve().parent
QUESTION = EVAL.parent.parent / "题目"
ENV = {
    **os.environ,
    "PYTHONUTF8": "1",
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
}


def invoke(args, cwd):
    return subprocess.run([sys.executable, "-B", *args], cwd=cwd, env=ENV, check=False).returncode


def public_tests(config, candidate, workspace):
    print(f"\nPublic suite ({config['public_cases']} tests)", flush=True)
    if config["public_runner"] == "sample":
        return invoke([str(QUESTION / "自测/grade.py"), "--candidate", str(candidate)], QUESTION)
    work = workspace / "public"
    shutil.copytree(QUESTION, work)
    if candidate.is_dir():
        for source in candidate.glob("*.py"):
            if source.is_file():
                shutil.copyfile(source, work / source.name)
    else:
        shutil.copyfile(candidate, work / config["entrypoint"])
    if config["public_runner"] == "pytest":
        args = [
            "-m", "pytest", "public_tests", "-q", "-p", "no:cacheprovider",
            "--basetemp", str(workspace / "pytest"),
        ]
    else:
        args = ["-m", "unittest", "discover", "-s", "public_tests", "-v"]
    return invoke(args, work)


def original_judge(lock, candidate, report_dir):
    print(f"\nOriginal contest suite ({lock['official_cases']} cases)", flush=True)
    for relative, expected in lock["files"].items():
        path = (EVAL / relative).resolve()
        if EVAL not in path.parents or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Original judge file differs from the archived digest: {relative}")
    mode = lock["runner"]
    if mode == "frozen":
        args = ["run_grader.py", "--submission", str(candidate), "--output", str(report_dir)]
    else:
        args = ["judge.py", "--candidate", str(candidate), "--out", str(report_dir)]
    args[0] = str(EVAL / "judge" / args[0])
    code = invoke(args, EVAL)
    report_path = report_dir / "report.json"
    if report_path.is_file():
        count = json.loads(report_path.read_text(encoding="utf-8"))["passed"]
        print(f"Original contest suite: {count}/{lock['official_cases']} passed.", flush=True)
        if count != lock["official_cases"]:
            return 1
    elif not code:
        raise SystemExit("The original judge did not create a report.")
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, default=EVAL.parent / "reference",
                        help="Python file or directory containing the entry point")
    parser.add_argument("--public-only", action="store_true", help="run only the original public suite")
    parser.add_argument("--output", type=Path, help="directory for the original judge report")
    args = parser.parse_args()
    config = json.loads((EVAL / "suite.json").read_text(encoding="utf-8"))
    candidate = args.candidate.resolve()
    entrypoint = candidate / config["entrypoint"] if candidate.is_dir() else candidate
    if not entrypoint.is_file():
        parser.error(f"Cannot find a submission at {entrypoint}")
    lock_path = EVAL / "LOCK.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8")) if lock_path.is_file() else None
    if args.output is not None and (args.public_only or lock is None):
        parser.error("--output requires an original contest judge")
    if lock and not args.public_only and os.name != "nt":
        parser.error("This original judge requires Windows; use --public-only on other systems.")
    if lock and lock["runner"] == "directory" and not candidate.is_dir():
        candidate = candidate.parent
        if not (candidate / config["entrypoint"]).is_file() or entrypoint.name != config["entrypoint"]:
            parser.error(f"Provide a submission directory containing {config['entrypoint']}.")
    output = args.output.resolve() if args.output is not None else None
    if output is not None and output.exists():
        parser.error("Choose a new path for the original judge report.")
    with TemporaryDirectory(prefix="ai-contest-") as temp:
        work = Path(temp)
        public_code = public_tests(config, candidate, work)
        if args.public_only or lock is None:
            if lock is None and not args.public_only:
                print("\nOriginal hidden suite unavailable in the archive.", flush=True)
            return bool(public_code)
        original_candidate = candidate if lock["runner"] == "directory" else entrypoint
        original_code = original_judge(lock, original_candidate, output or work / "report")
        return bool(public_code or original_code)


if __name__ == "__main__":
    sys.exit(main())
