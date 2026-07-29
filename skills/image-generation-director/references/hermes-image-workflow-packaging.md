# Hermes image workflow packaging

Use this reference when the request is to configure image generation well in the current Hermes profile and preserve the working setup for later transfer.

## Scope contract

The deliverable is a proven Hermes image workflow plus a portable record of what actually works. It is not a request to invent a universal image platform, generic CLI, MCP server, ComfyUI stack or extra providers unless the user explicitly asks for those components.

If the immediate request is only to switch, enable or verify an image tier, perform that control action and stop. Do not start image generation, reference analysis or the next steps from a pasted handoff without a separate generation request.

## Live-first sequence

1. Confirm the active profile, `HERMES_HOME`, provider, model and effective `image_generate` schema.
2. Use the official Hermes CLI for scalar provider/model changes, then run config validation and exact readback.
3. Prove the tier from a real image response only when generation itself is authorized. A config-only request does not authorize a paid or quota-consuming smoke.
4. Audit existing Telegram topic policies and the exact-chat default for new topics. Add only the image toolset and image skills needed by the request; preserve domain-specific tools, prompts and memory settings.
5. Check persisted topic session snapshots. When old snapshots retain the previous toolset, report the exact topics that require one `/new`; do not mutate session rows or restart the gateway as a substitute.
6. Inspect actual output pixels and file dimensions. Provider metadata may describe requested dimensions rather than the saved artifact.

## Structured config changes

Re-check the current CLI before every rollout. Use it whenever it can express the required mutation. If the current CLI cannot safely express a structured list addition, use one bounded equivalent only after authorization:

- create a mode-preserving backup;
- construct the complete expected semantic tree in memory;
- write atomically with the Hermes config writer;
- compare fresh readback to the expected tree exactly;
- run `hermes config check`;
- exercise the topic-policy resolver for every declared topic and one synthetic new topic;
- restore the backup automatically on any failure.

Do not generalize a transient CLI error into a permanent claim that the CLI is broken.

## Portable project contents

Package only verified material:

```text
README.md
SETTINGS.md
config.example.yaml
docs/CAPABILITIES.md
skills/<active-image-skills>/
scripts/install.py
scripts/verify.py
tests/
results/<sanitized-evidence-manifests>/
CHANGELOG.md
```

The installer should default to dry-run, require an exact Telegram chat ID for a new-topic policy, back up before apply, avoid paid generation and support restore. Test idempotency, wildcard rejection, isolated apply/verify/restore and live readback.

Keep private source images, complete user config, credentials, OAuth state, Telegram IDs and personal absolute paths out of a repository intended for later publication. Record private live rollback paths outside public examples or with environment-variable placeholders.

## Acceptance

A scoped completion claim requires:

- provider/model readback matches the requested route;
- declared and synthetic-new topic resolver checks pass;
- active skills match the packaged copies;
- project tests and config parses pass;
- isolated install and restore pass;
- Git working tree is clean at a recorded full commit ID;
- stale topic sessions are named as requiring `/new`;
- unrelated workspace drift is reported separately and not silently cleaned up.
