#!/usr/bin/env python3
"""Install the proven Hermes image workflow with backup and rollback."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any, Iterator

import yaml

SKILL_NAMES = ("image-generation-director", "recurring-character-director")
DEFAULT_TOOLSETS = (
    "file",
    "vision",
    "image_gen",
    "skills",
    "todo",
    "memory",
    "session_search",
    "clarify",
)
DEFAULT_SKILLS = (*SKILL_NAMES, "verification-before-completion")


def _append_unique(values: list[str], value: str) -> bool:
    if value in values:
        return False
    values.append(value)
    return True


def _topic_policies(extra: dict[str, Any]) -> Iterator[dict[str, Any]]:
    for section_name in ("dm_topics", "group_topics"):
        raw = extra.get(section_name)
        if isinstance(raw, dict):
            entries = ({"chat_id": chat_id, "topics": topics} for chat_id, topics in raw.items())
        elif isinstance(raw, list):
            entries = iter(raw)
        elif raw is None:
            continue
        else:
            raise ValueError(f"{section_name} must be a list or mapping")
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError(f"{section_name} entry must be a mapping")
            topics = entry.get("topics", [])
            if not isinstance(topics, list):
                raise ValueError(f"{section_name}.topics must be a list")
            for topic in topics:
                if not isinstance(topic, dict):
                    raise ValueError("topic entry must be a mapping")
                policy = topic.get("policy")
                if not isinstance(policy, dict):
                    raise ValueError(f"topic {topic.get('thread_id')} has no valid policy")
                yield policy


def patch_config(config: dict[str, Any], chat_id: str | None) -> tuple[dict[str, Any], dict[str, int]]:
    """Return a semantic copy with only the portable image settings added."""
    result = copy.deepcopy(config)
    image = result.setdefault("image_gen", {})
    if not isinstance(image, dict):
        raise ValueError("image_gen must be a mapping")
    image["provider"] = "openai-codex"
    image["model"] = "gpt-image-2-high"

    extra = result.setdefault("platforms", {}).setdefault("telegram", {}).setdefault("extra", {})
    if not isinstance(extra, dict):
        raise ValueError("platforms.telegram.extra must be a mapping")

    summary = {"topics": 0, "toolsets_added": 0, "skill_bindings_added": 0, "default_created": 0}
    for policy in _topic_policies(extra):
        summary["topics"] += 1
        if policy.get("version") != 1:
            raise ValueError("only topic policy version 1 is supported")
        toolsets = policy.setdefault("toolsets", [])
        skills = policy.setdefault("skills", [])
        if not isinstance(toolsets, list) or not all(isinstance(x, str) for x in toolsets):
            raise ValueError("policy.toolsets must be a string list")
        if not isinstance(skills, list) or not all(isinstance(x, str) for x in skills):
            raise ValueError("policy.skills must be a string list")
        if _append_unique(toolsets, "image_gen"):
            summary["toolsets_added"] += 1
        for skill in SKILL_NAMES:
            if _append_unique(skills, skill):
                summary["skill_bindings_added"] += 1

    if chat_id:
        default = extra.get("topic_policy_default")
        if default is None:
            default = {
                "chat_ids": [str(chat_id)],
                "name": "Default Telegram topic",
                "policy": {
                    "version": 1,
                    "toolsets": list(DEFAULT_TOOLSETS),
                    "skills": list(DEFAULT_SKILLS),
                    "memory": True,
                },
            }
            extra["topic_policy_default"] = default
            summary["default_created"] = 1
        elif not isinstance(default, dict):
            raise ValueError("topic_policy_default must be a mapping")
        else:
            chat_ids = default.setdefault("chat_ids", [])
            policy = default.setdefault("policy", {})
            if not isinstance(chat_ids, list) or not all(isinstance(x, str) for x in chat_ids):
                raise ValueError("topic_policy_default.chat_ids must be a string list")
            if any(value == "all" or "*" in value for value in chat_ids):
                raise ValueError("wildcards are forbidden in topic_policy_default.chat_ids")
            if not isinstance(policy, dict):
                raise ValueError("topic_policy_default.policy must be a mapping")
            if policy.get("version", 1) != 1:
                raise ValueError("only topic policy version 1 is supported")
            policy["version"] = 1
            _append_unique(chat_ids, str(chat_id))
            toolsets = policy.setdefault("toolsets", [])
            skills = policy.setdefault("skills", [])
            if not isinstance(toolsets, list) or not isinstance(skills, list):
                raise ValueError("default policy toolsets and skills must be lists")
            for toolset in DEFAULT_TOOLSETS:
                _append_unique(toolsets, toolset)
            for skill in DEFAULT_SKILLS:
                _append_unique(skills, skill)
            if "memory" not in policy:
                policy["memory"] = True
            if not isinstance(policy.get("memory"), bool):
                raise ValueError("default policy memory must be boolean")
    return result, summary


def tree_hash(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(item for item in path.rglob("*") if item.is_file()):
        digest.update(file.relative_to(path).as_posix().encode())
        digest.update(b"\0")
        digest.update(file.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def atomic_yaml_write(path: Path, value: dict[str, Any]) -> None:
    if path.is_symlink():
        raise RuntimeError(f"refusing to replace symlink: {path}")
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o600
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            yaml.safe_dump(value, handle, allow_unicode=True, sort_keys=False)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temp_name, mode)
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def resolve_hermes_bin(value: str | None) -> str:
    if value:
        path = Path(value).expanduser()
        if path.is_file():
            return str(path)
        raise RuntimeError(f"Hermes binary not found: {path}")
    found = shutil.which("hermes")
    if found:
        return found
    live = Path("/opt/hermes/current/hermes-agent/venv/bin/hermes")
    if live.is_file():
        return str(live)
    raise RuntimeError("Hermes CLI not found; pass --hermes-bin")


def run_hermes(hermes_bin: str, home: Path, *args: str) -> None:
    env = {**os.environ, "HERMES_HOME": str(home), "HOME": str(home.parent)}
    result = subprocess.run([hermes_bin, *args], env=env, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout).strip())


def restore_backup(home: Path, backup: Path, hermes_bin: str | None = None) -> None:
    manifest_path = backup / "manifest.json"
    config_backup = backup / "config.yaml"
    if not manifest_path.is_file() or not config_backup.is_file():
        raise RuntimeError("backup is missing manifest.json or config.yaml")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    shutil.copy2(config_backup, home / "config.yaml")
    skill_root = home / "skills" / "creative"
    for name in manifest.get("new_skills", []):
        shutil.rmtree(skill_root / name, ignore_errors=True)
    for name in manifest.get("replaced_skills", []):
        destination = skill_root / name
        shutil.rmtree(destination, ignore_errors=True)
        shutil.copytree(backup / "skills" / name, destination)
    if hermes_bin:
        run_hermes(hermes_bin, home, "config", "check")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hermes-home", default=os.environ.get("HERMES_HOME", "~/.hermes"))
    parser.add_argument("--chat-id", help="Exact Telegram chat ID for new-topic default policy")
    parser.add_argument("--hermes-bin")
    parser.add_argument("--apply", action="store_true", help="Apply after showing the plan")
    parser.add_argument("--replace-skills", action="store_true")
    parser.add_argument("--restore", type=Path, help="Restore a backup directory created by this script")
    args = parser.parse_args()

    home = Path(args.hermes_home).expanduser().resolve()
    config_path = home / "config.yaml"
    hermes_bin = resolve_hermes_bin(args.hermes_bin)
    if args.restore:
        restore_backup(home, args.restore.expanduser().resolve(), hermes_bin)
        print(json.dumps({"status": "RESTORED", "backup": str(args.restore)}, ensure_ascii=False))
        return 0
    if not config_path.is_file():
        raise RuntimeError(f"config not found: {config_path}")

    original = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    planned, summary = patch_config(original, args.chat_id)
    project_root = Path(__file__).resolve().parents[1]
    source_skill_root = project_root / "skills"
    destination_skill_root = home / "skills" / "creative"
    skill_plan: dict[str, str] = {}
    for name in SKILL_NAMES:
        source = source_skill_root / name
        destination = destination_skill_root / name
        if not source.is_dir():
            raise RuntimeError(f"project skill missing: {source}")
        if not destination.exists():
            skill_plan[name] = "create"
        elif tree_hash(source) == tree_hash(destination):
            skill_plan[name] = "unchanged"
        elif args.replace_skills:
            skill_plan[name] = "replace"
        else:
            skill_plan[name] = "blocked-different-use---replace-skills"

    plan = {
        "status": "DRY_RUN" if not args.apply else "APPLYING",
        "config_changed": planned != original,
        "summary": summary,
        "skills": skill_plan,
        "paid_generation": False,
        "gateway_restart": False,
    }
    print(json.dumps(plan, ensure_ascii=False, indent=2, sort_keys=True))
    if not args.apply:
        return 0
    blocked = [name for name, state in skill_plan.items() if state.startswith("blocked")]
    if blocked:
        raise RuntimeError("different skills already exist: " + ", ".join(blocked))

    stamp = time.strftime("%Y%m%d-%H%M%S")
    backup = home / "backups" / f"hermes-image-workflow-{stamp}"
    backup.mkdir(parents=True, mode=0o700)
    shutil.copy2(config_path, backup / "config.yaml")
    manifest = {
        "created_at": stamp,
        "new_skills": [name for name, state in skill_plan.items() if state == "create"],
        "replaced_skills": [name for name, state in skill_plan.items() if state == "replace"],
    }
    for name in manifest["replaced_skills"]:
        destination = destination_skill_root / name
        target = backup / "skills" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(destination, target)
    (backup / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    try:
        current_image = original.get("image_gen") if isinstance(original.get("image_gen"), dict) else {}
        if current_image.get("provider") != "openai-codex":
            run_hermes(hermes_bin, home, "config", "set", "image_gen.provider", "openai-codex")
        if current_image.get("model") != "gpt-image-2-high":
            run_hermes(hermes_bin, home, "config", "set", "image_gen.model", "gpt-image-2-high")
        current = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
        updated, _ = patch_config(current, args.chat_id)
        atomic_yaml_write(config_path, updated)

        destination_skill_root.mkdir(parents=True, exist_ok=True)
        for name, state in skill_plan.items():
            if state == "unchanged":
                continue
            destination = destination_skill_root / name
            shutil.rmtree(destination, ignore_errors=True)
            shutil.copytree(source_skill_root / name, destination)
        run_hermes(hermes_bin, home, "config", "check")
    except Exception:
        restore_backup(home, backup, None)
        raise

    print(json.dumps({"status": "PASS", "backup": str(backup), "new_session_may_be_required": True}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
