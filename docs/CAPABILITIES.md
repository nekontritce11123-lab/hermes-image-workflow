# Proven capabilities

Дата evidence: 2026-07-29.

## PASS

| Capability | Evidence |
|---|---|
| Provider route | live config и runtime result: `openai-codex` |
| High tier | live config и три runtime results: `gpt-image-2-high`, `quality=high` |
| Text generation | успешные PNG artifacts |
| Image inputs | provider capability `modalities=[text,image]`, успешный multi-reference pilot |
| Reference limit | provider capability `max_reference_images=16` |
| Standard aspect selector | tool schema: `landscape`, `portrait`, `square` |
| Local artifact saving | три читаемых PNG с SHA-256 |
| Private retention flag | provider request source использует `store: false` |
| Uncompressed Telegram delivery | `[[as_document]]` направляет локальный image artifact через `sendDocument`; live send вернул success, а изолированный transport smoke сохранил полный SHA-256 исходного PNG |

## Current tool contract

```json
{
  "required": ["prompt"],
  "optional": ["aspect_ratio", "image_url", "reference_image_urls"]
}
```

`image_url` является base image для редактирования. `reference_image_urls` содержит дополнительные identity, style, material или composition sources. Конкретные роли закрепляются в prompt contract.

## Lossless Telegram delivery

Hermes поддерживает стандартную директиву `[[as_document]]`. Если она находится в том же ответе, что и локальный `MEDIA:` path, image-extension файл минует `sendPhoto` и передаётся через Telegram `sendDocument`.

Проверено на исходном PNG `1254x1254`, `2 351 291` bytes: live Telegram send завершился успешно; изолированный transport smoke вызвал `send_document`, не вызвал `send_photo` и передал payload с исходным SHA-256. Приватный chat/message identifier в переносимый evidence не сохраняется.

Skill должен использовать оригинальный локальный path, возвращённый `image_generate`. Telegram-received JPEG нельзя подставлять обратно как master source.

## NOT IMPLEMENTED

Текущий `image_generate` не предоставляет:

- forced `action=generate|edit`;
- `previous_response_id`;
- `image_generation_call_id`;
- mask input;
- seed;
- произвольный exact size;
- структурированные `revised_prompt` и continuation metadata.

Эти поля нельзя обещать или имитировать текстом.

## Known metadata gap

Три portrait results сообщили запрошенный backend size `1024x1536`, но реальные PNG имеют `941x1672`. Следовательно:

- отсутствие HTTP error не доказывает exact dimensions;
- поле `size` в result нельзя использовать как pixel-level acceptance;
- перед доставкой dimension-sensitive файла нужно открыть PNG и проверить width/height.

Это ограничение зафиксировано в `image-generation-director` версии `1.3.1`. Эта версия также требует Telegram-доставку оригинального image artifact через `[[as_document]]`.

## Quality policy

Обычный запрос использует High и bounded candidate wave. Для identity-sensitive или physically constrained scene сначала фиксируются source roles, canon и hard gates. Candidate считается успешным только после `vision_analyze` по реальным пикселям.

Если требование нуждается в control surface, которого нет у текущего route, workflow возвращает `ESCALATE` или `CONTROL_GAP`. Дополнительная случайная генерация не считается исправлением отсутствующего контроля.
