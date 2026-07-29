# Reference rollout and operating notes

Этот файл фиксирует переносимые сведения подтверждённого rollout. Персональные пути, Telegram IDs и приватные session names намеренно удалены.

## Image route

Проверенный маршрут:

```yaml
image_gen:
  provider: openai-codex
  model: gpt-image-2-high
```

После изменения scalar settings нужно выполнить `hermes config check`. Provider читает model setting перед каждым вызовом, поэтому для смены tier gateway restart обычно не требуется. Фактический tier считается подтверждённым только после runtime response от `image_generate`.

## Telegram topic policies

Installer сохраняет существующие domain toolsets и добавляет только:

- toolset `image_gen`;
- skills `image-generation-director` и `recurring-character-director`;
- exact-chat `topic_policy_default`, только когда передан `--chat-id`.

Wildcards в `topic_policy_default.chat_ids` запрещены. Старые Telegram sessions могут хранить прежний policy snapshot; для них нужен один `/new`.

## Lossless delivery

Финальный локальный image artifact отправляется с директивой `[[as_document]]` в том же ответе, что и `MEDIA:` path. Hermes направляет image-extension файл через Telegram `sendDocument`, а не `sendPhoto`.

Проверенный transport smoke передал PNG размером `2 351 291` bytes с совпадающим SHA-256. Сам image artifact, chat ID и message ID в репозитории не хранятся.

## Editing policy

Текущий Codex route не предоставляет mask, seed, continuation ID или произвольный exact size. Поэтому:

- deterministic changes принадлежат raster editor;
- local semantic changes требуют mask-capable route;
- при отсутствии такого route возвращается `CONTROL_GAP`;
- broad creative changes генерируются заново из original references;
- Telegram JPEG и rejected outputs не используются как новый master.

## Backup and restore

Installer создаёт `$HERMES_HOME/backups/hermes-image-workflow-<timestamp>/`, сохраняет исходный config и заменяемые skills, затем запускает `hermes config check`. Ошибка применения вызывает автоматическое восстановление.

Ручной rollback:

```bash
python3 scripts/install.py \
  --hermes-home ~/.hermes \
  --restore ~/.hermes/backups/hermes-image-workflow-YYYYMMDD-HHMMSS
```

## Proven evidence

- `results/2026-07-29-high-baseline.json`: High runtime route и реальные PNG dimensions;
- `results/2026-07-29-uncompressed-delivery.json`: document routing и byte-preservation contract;
- `docs/CAPABILITIES.md`: PASS, NOT IMPLEMENTED и metadata gaps.
