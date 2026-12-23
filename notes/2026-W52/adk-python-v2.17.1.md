# v2.17.1

- [Release notes](https://github.com/google/adk-python/releases/tag/v2.17.1), 2026-12-17.
- Прочитано полное описание релиза. Разбор имеет статус `ai-draft`. Установка и поведение SDK не проверялись.

## Original-language synopsis

ADK 2.17.1 propagates session IDs to LiteLLM proxies and expands support for Gemini model names without version suffixes.

## Мой вывод

После обновления можно проверить сквозную связь между сессией ADK и запросами через LiteLLM. Контрольный случай — две одновременные беседы одного пользователя с разными ID сессий.

## Опора в тексте

Изменения указаны в разделе Highlights в пунктах Models. Хеш описания — в [реестре чтения](../../inbox/2026-W52/web-reading.json).
