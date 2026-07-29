# Project rules

Этот репозиторий хранит переносимую конфигурацию и проверенные image skills для Hermes Agent.

- Не коммитить полный пользовательский `config.yaml`, `.env`, credentials, bot tokens, OAuth state или private source images.
- Все примеры конфигурации должны использовать placeholder chat IDs и относительные пути.
- Runtime claims должны опираться на свежий readback, сохранённый artifact или test output.
- Install script по умолчанию работает в dry-run, создаёт backup перед apply и не запускает платную генерацию.
- Не добавлять ComfyUI, MCP, новые providers или source patches без отдельной задачи.
- После изменений запускать `python3 -m unittest discover -s tests -v`.
