#!/usr/bin/env python3
"""Verify Hermes image workflow without making an image request."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sqlite3
import subprocess
from pathlib import Path
from typing import Any, Iterator

import yaml

SKILLS = {"image-generation-director", "recurring-character-director"}


def topic_rows(extra: dict[str, Any]) -> Iterator[tuple[str, dict[str, Any]]]:
    for section in ("dm_topics", "group_topics"):
        raw = extra.get(section)
        if isinstance(raw, dict):
            entries = ({"topics": topics} for topics in raw.values())
        elif isinstance(raw, list):
            entries = iter(raw)
        else:
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            for topic in entry.get("topics", []) if isinstance(entry.get("topics", []), list) else []:
                if isinstance(topic, dict):
                    yield str(topic.get("thread_id", "")), topic


def find_hermes(value: str | None) -> str | None:
    if value:
        return str(Path(value).expanduser())
    return shutil.which("hermes") or ("/opt/hermes/current/hermes-agent/venv/bin/hermes" if Path("/opt/hermes/current/hermes-agent/venv/bin/hermes").is_file() else None)


def stale_sessions(home: Path, thread_ids: set[str]) -> list[dict[str, str]]:
    database = home / "state.db"
    if not database.is_file() or not thread_ids:
        return []
    connection = sqlite3.connect(f"file:{database}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    stale: list[dict[str, str]] = []
    for thread_id in sorted(thread_ids):
        row = connection.execute(
            "select id, model_config from sessions where source='telegram' and cast(thread_id as text)=? and ended_at is null order by started_at desc limit 1",
            (thread_id,),
        ).fetchone()
        if not row:
            continue
        try:
            model_config = json.loads(row["model_config"] or "{}") if isinstance(row["model_config"], str) else (row["model_config"] or {})
        except (TypeError, ValueError):
            model_config = {}
        snapshot = model_config.get("telegram_topic_policy_v1") or {}
        if "image_gen" not in (snapshot.get("enabled_toolsets") or []):
            stale.append({"thread_id": thread_id, "session_id": row["id"]})
    connection.close()
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hermes-home", default=os.environ.get("HERMES_HOME", "~/.hermes"))
    parser.add_argument("--chat-id")
    parser.add_argument("--hermes-bin")
    args = parser.parse_args()

    home = Path(args.hermes_home).expanduser().resolve()
    config_path = home / "config.yaml"
    errors: list[str] = []
    if not config_path.is_file():
        errors.append(f"config missing: {config_path}")
        config: dict[str, Any] = {}
    else:
        config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}

    image = config.get("image_gen") if isinstance(config.get("image_gen"), dict) else {}
    if image.get("provider") != "openai-codex":
        errors.append("image_gen.provider is not openai-codex")
    if image.get("model") != "gpt-image-2-high":
        errors.append("image_gen.model is not gpt-image-2-high")

    extra = (((config.get("platforms") or {}).get("telegram") or {}).get("extra") or {}) if isinstance(config, dict) else {}
    topic_count = 0
    thread_ids: set[str] = set()
    for thread_id, topic in topic_rows(extra if isinstance(extra, dict) else {}):
        topic_count += 1
        thread_ids.add(thread_id)
        policy = topic.get("policy") if isinstance(topic.get("policy"), dict) else {}
        if "image_gen" not in (policy.get("toolsets") or []):
            errors.append(f"topic {thread_id} misses image_gen")
        if not SKILLS <= set(policy.get("skills") or []):
            errors.append(f"topic {thread_id} misses image skills")

    default = extra.get("topic_policy_default") if isinstance(extra, dict) else None
    if args.chat_id:
        if not isinstance(default, dict):
            errors.append("topic_policy_default missing")
        else:
            chat_ids = default.get("chat_ids") or []
            policy = default.get("policy") if isinstance(default.get("policy"), dict) else {}
            if str(args.chat_id) not in chat_ids:
                errors.append("requested chat ID missing from topic_policy_default")
            if any(value == "all" or "*" in value for value in chat_ids):
                errors.append("wildcard found in topic_policy_default")
            if "image_gen" not in (policy.get("toolsets") or []):
                errors.append("default policy misses image_gen")
            if not SKILLS <= set(policy.get("skills") or []):
                errors.append("default policy misses image skills")

    skill_status: dict[str, bool] = {}
    lossless_delivery_contract = False
    for name in sorted(SKILLS):
        skill_path = home / "skills" / "creative" / name / "SKILL.md"
        exists = skill_path.is_file()
        skill_status[name] = exists
        if not exists:
            errors.append(f"active skill missing: {name}")
            continue
        if name == "image-generation-director":
            skill_text = skill_path.read_text(encoding="utf-8")
            lossless_delivery_contract = (
                "[[as_document]]" in skill_text
                and "sendDocument" in skill_text
                and "original local output path" in skill_text
            )
            if not lossless_delivery_contract:
                errors.append("image-generation-director misses lossless Telegram delivery contract")

    hermes_bin = find_hermes(args.hermes_bin)
    config_check = "SKIPPED"
    if hermes_bin:
        env = {**os.environ, "HERMES_HOME": str(home), "HOME": str(home.parent)}
        result = subprocess.run([hermes_bin, "config", "check"], env=env, capture_output=True, text=True)
        config_check = "PASS" if result.returncode == 0 else "FAIL"
        if result.returncode:
            errors.append("hermes config check failed")

    stale = stale_sessions(home, thread_ids)
    report = {
        "status": "PASS" if not errors else "FAIL",
        "provider": image.get("provider"),
        "model": image.get("model"),
        "declared_topics_checked": topic_count,
        "default_policy_checked": bool(args.chat_id),
        "skills": skill_status,
        "lossless_delivery_contract": lossless_delivery_contract,
        "config_check": config_check,
        "stale_sessions_requiring_new": stale,
        "paid_generation": False,
        "errors": errors,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
