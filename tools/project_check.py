#!/usr/bin/env python3
"""Read-only scaffold, local-path, and runtime presence checks; Python 3.10+."""

import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TEXT_FIELDS = (
    "game_version", "game_branch", "mod_version_dir", "tools_name",
    "tools_version", "tools_source_url", "tiles_bundle", "export_profile",
)
INT_FIELDS = (
    "source_cell_size", "runtime_cell_size", "chunk_size",
    "origin_cell_x", "origin_cell_y",
)
LOCAL_FIELDS = (
    "game_dir", "zomboid_user_dir", "worlded_path", "tilezed_path",
    "buildinged_path", "tiles_dir",
)


def read_json(path, errors):
    try:
        result = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(result, dict):
            raise ValueError("top level must be an object")
        return result
    except (OSError, UnicodeError, ValueError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: {exc}")
        return {}


def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())


def safe_relative(value):
    if not nonempty_string(value) or "\\" in value or ":" in value:
        return False
    if any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in value):
        return False
    if any(part in ("", ".", "..") for part in value.split("/")):
        return False
    return not PurePosixPath(value).is_absolute()


def scaffold(errors):
    for name in ("README.md", "AGENTS.md", "state/STATUS.md"):
        if not (ROOT / name).is_file():
            errors.append(f"Missing required source document: {name}")
    project = read_json(ROOT / "config/project.json", errors)
    compat = read_json(ROOT / "state/compatibility.json", errors)
    example = read_json(ROOT / "config/local.example.json", errors)
    for name, data in (("project", project), ("compatibility", compat)):
        if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
            errors.append(f"{name}.schema_version must be integer 1")
    for key in ("mod_id", "map_id"):
        value = project.get(key)
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", value):
            errors.append(f"project.{key} must be a simple ASCII identifier")
    if type(project.get("target_build_family")) is not int or project["target_build_family"] != 42:
        errors.append("project.target_build_family must be integer 42")
    if not nonempty_string(compat.get("status")):
        errors.append("compatibility.status must be a nonempty string")
    for key in TEXT_FIELDS:
        if key not in compat or (compat[key] is not None and not nonempty_string(compat[key])):
            errors.append(f"compatibility.{key} must be null or a nonempty string")
    game_version = compat.get("game_version")
    if game_version is not None and (not isinstance(game_version, str) or
                                     not re.fullmatch(r"42\.[0-9]+(?:\.[0-9]+)?", game_version)):
        errors.append("game_version must be numeric 42.<minor>[.<patch>]; record the branch separately")
    for key in INT_FIELDS:
        if key not in compat or (compat[key] is not None and type(compat[key]) is not int):
            errors.append(f"compatibility.{key} must be null or an integer")
        elif key.endswith("size") and compat[key] is not None and compat[key] <= 0:
            errors.append(f"compatibility.{key} must be positive when set")
    version_dir = compat.get("mod_version_dir")
    if version_dir is not None and (not isinstance(version_dir, str) or
                                   not re.fullmatch(r"42(?:\.[0-9]+)?", version_dir)):
        errors.append("mod_version_dir must be a single version folder: 42 or 42.<minor>")
    declared = compat.get("required_runtime_files")
    if not isinstance(declared, list):
        errors.append("required_runtime_files must be a list")
    else:
        for item in declared:
            if not safe_relative(item):
                errors.append(f"Unsafe runtime-relative POSIX path: {item!r}")
        if all(isinstance(item, str) for item in declared) and len(set(declared)) != len(declared):
            errors.append("required_runtime_files contains duplicate paths")
    smoke = compat.get("smoke_test")
    if not isinstance(smoke, dict):
        errors.append("smoke_test must be an object")
    elif not nonempty_string(smoke.get("status")) or not isinstance(smoke.get("evidence"), list):
        errors.append("smoke_test requires a string status and an evidence list")
    else:
        if smoke["status"] not in ("not_run", "passed", "failed", "blocked"):
            errors.append("smoke_test.status must be not_run, passed, failed or blocked")
        if not all(nonempty_string(item) for item in smoke["evidence"]):
            errors.append("smoke_test.evidence entries must be nonempty strings")
        if smoke["status"] == "passed" and not smoke["evidence"]:
            errors.append("A recorded passed smoke test needs evidence references")
    for key in LOCAL_FIELDS:
        if key not in example or (example[key] is not None and not nonempty_string(example[key])):
            errors.append(f"local.example.{key} must be null or a nonempty path string")
    return project, compat


def check_runtime(project, compat, errors):
    missing = [key for key in TEXT_FIELDS + INT_FIELDS if compat.get(key) is None]
    if missing:
        errors.append("Record the observed compatibility baseline first: " + ", ".join(missing))
    declared = compat.get("required_runtime_files", [])
    if not declared:
        errors.append("required_runtime_files is empty; record a real editor export first")
    if missing or not declared:
        return
    runtime = ROOT / "runtime" / project["mod_id"]
    if (ROOT / "runtime").is_symlink() or runtime.is_symlink() or not runtime.is_dir():
        errors.append(f"Runtime root must be a real directory: {runtime.relative_to(ROOT)}")
        return
    for base, dirs, files in os.walk(runtime, followlinks=False):
        for name in dirs + files:
            path = Path(base) / name
            if path.is_symlink():
                errors.append(f"Runtime symlink is not allowed: {path.relative_to(runtime)}")
                continue
            if path.is_file() and path.suffix.lower() == ".in":
                errors.append(f"Unrendered template in runtime: {path.relative_to(runtime)}")
    version = compat["mod_version_dir"]
    required = set(declared) | {
        f"{version}/mod.info",
        f"{version}/media/maps/{project['map_id']}/map.info",
    }
    for name in sorted(required):
        path = runtime / name
        parts = PurePosixPath(name).parts
        if any(runtime.joinpath(*parts[:i]).is_symlink() for i in range(1, len(parts) + 1)):
            errors.append(f"Declared runtime path crosses a symlink: {name}")
            continue
        if not path.resolve().is_relative_to(runtime.resolve()):
            errors.append(f"Declared runtime path escapes runtime root: {name}")
            continue
        try:
            if not path.is_file() or path.stat().st_size == 0:
                errors.append(f"Missing or empty runtime file: {name}")
                continue
            if path.stat().st_size <= 1024 * 1024:
                try:
                    contents = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue  # No attempt to interpret binary map exports.
                if "{{" in contents or "__PLACEHOLDER__" in contents:
                    errors.append(f"Unresolved placeholder in runtime text: {name}")
        except OSError as exc:
            errors.append(f"Cannot inspect runtime file {name}: {exc}")


def doctor(errors):
    path = ROOT / "config/local.json"
    if not path.is_file():
        errors.append("Create ignored config/local.json from config/local.example.json and fill local paths")
        return
    local = read_json(path, errors)
    for key in LOCAL_FIELDS:
        value = local.get(key)
        if not nonempty_string(value):
            errors.append(f"local.{key} is not configured")
            continue
        candidate = Path(value).expanduser()
        if not candidate.is_absolute():
            candidate = ROOT / candidate
        expected = candidate.is_file() if key.endswith("_path") else candidate.is_dir()
        if not expected:
            errors.append(f"local.{key}: configured {'file' if key.endswith('_path') else 'directory'} not found")
        else:
            print(f"LOCAL PATH: {key} exists (version and suitability not checked)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", action="store_true", help="also check recorded runtime file presence")
    parser.add_argument("--doctor", action="store_true", help="also check explicitly configured local paths")
    args = parser.parse_args()
    errors = []
    project, compat = scaffold(errors)
    print("SCAFFOLD: " + ("BLOCKED" if errors else "PASS"))
    scaffold_ok = not errors
    if args.runtime:
        previous = len(errors)
        if scaffold_ok:
            check_runtime(project, compat, errors)
        else:
            errors.append("Runtime preflight skipped until scaffold errors are resolved")
        print("RUNTIME STATIC PREFLIGHT: " + ("PASS" if len(errors) == previous else "BLOCKED"))
    if args.doctor:
        previous = len(errors)
        doctor(errors)
        print("LOCAL PATH CHECK: " + ("PASS" if len(errors) == previous else "BLOCKED"))
    smoke = compat.get("smoke_test", {})
    status = smoke.get("status", "unknown") if isinstance(smoke, dict) else "unknown"
    print(f"RECORDED IN-GAME STATUS: {str(status).upper()} (not executed or verified by this utility)")
    print("Static checks do not establish that the map loads or is playable in Project Zomboid.")
    for message in errors:
        print("ERROR: " + message, file=sys.stderr)
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
