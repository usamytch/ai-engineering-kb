# OpenAI Agents SDK v1.0.0-alpha.4

- [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4), 2026-12-04.
- Прочитано полное описание релиза. Статус: `ai-draft`; установка и поведение SDK не проверялись.

## Original-language synopsis

The preview adds schema-validated outputs, tool policies, MCP and A2A support, Redis checkpoints and snapshot filtering. Supplied instructions now replace the Codex base prompt unless instructions_mode="codex" is set. The migration also changes entry points and requires coordinated SQLite worker upgrades.

## Мой вывод

Главное изменение — смысл custom instructions: прежний базовый prompt больше не добавляется автоматически. Поэтому обновление требует проверки фактической политики, а не только успешного импорта. Redis и фильтр snapshot не доказывают сохранение всех необходимых для resume данных. Предварительную линию нужно оценивать отдельно от stable; инструкции установки и поведения из release notes не выполнялись.

## Опора в тексте

Opening paragraph, Highlights, Upgrade, Install. Хеш описания — в [реестре чтения](../../inbox/2026-W49/web-reading.json).
