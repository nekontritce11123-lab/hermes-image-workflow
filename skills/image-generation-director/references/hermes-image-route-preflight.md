# Hermes image-route preflight

Use this reference when an image request also requires changing or proving the active Hermes image provider/model tier.

## Order of operations

1. Resolve and verify the image route before paid generation. If the user explicitly says to switch tiers first, do this before deep production work.
2. Inspect the live `image_generate` tool description and the active profile's `image_gen.provider` and `image_gen.model` values.
3. Obtain explicit authorization when the requested change affects provider, model tier, cost or latency.
4. Use the official Hermes CLI for the mutation. For GPT Image 2 High through the configured provider:

```text
hermes config set image_gen.model gpt-image-2-high
```

5. Read back the exact `image_gen.provider` and `image_gen.model` values.
6. Inspect the live provider implementation or current Hermes documentation before deciding whether a gateway restart is needed. The OpenAI Codex image plugin may resolve config on each `generate()` call, but this is an implementation fact to verify, not a permanent assumption.
7. Treat the first successful `image_generate` response's reported `model` as final runtime proof. A config file saying High is not enough if the tool response still reports Medium.

## Safety and blocker behavior

Do not bypass protected Hermes config by manually overwriting the file, using browser-process execution, or inventing a provider override inside the prompt. If the official CLI cannot be invoked from the current tool surface, mark the tier switch `BLOCKED` and do not spend calls on a lower tier when the user required High.

Local reference inspection and canon drafting may continue only when useful, but clearly separate that preparatory work from the blocked paid generation. Preserve the user's attached image paths and physical/source-role analysis so the task can resume without repeating intake.

## Verification contract

A route switch is complete only when all are true:

- official CLI mutation returned success;
- config readback shows the requested provider and model tier;
- restart requirement was checked against current live behavior;
- the next image response reports the requested tier;
- no lower-tier candidate was generated after a fail-closed High requirement.
