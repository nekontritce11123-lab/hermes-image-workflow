# Source-role routing

Assign each image one primary authority. The same pixels may provide secondary context, but the prompt must state which traits are allowed to transfer and which are forbidden.

## Role map

| Role | Controls | Must not silently control |
|---|---|---|
| `CONTENT_BASE` | depicted scene, objects, arrangement, core semantics | target style, unrelated identity changes |
| `IDENTITY` | person, character, toy, creature, product or mascot identity | background, pose, camera, temporary props |
| `STYLE` | medium, line, shapes, palette, texture, light and finish | subject, face, clothing, text, logo, background objects |
| `POSE` | body geometry, gesture, direction and contact | identity, body type, clothing, material, scene |
| `COMPOSITION` | crop, viewpoint, positions, hierarchy, negative space | identity, outfit, exact materials |
| `MATERIAL` | surface behavior such as yarn, fur, metal, glass or paint | geometry, identity, scene content |
| `PALETTE` | color relationships, contrast and accents | subject matter, texture, lighting setup |
| `OUTFIT_OR_PROP` | one garment, accessory or object | wearer identity, pose, environment |
| `BASE_EDIT` | approved pixels that should remain unless explicitly changed | new global redesign |

## Input placement

### Restyle existing content

- `image_url`: `CONTENT_BASE` or `BASE_EDIT`;
- `reference_image_urls`: `STYLE`, `PALETTE`, optionally `MATERIAL`;
- prompt authority: content base owns depicted content, style ref owns rendering grammar.

### Create from zero using a style image

- no `image_url` unless a real base canvas exists;
- `reference_image_urls`: `STYLE` and optional `PALETTE`;
- text owns the new subject and composition.

### Same character in a new pose

- route through `recurring-character-director`;
- when one real image exists, its primary anchor owns identity;
- when several real views exist, the registered source set owns identity and the real view nearest the target angle should lead the task pack;
- a complementary real view may resolve hidden geometry, but do not send every angle automatically;
- pose reference owns pose only;
- style reference owns style only;
- an approved master owns protected scene pixels during edits.

### Existing scene, one change

- `image_url`: `BASE_EDIT`;
- additional reference only if needed for the changed item;
- use `CHANGE ONLY` and `PRESERVE`.

### Several identities or products

Give each a stable ID such as `A`, `B`, `PRODUCT-1`. Never rely on image order alone. State which source belongs to which ID and forbid swaps.

## Ambiguity rules

Do not ask when roles are clear from the request. Ask one focused question when:

- one attached image could be either content or style and no target subject is given;
- two images are attached and the user says only `объедини` or `сделай так`;
- two references conflict over the same identity, outfit, composition or palette;
- the user asks to preserve everything while also requesting a broad redraw.

Useful question shape: `Первое изображение сохраняем как содержание, а второе используем только как стиль?`

## Role declaration pattern

```text
IMAGE 1 - CONTENT_BASE
Allowed: subject count, pose, layout, important objects.
Do not copy: current rendering style.

IMAGE 2 - STYLE
Allowed: line quality, shape language, palette relationships, texture, finish.
Do not copy: depicted person, clothing, text, logo, background objects.
```

Keep this block short and consistent with the actual order passed to the tool.
