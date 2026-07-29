from __future__ import annotations

import copy
import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "install.py"
SPEC = importlib.util.spec_from_file_location("image_workflow_install", MODULE_PATH)
install = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(install)


class PatchConfigTests(unittest.TestCase):
    def sample(self):
        return {
            "unrelated": {"preserve": [1, 2, 3]},
            "image_gen": {"provider": "openai-codex", "model": "gpt-image-2-medium"},
            "platforms": {
                "telegram": {
                    "extra": {
                        "dm_topics": [
                            {
                                "chat_id": 123,
                                "topics": [
                                    {
                                        "thread_id": 10,
                                        "policy": {
                                            "version": 1,
                                            "toolsets": ["file", "vision"],
                                            "skills": ["existing-skill"],
                                            "memory": True,
                                        },
                                    }
                                ],
                            }
                        ]
                    }
                }
            },
        }

    def test_adds_only_image_route_topic_controls_and_default(self):
        original = self.sample()
        result, summary = install.patch_config(original, "123")
        self.assertEqual(original["image_gen"]["model"], "gpt-image-2-medium")
        self.assertEqual(result["image_gen"], {"provider": "openai-codex", "model": "gpt-image-2-high"})
        self.assertEqual(result["unrelated"], original["unrelated"])
        policy = result["platforms"]["telegram"]["extra"]["dm_topics"][0]["topics"][0]["policy"]
        self.assertIn("image_gen", policy["toolsets"])
        self.assertTrue(set(install.SKILL_NAMES) <= set(policy["skills"]))
        default = result["platforms"]["telegram"]["extra"]["topic_policy_default"]
        self.assertEqual(default["chat_ids"], ["123"])
        self.assertIn("image_gen", default["policy"]["toolsets"])
        self.assertEqual(summary["topics"], 1)
        self.assertEqual(summary["toolsets_added"], 1)
        self.assertEqual(summary["skill_bindings_added"], 2)

    def test_patch_is_idempotent(self):
        once, _ = install.patch_config(self.sample(), "123")
        twice, summary = install.patch_config(once, "123")
        self.assertEqual(once, twice)
        self.assertEqual(summary["toolsets_added"], 0)
        self.assertEqual(summary["skill_bindings_added"], 0)
        self.assertEqual(summary["default_created"], 0)

    def test_rejects_wildcard_default(self):
        config = self.sample()
        config["platforms"]["telegram"]["extra"]["topic_policy_default"] = {
            "chat_ids": ["*"],
            "policy": {"version": 1, "toolsets": [], "skills": [], "memory": True},
        }
        with self.assertRaisesRegex(ValueError, "wildcards"):
            install.patch_config(config, "123")

    def test_does_not_create_default_without_chat_id(self):
        result, _ = install.patch_config(self.sample(), None)
        self.assertNotIn("topic_policy_default", result["platforms"]["telegram"]["extra"])


class DeliveryContractTests(unittest.TestCase):
    def test_packaged_skill_requires_uncompressed_telegram_document(self):
        skill_path = (
            Path(__file__).resolve().parents[1]
            / "skills"
            / "image-generation-director"
            / "SKILL.md"
        )
        text = skill_path.read_text(encoding="utf-8")
        self.assertIn("version: 1.3.1", text)
        self.assertIn("license: MIT", text)
        self.assertIn("[[as_document]]", text)
        self.assertIn("sendDocument", text)
        self.assertIn("original local output path", text)
        self.assertIn("Never download the Telegram preview/photo", text)


if __name__ == "__main__":
    unittest.main()
