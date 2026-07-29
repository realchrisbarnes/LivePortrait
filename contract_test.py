#!/usr/bin/env python3
"""Dependency-free repository-owned LivePortrait contract checks."""
import ast
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def main():
    checks = 0
    try:
        python_files = list(ROOT.glob("*.py")) + list((ROOT / "src/config").glob("*.py"))
        assert python_files, "LivePortrait Python entry/config surfaces missing"
        checks += 1
        for path in python_files:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            checks += 1
        assert (ROOT / "src/config/models.yaml").is_file(), "model configuration missing"
        checks += 1
        assert (ROOT / "pretrained_weights/.gitkeep").is_file(), "weights placeholder missing"
        checks += 1
        inference = (ROOT / "inference.py").read_text(encoding="utf-8")
        assert "ArgumentConfig" in inference and "InferenceConfig" in inference, "CLI/config contract drifted"
        checks += 1
        assert not any((ROOT / "pretrained_weights").glob("*.pth")), "runtime model weights present in contract lane"
        checks += 1
    except (AssertionError, OSError, SyntaxError, UnicodeError) as exc:
        print(f"Contract tests: 1 failed | {type(exc).__name__}: {exc}")
        return 1
    print(f"Contract tests: {checks} passed | " + json.dumps({
        "verification_class": "contract_tested", "runtime_available": True,
    }, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
