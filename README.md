<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Hermes Image Workflow" />
</p>

<p align="center">
  <a href="https://github.com/nekontritce11123-lab/hermes-image-workflow/actions/workflows/verify.yml"><img src="https://github.com/nekontritce11123-lab/hermes-image-workflow/actions/workflows/verify.yml/badge.svg" alt="verify" /></a>
  <img src="https://img.shields.io/badge/Hermes-Agent-7c3aed" alt="Hermes Agent" />
  <img src="https://img.shields.io/badge/image%20quality-high-22c55e" alt="high quality" />
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license" />
</p>

# Hermes Image Workflow

Переносимый и проверяемый workflow для генерации и редактирования изображений в [Hermes Agent](https://hermes-agent.nousresearch.com/docs). Проект настраивает High-маршрут, добавляет image skills в Telegram topics, сохраняет оригиналы и отправляет финальные изображения как документы без Telegram-перекодирования.

> Проект не обещает пиксельно точное генеративное редактирование там, где backend не предоставляет mask или другой control surface. В таком случае workflow возвращает `CONTROL_GAP`, а не скрывает ограничение повторными генерациями.

## Зачем он нужен

У обычного генеративного edit есть две разные причины деградации:

1. Модель может пересобрать весь кадр, даже если запрошено изменение одной области. При цепочке edit мелкие изменения накапливаются.
2. Telegram `sendPhoto` может перекодировать исходный PNG в JPEG. Если эту копию снова использовать как источник, появляются дополнительные потери.

Этот проект хранит неизменяемый оригинал, запрещает edit-chain из Telegram-копий, проверяет реальные пиксели и направляет финальный локальный файл через `sendDocument`.

## Что внутри

| Компонент | Назначение |
|---|---|
| `skills/image-generation-director/` | Основной skill: source roles, edit/generate routing, bounded candidates, visual QA, lossless delivery |
| `skills/recurring-character-director/` | Стабильность персонажей, игрушек, товаров и других повторяющихся визуальных идентичностей |
| `scripts/install.py` | Dry-run по умолчанию, backup, атомарное применение и rollback |
| `scripts/verify.py` | Проверка provider/model, topic policies, skills и delivery contract без платной генерации |
| `config.example.yaml` | Обезличенный пример Telegram topic policy |
| `docs/CAPABILITIES.md` | Подтверждённые возможности и честные ограничения |
| `results/` | Санитизированные evidence manifests без изображений, токенов и Telegram IDs |

## Проверенный baseline

| Параметр | Значение |
|---|---|
| Provider | `openai-codex` |
| Model | `gpt-image-2-high` |
| Runtime quality | `high` |
| Text-to-image | PASS |
| Image input | PASS |
| Reference limit | 16 |
| Telegram document delivery | PASS |
| Mask input | NOT IMPLEMENTED |
| Exact arbitrary size | NOT IMPLEMENTED |

High улучшает качество исполнения, но не является identity lock и не делает генеративный edit атомарным.

## Быстрый старт

Требования: установленный Hermes Agent, действующая Codex OAuth-авторизация и Python с `PyYAML`.

```bash
git clone https://github.com/nekontritce11123-lab/hermes-image-workflow.git
cd hermes-image-workflow

# Сначала только план изменений
python3 scripts/install.py \
  --hermes-home ~/.hermes \
  --chat-id YOUR_TELEGRAM_CHAT_ID

# Применение после проверки плана
python3 scripts/install.py \
  --hermes-home ~/.hermes \
  --chat-id YOUR_TELEGRAM_CHAT_ID \
  --apply
```

Если в профиле уже установлены другие версии skills, скрипт остановится. Осознанная замена требует `--replace-skills`; старые версии попадут в backup.

Проверка без генерации:

```bash
python3 scripts/verify.py \
  --hermes-home ~/.hermes \
  --chat-id YOUR_TELEGRAM_CHAT_ID
```

После изменения topic policy уже открытая Telegram session может хранить старый capability snapshot. В нужном топике один раз отправьте `/new`. Gateway restart для этой настройки не требуется.

## Как избегать ухудшения при edit

Workflow выбирает способ по типу изменения:

| Задача | Безопасный путь |
|---|---|
| Crop, resize, наложение, обычная цветокоррекция | Детерминированный raster editor |
| Локальная смысловая замена | Mask-capable editor или `CONTROL_GAP` |
| Большая творческая переработка | Одна новая генерация из оригинальных references |
| Повторная правка неудачного результата | Вернуться к чистому original/master, не продолжать цепочку |

Инварианты процесса:

- оригинальные references и первый local output не заменяются Telegram-копиями;
- rejected candidate не становится родителем следующего edit;
- изменённый файл сравнивается с base, когда сохранение пикселей является hard gate;
- финал отправляется как `[[as_document]] MEDIA:/absolute/path/to/original.png`;
- inline photo preview создаётся только по явному запросу и не становится master source.

## Rollback

Каждое применение создаёт каталог `$HERMES_HOME/backups/hermes-image-workflow-<timestamp>/`.

```bash
python3 scripts/install.py \
  --hermes-home ~/.hermes \
  --restore ~/.hermes/backups/hermes-image-workflow-YYYYMMDD-HHMMSS
```

После восстановления запустите verifier и при необходимости создайте новую Telegram session через `/new`.

## Проверка проекта

```bash
python3 -m unittest discover -s tests -v
python3 -m compileall -q scripts tests
```

GitHub Actions запускает те же проверки на Python 3.10, 3.11 и 3.12.

## Evidence

- [High route baseline](results/2026-07-29-high-baseline.json)
- [Uncompressed Telegram delivery](results/2026-07-29-uncompressed-delivery.json)
- [Capabilities and control gaps](docs/CAPABILITIES.md)

## Безопасность

Репозиторий не содержит полного `config.yaml`, `.env`, OAuth state, API keys, bot tokens, Telegram chat IDs, приватных source images или персональных абсолютных путей. Installer не запускает генерацию, не перезапускает gateway и не публикует файлы.

## Лицензия

Код, документация и packaged skills распространяются по лицензии [MIT](LICENSE).
