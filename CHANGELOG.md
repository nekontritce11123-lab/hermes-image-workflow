# Changelog

## 2026-07-29 - public release

- Репозиторий подготовлен к публичной публикации под лицензией MIT.
- Skills обезличены без изменения image workflow: `image-generation-director 1.3.1`, `recurring-character-director 1.1.1`.
- README получил visual header, quick start, editing decision table, security notes и ссылки на evidence.
- Добавлена GitHub Actions matrix для Python 3.10, 3.11 и 3.12.
- Персональные пути, Telegram IDs, private artifacts и live rollback identifiers не публикуются.

## 2026-07-29

- Зафиксирован рабочий `openai-codex / gpt-image-2-high` baseline.
- Добавлен `image_gen` во все 12 объявленных Telegram topic policies.
- Добавлены `image-generation-director` и `recurring-character-director` во все topic skill bindings.
- Добавлен exact-chat `topic_policy_default` для новых топиков.
- `image-generation-director` обновлён до `1.3.0`: exact dimensions проверяются по PNG, а generated/edited images отправляются в Telegram как оригинальные documents через `[[as_document]]`.
- Live `sendDocument` smoke завершился успешно; изолированный transport smoke подтвердил передачу исходного PNG с совпадающим SHA-256 и отсутствие вызова `send_photo`.
- Добавлены portable installer, verifier, tests и capability documentation.
- Зафиксированы SHA-256 и реальные размеры трёх High pilot outputs без публикации самих изображений.
